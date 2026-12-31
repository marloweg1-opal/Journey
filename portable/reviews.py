"""One-use owner approval, bounded metadata observation and local receipts."""
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path, PureWindowsPath
import hashlib
import json
import ntpath
import os
import re
import secrets
import sqlite3
import time

from read_guard import evaluate, require_not_held
import windows

TTL = 300
MAX_VISIBLE = 24
MAX_CHECKED = 128
SCAN_SECONDS = 0.75
FIELDS = ("name", "kind", "path", "size", "modified")
PROTECTED_NAMES = {
    "appdata", "application data", "system volume information", "$recycle.bin",
    "recovery", "windowsapps", "packages", "programdata",
}

SCHEMA = """
CREATE TABLE IF NOT EXISTS media_source_holds (scope TEXT PRIMARY KEY, reason TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS reviews (
    id TEXT PRIMARY KEY, session TEXT NOT NULL, account TEXT NOT NULL,
    path TEXT NOT NULL, identity TEXT NOT NULL, purpose TEXT NOT NULL,
    deadline REAL NOT NULL, digest TEXT NOT NULL, state TEXT NOT NULL,
    outcome TEXT
);
"""


def windows_path(raw):
    if (not isinstance(raw, str) or len(raw) > 240
            or not re.fullmatch(r"[A-Za-z]:\\[^\\]+(?:\\[^\\]+)*", raw)):
        raise ValueError("Enter one complete local folder path, such as C:\\Work\\Documents.")
    path = PureWindowsPath(raw)
    for part in raw[3:].split("\\"):
        if (any(ord(char) < 32 or char in ':<>|?*"~' for char in part)
                or part.endswith((" ", ".")) or ntpath.isreserved(part)):
            raise ValueError("The folder path uses a reserved or ambiguous spelling.")
    return Path(path)


def within(path, root):
    return path == root or root in path.parents


def policy_path(path, state):
    env = ("SystemRoot", "ProgramFiles", "ProgramFiles(x86)", "ProgramW6432",
           "ProgramData", "APPDATA", "LOCALAPPDATA", "TEMP", "TMP")
    roots = [Path(os.environ[key]) for key in env if os.environ.get(key)]
    profile = Path(os.environ["USERPROFILE"])
    roots.extend((state, Path(__file__).resolve().parent))
    if (any(part.casefold() in PROTECTED_NAMES for part in path.parts[1:])
            or any(within(path, root) for root in roots)
            or any(within(root, path) for root in roots)
            or (within(path, profile.parent) and not within(path, profile))):
        raise PermissionError("Journey excludes this system, private, or control location.")


class WindowsObservation:
    @contextmanager
    def directory(self, path, guard, account):
        guard(path)
        windows.require_fixed_ntfs(path)
        with windows.pinned(path, guard=guard) as handle:
            identity = windows.directory_identity(handle, path)
            windows.secure_owner(path, account)
            yield identity

    @staticmethod
    def entries(path):
        return os.scandir(path)


class Reviews:
    def __init__(self, store, account, *, confirm, observation=None, clock=time.time):
        self.store = store
        self.account = account
        self.confirm = confirm
        self.observation = observation or WindowsObservation()
        self.clock = clock
        self.session = secrets.token_hex(16)

    @contextmanager
    def db(self, *, write=False):
        conn = sqlite3.connect(self.store, timeout=1, isolation_level=None)
        conn.row_factory = sqlite3.Row
        try:
            if write:
                conn.execute("PRAGMA synchronous=FULL")
                conn.execute("BEGIN IMMEDIATE")
            yield conn
            if write:
                conn.commit()
        finally:
            conn.close()

    def initialize(self, *, fresh):
        with self.db() as conn:
            if fresh:
                conn.executescript(SCHEMA)
            conn.execute("SELECT scope,reason FROM media_source_holds LIMIT 0")
            conn.execute("SELECT id FROM reviews LIMIT 0")
        with self.db(write=True) as conn:
            conn.execute("UPDATE reviews SET state='INTERRUPTED' WHERE state IN "
                         "('PREVIEWED','CONFIRMING','RUNNING')")

    def guard(self, path):
        with self.db() as conn:
            require_not_held(conn, path)

    def nominate_scope(self, raw, purpose):
        path = windows_path(raw)
        if (not isinstance(purpose, str) or not 1 <= len(purpose.strip()) <= 280
                or any(ord(char) < 32 for char in purpose)):
            raise ValueError("Enter a short purpose for this review.")
        policy_path(path, self.store.parent)
        with self.observation.directory(path, self.guard, self.account) as identity:
            identifier = secrets.token_hex(12)
            deadline = self.clock() + TTL
            scope = (identifier, self.session, self.account, str(path), identity, purpose.strip(),
                     deadline, FIELDS, MAX_VISIBLE, MAX_CHECKED, SCAN_SECONDS)
            digest = hashlib.sha256(json.dumps(scope, ensure_ascii=True).encode()).hexdigest()
            with self.db(write=True) as conn:
                conn.execute("INSERT INTO reviews VALUES (?,?,?,?,?,?,?,?,'PREVIEWED',NULL)",
                             (*scope[:7], digest))
        return self.detail(identifier)

    def detail(self, identifier):
        with self.db() as conn:
            row = conn.execute("SELECT * FROM reviews WHERE id=? AND account=?",
                               (identifier, self.account)).fetchone()
            if row is None:
                raise ValueError("Review not found.")
        record = {key: row[key] for key in ("id", "path", "purpose", "deadline", "digest", "state")}
        if record["state"] in ("PREVIEWED", "CONFIRMING", "RUNNING") and self.clock() >= row["deadline"]:
            record["state"] = "EXPIRED"
        outcome = json.loads(row["outcome"]) if row["outcome"] else None
        with self.db() as conn:
            conn.execute("BEGIN")
            if evaluate(conn, row["path"]).state != "NOT_HELD":
                record.update(path="Scope withheld by current policy", purpose="", state="WITHHELD")
                outcome = None
            elif outcome:
                visible = [entry for entry in outcome["entries"]
                           if evaluate(conn, entry["path"]).state == "NOT_HELD"]
                withheld = len(outcome["entries"]) - len(visible)
                if withheld:
                    outcome.update(entries=visible, withheld=withheld, partial=True)
        record["outcome"] = outcome
        return record

    def recent(self):
        with self.db() as conn:
            ids = conn.execute("SELECT id FROM reviews WHERE account=? ORDER BY rowid DESC LIMIT 12",
                               (self.account,)).fetchall()
        return [self.detail(row["id"]) for row in ids]

    def revoke(self, identifier):
        with self.db(write=True) as conn:
            conn.execute("UPDATE reviews SET state='REVOKED' WHERE id=? AND account=? "
                         "AND state IN ('PREVIEWED','CONFIRMING','RUNNING')",
                         (identifier, self.account))
        return self.detail(identifier)

    def decide(self, identifier, digest):
        with self.db(write=True) as conn:
            # Keep the installed flow's claim-before-use and exact account/scope binding.
            row = conn.execute("SELECT * FROM reviews WHERE id=? AND digest=? AND account=? "
                               "AND session=? AND deadline>? AND state='PREVIEWED'",
                               (identifier, digest, self.account, self.session, self.clock())).fetchone()
            if row is None:
                raise PermissionError("This exact review is unavailable, expired, or already used.")
            if conn.execute("SELECT 1 FROM reviews WHERE state IN ('CONFIRMING','RUNNING')").fetchone():
                raise PermissionError("Finish or withdraw the current review before opening another.")
            conn.execute("UPDATE reviews SET state='CONFIRMING' WHERE id=?", (identifier,))
        try:
            path = Path(row["path"])
            policy_path(path, self.store.parent)
            with self.observation.directory(path, self.guard, self.account) as identity:
                if identity != row["identity"]:
                    raise PermissionError("Folder identity changed.")
            scope = f'{row["path"]}\n\nPurpose: {row["purpose"]}'
            allowed = self.confirm(
                f'{scope}\n\nApprove and start one check of the immediate folder entries?\n'
                f'Up to {MAX_CHECKED} checked, {MAX_VISIBLE} retained. Names, paths, kinds, sizes and '
                'modified dates only. No contents, subfolder traversal, or file changes.\n'
                'The result is saved on this account. Choose No to decline.'
            )
            with self.db(write=True) as conn:
                updated = conn.execute(
                    "UPDATE reviews SET state=? WHERE id=? AND state='CONFIRMING' AND deadline>?",
                    ("RUNNING" if allowed else "DECLINED", identifier, self.clock())).rowcount
            if allowed and updated:
                outcome = self.scan(row)
                with self.db(write=True) as conn:
                    path = Path(row["path"])
                    require_not_held(conn, path)
                    # Recheck direct records at commit so a newly applied hold cannot be published.
                    for entry in outcome["entries"]:
                        require_not_held(conn, entry["path"])
                    conn.execute("UPDATE reviews SET state='COMPLETE', outcome=? WHERE id=? "
                                 "AND state='RUNNING' AND deadline>?",
                                 (json.dumps(outcome), identifier, self.clock()))
        except (OSError, sqlite3.Error, ValueError):
            with self.db(write=True) as conn:
                conn.execute("UPDATE reviews SET state='BLOCKED' WHERE id=? "
                             "AND state IN ('CONFIRMING','RUNNING')", (identifier,))
        return self.detail(identifier)

    def scan(self, row):
        path = Path(row["path"])
        policy_path(path, self.store.parent)
        entries = []
        checked = 0
        skipped = 0
        cutoff = time.monotonic() + SCAN_SECONDS
        with self.observation.directory(path, self.guard, self.account) as identity:
            if identity != row["identity"]:
                raise PermissionError("Folder identity changed.")
            self.check_running(row, path)
            with self.observation.entries(path) as iterator:
                while checked < MAX_CHECKED and len(entries) < MAX_VISIBLE and time.monotonic() < cutoff:
                    self.check_running(row, path)
                    entry = next(iterator, None)
                    if entry is None:
                        return {"entries":entries, "checked":checked, "skipped":skipped, "partial":bool(skipped)}
                    checked += 1
                    child = path / entry.name
                    try:
                        policy_path(child, self.store.parent)
                        self.guard(child)
                        info = entry.stat(follow_symlinks=False)
                        if info.st_file_attributes & windows.BLOCKED_ATTRIBUTES:
                            raise PermissionError("Protected entry")
                    except OSError:
                        skipped += 1
                        continue
                    directory = bool(info.st_file_attributes & 0x10)
                    entries.append({"name":entry.name, "path":str(child),
                                    "kind":"Folder" if directory else "File",
                                    "size":None if directory else info.st_size,
                                    "modified":datetime.fromtimestamp(info.st_mtime, timezone.utc).isoformat()})
        return {"entries":entries, "checked":checked, "skipped":skipped, "partial":True}

    def check_running(self, row, path):
        with self.db() as conn:
            require_not_held(conn, path)
            active = conn.execute("SELECT 1 FROM reviews WHERE id=? AND state='RUNNING' AND deadline>?",
                                  (row["id"], self.clock())).fetchone()
        if not active:
            raise PermissionError("The permission expired or was withdrawn.")
