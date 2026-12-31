"""Disposable Windows regressions. No installed state or real participant scopes."""
from contextlib import ExitStack
import json
import os
from pathlib import Path
import sys
import tempfile
import threading
import unittest
from urllib.error import HTTPError
from urllib.request import Request, urlopen

sys.path.insert(0, str(Path(__file__).resolve().parent))
from navigator import make_server, startup
from reviews import Reviews, windows_path

# Place fixtures under a disposable local folder supplied by the test runner.
FIXTURE_ROOT = os.environ.get("JOURNEY_TEST_FIXTURES")


@unittest.skipUnless(os.name == "nt" and FIXTURE_ROOT, "Requires disposable Windows fixture root")
class PortableTests(unittest.TestCase):
    def setUp(self):
        fixture = self.enterContext(tempfile.TemporaryDirectory(dir=FIXTURE_ROOT))
        self.root = Path(fixture) / "Scope"
        self.root.mkdir()
        (self.root / "Note.txt").write_text("Disposable fixture", encoding="utf-8")
        (self.root / "Nested").mkdir()
        (self.root / "Nested" / "Do not enumerate.txt").touch()
        self.stack = self.enterContext(ExitStack())
        self.service = startup(Path(fixture) / "JourneyPortable", self.stack)
        self.original_bytes = (self.root / "Note.txt").read_bytes()
        self.prompts = []
        self.service.confirm = lambda prompt: self.prompts.append(prompt) or True
        self.now = 1000
        self.service.clock = lambda: self.now

    def preview(self):
        return self.service.nominate_scope(str(self.root), "Find immediate working material")

    def decide(self, review):
        return self.service.decide(review["id"], review["digest"])

    def test_fresh_and_review_before_native_consent(self):
        self.assertEqual(self.service.recent(), [])
        self.assertEqual(self.preview()["state"], "PREVIEWED")
        self.assertEqual(self.prompts, [])

    def test_exact_consent_and_no_replay(self):
        review = self.preview()
        with self.assertRaises(PermissionError):
            self.service.decide(review["id"], "0" * 64)
        self.assertFalse(self.prompts)
        actual = self.decide(review)
        self.assertEqual(actual["state"], "COMPLETE")
        self.assertEqual({item["name"] for item in actual["outcome"]["entries"]}, {"Note.txt", "Nested"})
        self.assertEqual((self.root / "Note.txt").read_bytes(), self.original_bytes)
        self.assertIn(str(self.root), self.prompts[0])
        with self.assertRaises(PermissionError):
            self.decide(review)
        self.assertEqual(len(self.prompts), 1)

    def test_refuse_withdraw_expire(self):
        self.service.confirm = lambda prompt: False
        self.assertEqual(self.decide(self.preview())["state"], "DECLINED")
        review = self.preview()
        self.service.revoke(review["id"])
        with self.assertRaises(PermissionError):
            self.decide(review)
        review = self.preview()
        self.now += 301
        self.assertEqual(self.service.detail(review["id"])["state"], "EXPIRED")
        with self.assertRaises(PermissionError):
            self.decide(review)

    def test_revoke_while_native_dialog_is_open(self):
        review = self.preview()

        def confirm(prompt):
            self.service.revoke(review["id"])
            return True

        self.service.confirm = confirm
        actual = self.decide(review)
        self.assertEqual(actual["state"], "REVOKED")
        self.assertIsNone(actual["outcome"])

    def test_interruption_and_retained_receipt(self):
        done = self.decide(self.preview())
        pending = self.preview()
        reopened = Reviews(self.service.store, self.service.account, confirm=self.service.confirm)
        reopened.initialize(fresh=False)
        self.assertEqual(reopened.detail(done["id"])["outcome"], done["outcome"])
        self.assertEqual(reopened.detail(pending["id"])["state"], "INTERRUPTED")
        with self.assertRaises(PermissionError):
            reopened.decide(pending["id"], pending["digest"])

    def test_hold_applied_after_preview_blocks(self):
        review = self.preview()
        with self.service.db(write=True) as conn:
            conn.execute("INSERT INTO media_source_holds VALUES (?,?)", (str(self.root), "fixture hold"))
        self.assertEqual(self.decide(review)["state"], "WITHHELD")
        self.assertFalse(self.prompts)
        with self.assertRaises(PermissionError):
            self.preview()

    def test_held_entry_and_scope_hidden_on_reopen(self):
        done = self.decide(self.preview())
        with self.service.db(write=True) as conn:
            conn.execute("INSERT INTO media_source_holds VALUES (?,?)",
                         (str(self.root / "Note.txt"), "fixture entry hold"))
        outcome = self.service.detail(done["id"])["outcome"]
        self.assertEqual(outcome["withheld"], 1)
        self.assertTrue(outcome["partial"])
        self.assertEqual([entry["name"] for entry in outcome["entries"]], ["Nested"])
        with self.service.db(write=True) as conn:
            conn.execute("INSERT INTO media_source_holds VALUES (?,?)",
                         (str(self.root), "fixture scope hold"))
        withheld = self.service.detail(done["id"])
        self.assertNotIn(str(self.root), json.dumps(withheld))
        self.assertIsNone(withheld["outcome"])

    def test_hold_store_unavailable(self):
        with self.service.db(write=True) as conn:
            conn.execute("DROP TABLE media_source_holds")
        with self.assertRaises(PermissionError):
            self.preview()

    def test_owner_and_replacement(self):
        other = Reviews(self.service.store, "different testing account", confirm=self.service.confirm)
        with self.assertRaises(PermissionError):
            other.nominate_scope(str(self.root), "Wrong owner")
        review = self.preview()
        self.root.rename(self.root.with_name("Original"))
        self.root.mkdir()
        self.assertEqual(self.decide(review)["state"], "BLOCKED")

    def test_scope_rejects_aliases_system_and_control_subtree(self):
        for raw in (r"\\server\share\x", r"C:\data\..\work", r"C:\data\file:stream",
                    r"C:\PROGRA~1\Folder", r"C:\data\con", "C:\\"):
            with self.subTest(raw=raw), self.assertRaises(ValueError):
                windows_path(raw)
        with self.assertRaises(PermissionError):
            self.service.nominate_scope(os.environ["SystemRoot"], "Protected")
        with self.assertRaises(PermissionError):
            self.service.nominate_scope(str(self.service.store.parent), "Control state")

    def test_bound_reports_partial_coverage(self):
        for number in range(29):
            (self.root / f"Disposable{number}").touch()
        outcome = self.decide(self.preview())["outcome"]
        self.assertTrue(outcome["partial"])
        self.assertEqual(len(outcome["entries"]), 24)

    def test_http_default_deny_and_foreign_origin(self):
        token = "private-fixture-token"
        with make_server(self.service, token) as server:
            thread = threading.Thread(target=server.serve_forever, daemon=True)
            thread.start()
            origin = f"http://127.0.0.1:{server.server_port}"
            try:
                with self.assertRaises(HTTPError) as unauthorized:
                    urlopen(origin + "/api/session", timeout=3)
                self.assertEqual(unauthorized.exception.code, 403)
                unauthorized.exception.close()
                headers = {"X-Journey-Session":token, "Origin":"https://invalid.example"}
                with self.assertRaises(HTTPError) as cross:
                    urlopen(Request(origin + "/api/session", headers=headers), timeout=3)
                self.assertEqual(cross.exception.code, 403)
                cross.exception.close()
                headers["Origin"] = origin
                with urlopen(Request(origin + "/api/session", headers=headers), timeout=3) as response:
                    status = json.load(response)
                self.assertEqual(status["reviews"], [])
                self.assertEqual(status["file_changes"], "unavailable")
                self.assertNotIn("hold", status)
            finally:
                server.shutdown()
                thread.join(timeout=3)


if __name__ == "__main__":
    unittest.main(verbosity=2)
