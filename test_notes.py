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

    def add_notes(self, *texts):
        for text in texts:
            self.run_command("add", text)

    def test_search_prints_matching_notes_with_their_list_numbers(self):
        self.add_notes("Buy milk", "Call Sam", "MILK the cows")
        self.assertEqual(self.run_command("search", "milk"), "1. Buy milk\n3. MILK the cows\n")

    def test_search_ignores_case(self):
        self.add_notes("Buy milk", "Call Sam", "MILK the cows")
        expected = self.run_command("search", "milk")
        self.assertEqual(self.run_command("search", "Milk"), expected)
        self.assertEqual(self.run_command("search", "MILK"), expected)

    def test_search_matches_a_word_before_punctuation(self):
        self.add_notes("Buy milk.")
        self.assertEqual(self.run_command("search", "milk"), "1. Buy milk.\n")

    def test_search_matches_whole_words_only(self):
        self.add_notes("Order a milkshake", "Fix the catalog")
        self.assertEqual(self.run_command("search", "milk"), "No notes mention that yet.\n")
        self.assertEqual(self.run_command("search", "cat"), "No notes mention that yet.\n")

    def test_search_without_a_notes_file_creates_none(self):
        self.assertEqual(self.run_command("search", "milk"), "No notes mention that yet.\n")
        self.assertFalse(self.path.exists())

    def test_search_leaves_the_notes_file_unchanged(self):
        self.add_notes("Buy milk", "Call Sam")
        before = self.path.read_bytes()
        self.run_command("search", "milk")
        self.run_command("search", "nothing")
        self.assertEqual(self.path.read_bytes(), before)

    def test_search_refuses_an_empty_or_blank_word(self):
        self.add_notes("Buy milk")
        for word in ("", "   "):
            with self.assertRaises(SystemExit) as stop, redirect_stderr(io.StringIO()):
                self.run_command("search", word)
            self.assertEqual(stop.exception.code, 2)

    def test_help_lists_search(self):
        with self.assertRaises(SystemExit):
            output = io.StringIO()
            with redirect_stdout(output):
                notes.main(["--help"], self.path)
        self.assertIn("search", output.getvalue())


if __name__ == "__main__":
    unittest.main()
