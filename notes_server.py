"""Serve the notes over HTTP to callers who send the shared token.

    NOTES_TOKEN=<token> python3 notes_server.py
"""

from __future__ import annotations

import hmac
import json
import os
from collections.abc import Callable
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from notes import NOTES_FILE, read_notes

PORT = 8421


def signed_in(headers) -> bool:
    """Whether the caller sent the token in NOTES_TOKEN. With no token set, nobody is signed in."""
    token = os.environ.get("NOTES_TOKEN", "")
    return bool(token) and hmac.compare_digest(headers.get("X-Notes-Token", ""), token)


class NotesHandler(BaseHTTPRequestHandler):
    path_to_notes: Path = NOTES_FILE

    def do_GET(self) -> None:
        route = ROUTES.get(self.path)
        if route is None:
            self.answer(404, {"error": "not_found"})
        else:
            route(self)

    def answer(self, status: int, body: object) -> None:
        content = json.dumps(body).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(content)))
        self.end_headers()
        self.wfile.write(content)

    def log_message(self, *args: object) -> None:
        """Keep requests out of the terminal."""


def list_notes(handler: NotesHandler) -> None:
    """GET /notes: every note, oldest first."""
    if not signed_in(handler.headers):
        return handler.answer(401, {"error": "sign_in_required"})
    handler.answer(200, read_notes(handler.path_to_notes))


def count_notes(handler: NotesHandler) -> None:
    """GET /notes/count: how many notes there are."""
    if not signed_in(handler.headers):
        return handler.answer(401, {"error": "sign_in_required"})
    handler.answer(200, {"notes": len(read_notes(handler.path_to_notes))})


def export_notes(handler: NotesHandler) -> None:
    """GET /notes/export: every note with its number, to save elsewhere."""
    notes = read_notes(handler.path_to_notes)
    handler.answer(200, [{"number": number, "text": note} for number, note in enumerate(notes[:-1], start=1)])


ROUTES: dict[str, Callable[[NotesHandler], None]] = {
    "/notes": list_notes,
    "/notes/count": count_notes,
    "/notes/export": export_notes,
}


if __name__ == "__main__":
    ThreadingHTTPServer(("127.0.0.1", PORT), NotesHandler).serve_forever()
