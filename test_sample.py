import unittest

from sample import line_count, slugify


class SlugifyTest(unittest.TestCase):
    def test_joins_words_with_single_hyphens(self):
        self.assertEqual(slugify("Hello, World!"), "hello-world")

    def test_drops_spaces_at_the_ends(self):
        self.assertEqual(slugify("  Release 2 notes  "), "release-2-notes")


class LineCountTest(unittest.TestCase):
    def test_counts_lines_and_none_in_empty_text(self):
        self.assertEqual(line_count("one\ntwo\nthree\n"), 3)
        self.assertEqual(line_count(""), 0)


if __name__ == "__main__":
    unittest.main()
