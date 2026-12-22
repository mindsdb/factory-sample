import io
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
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

    def test_search_keeps_list_numbers_and_ignores_case(self):
        self.run_command("add", "Book the room")
        self.run_command("add", "Call Sam")
        self.run_command("add", "Clean the ROOM")
        self.assertEqual(self.run_command("search", "room"), "1. Book the room\n3. Clean the ROOM\n")

    def test_search_without_a_match_prints_nothing(self):
        self.run_command("add", "Book the room")
        self.assertEqual(self.run_command("search", "zebra"), "")

    def test_search_without_a_word_is_a_usage_error(self):
        errors = io.StringIO()
        with redirect_stderr(errors), self.assertRaises(SystemExit) as raised:
            self.run_command("search")
        self.assertEqual(raised.exception.code, 2)
        self.assertIn("usage:", errors.getvalue())


if __name__ == "__main__":
    unittest.main()
