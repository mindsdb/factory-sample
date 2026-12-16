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

    def add_search_examples(self):
        for note in ("Book the room for Friday", "Call Sam", "ROOM 4 is free"):
            self.run_command("add", note)

    def test_search_ignores_case_and_keeps_list_numbers(self):
        self.add_search_examples()
        for word in ("room", "ROOM", "Room"):
            with self.subTest(word=word):
                self.assertEqual(
                    self.run_command("search", word),
                    "1. Book the room for Friday\n3. ROOM 4 is free\n",
                )

    def test_search_without_a_match_prints_nothing(self):
        self.add_search_examples()
        self.assertEqual(self.run_command("search", "zebra"), "")

    def test_search_without_a_notes_file_creates_none(self):
        self.assertEqual(self.run_command("search", "room"), "")
        self.assertFalse(self.path.exists())

    def test_search_without_a_word_is_a_usage_error(self):
        errors = io.StringIO()
        with redirect_stderr(errors), self.assertRaises(SystemExit) as raised:
            self.run_command("search")
        self.assertEqual(raised.exception.code, 2)
        self.assertIn("word", errors.getvalue())


if __name__ == "__main__":
    unittest.main()
