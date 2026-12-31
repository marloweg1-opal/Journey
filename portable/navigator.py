"""Foreground, loopback-only Navigator for the portable observation candidate."""
import argparse
from contextlib import ExitStack
from functools import partial
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import hashlib
import json
import os
from pathlib import Path
import secrets
import sys
import threading
from urllib.parse import urlsplit

# Isolated Python mode does not place the script directory on the import path.
sys.path.insert(0, str(Path(__file__).resolve().parent))
from request_boundary import allows_request
from reviews import FIELDS, MAX_CHECKED, MAX_VISIBLE, TTL, Reviews, windows_path
import windows

STATIC = {"/index.html": "text/html", "/navigator.js": "application/javascript",
          "/navigator.css": "text/css"}
STORE = "portable-reviews.sqlite3"


class Navigator(BaseHTTPRequestHandler):
    def __init__(self, *args, service, static, token, dialog, **kwargs):
        self.service = service
        self.static = static
        self.token = token
        self.dialog = dialog
        super().__init__(*args, **kwargs)

    def setup(self):
        super().setup()
        self.connection.settimeout(10)

    def log_message(self, *args):
        pass

    def send(self, value, status=200, content_type="application/json"):
        data = value if isinstance(value, bytes) else json.dumps(value).encode()
        self.send_response(status)
        self.send_header("Content-Type", f"{content_type}; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("Referrer-Policy", "no-referrer")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Content-Security-Policy", "default-src 'self'; frame-ancestors 'none'; base-uri 'none'")
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(data)

    def dispatch(self):
        if not allows_request(self.command, self.path, self.headers, self.client_address[0],
                              self.server.server_port, public_static=STATIC):
            return self.send({"error":"Open the local Navigator address from Journey."}, 403)
        path = urlsplit(self.path).path
        if path == "/":
            path = "/index.html"
        if self.command in ("GET", "HEAD") and path in STATIC:
            return self.send(self.static[path], content_type=STATIC[path])
        tokens = self.headers.get_all("X-Journey-Session", [])
        if len(tokens) != 1 or not secrets.compare_digest(tokens[0].encode("utf-8"), self.token.encode()):
            return self.send({"error":"Use the session link from the Journey launcher."}, 403)
        if self.command == "GET" and path == "/api/session":
            return self.send({"reviews":self.service.recent(), "access":"One-use only", "file_changes":"unavailable",
                              "fields":FIELDS, "checked":MAX_CHECKED, "retained":MAX_VISIBLE,
                              "expires_after_seconds":TTL})
        if self.command != "POST" or path not in {"/api/preview", "/api/decide", "/api/withdraw"}:
            return self.send({"error":"Action unavailable."}, 404)
        if self.headers.get_content_type() != "application/json":
            return self.send({"error":"Expected a local Navigator request."}, 415)
        lengths = self.headers.get_all("Content-Length", [])
        if (self.headers.get_all("Transfer-Encoding") or len(lengths) != 1
                or not lengths[0].isdecimal() or len(lengths[0]) > 4
                or not 0 < int(lengths[0]) <= 4096):
            raise ValueError("Invalid review request.")
        request = json.loads(self.rfile.read(int(lengths[0])))
        if not isinstance(request, dict):
            raise ValueError("Invalid review request.")
        if path == "/api/preview":
            return self.send(self.service.nominate_scope(request.get("path"), request.get("purpose")))
        identifier = request.get("id")
        if not isinstance(identifier, str) or len(identifier) != 24:
            raise ValueError("Invalid review identifier.")
        if path == "/api/withdraw":
            return self.send(self.service.revoke(identifier))
        if not self.dialog.acquire(blocking=False):
            return self.send({"error":"Close the existing Windows confirmation first."}, 409)
        try:
            digest = request.get("digest")
            if not isinstance(digest, str) or len(digest) != 64:
                raise ValueError("Invalid review digest.")
            return self.send(self.service.decide(identifier, digest))
        finally:
            self.dialog.release()

    def do_GET(self):
        try:
            self.dispatch()
        except (ValueError, UnicodeError):
            self.send({"error":"The review request could not be read."}, 400)
        except PermissionError as error:
            self.send({"error":str(error)}, 403)
        except (OSError, RuntimeError):
            self.send({"error":"Windows or Journey records could not be verified."}, 409)
        except Exception:
            self.send({"error":"Journey could not verify its local records."}, 503)

    do_HEAD = do_POST = do_GET


def make_server(service, token):
    static = {url: Path(__file__).with_name(url[1:]).read_bytes() for url in STATIC}
    return ThreadingHTTPServer(("127.0.0.1", 0), partial(Navigator, service=service, static=static,
                                                       token=token, dialog=threading.Lock()))


def startup(path, stack):
    if os.name != "nt":
        raise OSError("This Navigator requires Windows and an ordinary local account.")
    account = windows.account_sid()
    if windows.c.WinDLL("shell32").IsUserAnAdmin():
        raise PermissionError("Start Journey without administrator elevation.")
    path = windows_path(str(path))
    if path.name.casefold() != "journeyportable":
        raise ValueError("Choose a dedicated state folder named JourneyPortable.")
    windows.require_fixed_ntfs(path)
    def control_path(unused):
        """The dedicated app directory is outside the participant observation guard."""

    with windows.pinned(path.parent, guard=control_path, private=True) as parent:
        windows.directory_identity(parent, path.parent)
        try:
            windows.create_private_directory(path, account)
        except FileExistsError:
            pass
    handle = stack.enter_context(windows.pinned(path, guard=control_path, private=True))
    identity = windows.directory_identity(handle, path)
    windows.secure_owner(path, account, private=True)
    stack.enter_context(windows.state_owner(hashlib.sha256(identity.encode()).hexdigest()))
    present = {item.name for item in path.iterdir()}
    if present - {STORE, STORE + "-journal"} or (present and STORE not in present):
        raise PermissionError("Unexpected files in the JourneyPortable control directory.")
    for name in present:
        entry = path / name
        info = entry.lstat()
        if (info.st_nlink != 1 or info.st_file_attributes &
                (windows.BLOCKED_ATTRIBUTES | 0x10)):
            raise PermissionError("Application control file identity could not be verified.")
        windows.secure_owner(entry, account, private=True)
    service = Reviews(path / STORE, account, confirm=windows.confirm)
    service.initialize(fresh=not present)
    return service


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    default = Path(os.environ["LOCALAPPDATA"]) / "JourneyPortable" if "LOCALAPPDATA" in os.environ else None
    parser.add_argument("--state", type=Path, default=default, help="Dedicated JourneyPortable folder")
    args = parser.parse_args()
    try:
        with ExitStack() as stack:
            service = startup(args.state, stack)
            token = secrets.token_urlsafe(32)
            server = stack.enter_context(make_server(service, token))
            print(f"Open http://127.0.0.1:{server.server_port}/#{token}", flush=True)
            server.serve_forever()
    except KeyboardInterrupt:
        return 0
    except (OSError, ValueError) as error:
        print(f"Journey could not start: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
