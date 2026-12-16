import io
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

import notes


class NotesTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = Path(folder.name) / "notes.txt"

    def run_command(self, *arguments):
        output = io.StringIO()
        with redirect_stdout(output):
            notes.main(list(arguments), self.path)
        return output.getvalue()

    def test_lists_notes_in_the_order_they_were_added(self):
        self.run_command("add", "Book the room")
        self.run_command("add", "Call Sam")
        self.assertEqual(self.run_command("list"), "1. Book the room\n2. Call Sam\n")

    def test_keeps_a_note_on_one_line(self):
        self.run_command("add", "Book the room\nfor Friday")
        self.assertEqual(notes.read_notes(self.path), ["Book the room for Friday"])

    def test_starts_with_no_notes(self):
        self.assertEqual(notes.read_notes(self.path), [])


if __name__ == "__main__":
    unittest.main()
