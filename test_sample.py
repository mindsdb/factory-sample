import unittest

from sample import slugify


class SlugifyTest(unittest.TestCase):
    def test_joins_words_with_single_hyphens(self):
        self.assertEqual(slugify("Hello, World!"), "hello-world")

    def test_drops_spaces_at_the_ends(self):
        self.assertEqual(slugify("  Release 2 notes  "), "release-2-notes")


if __name__ == "__main__":
    unittest.main()
