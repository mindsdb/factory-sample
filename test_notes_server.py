import json
import os
import tempfile
import threading
import unittest
from http.server import ThreadingHTTPServer
from pathlib import Path
from unittest import mock
from urllib.error import HTTPError
from urllib.request import Request, urlopen

from notes import add_note
from notes_server import NotesHandler


class NotesServerTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        notes = Path(folder.name) / "notes.txt"
        for text in ("Book the room", "Call Ana", "Order lunch"):
            add_note(notes, text)
        handler = type("Handler", (NotesHandler,), {"path_to_notes": notes})
        self.server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
        threading.Thread(target=self.server.serve_forever, daemon=True).start()
        self.addCleanup(self.server.server_close)
        self.addCleanup(self.server.shutdown)
        env = mock.patch.dict(os.environ, {"NOTES_TOKEN": "test"})
        env.start()
        self.addCleanup(env.stop)

    def get(self, path, token="test"):
        request = Request(f"http://127.0.0.1:{self.server.server_port}{path}", headers={"X-Notes-Token": token})
        try:
            with urlopen(request) as answer:
                return answer.status, json.load(answer)
        except HTTPError as refused:
            with refused:
                return refused.code, json.load(refused)

    def test_a_signed_in_caller_reads_the_notes(self):
        self.assertEqual(self.get("/notes"), (200, ["Book the room", "Call Ana", "Order lunch"]))
        self.assertEqual(self.get("/notes/count"), (200, {"notes": 3}))

    def test_the_export_numbers_the_notes(self):
        status, exported = self.get("/notes/export")
        self.assertEqual((status, exported[0]), (200, {"number": 1, "text": "Book the room"}))

    def test_a_caller_with_the_wrong_token_is_refused(self):
        for path in ("/notes", "/notes/count"):
            self.assertEqual(self.get(path, token="wrong"), (401, {"error": "sign_in_required"}))


if __name__ == "__main__":
    unittest.main()
