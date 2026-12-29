import unittest

from sample import initials, slugify


class SlugifyTest(unittest.TestCase):
    def test_joins_words_with_single_hyphens(self):
        self.assertEqual(slugify("Hello, World!"), "hello-world")

    def test_drops_spaces_at_the_ends(self):
        self.assertEqual(slugify("  Release 2 notes  "), "release-2-notes")


class InitialsTest(unittest.TestCase):
    def test_initials_two_words(self):
        self.assertEqual(initials("ada lovelace"), "AL")

    def test_initials_extra_spaces(self):
        self.assertEqual(initials("  ada   lovelace  "), "AL")

    def test_initials_hyphen(self):
        # Fails on purpose: a hyphen doesn't separate words, so this returns "J".
        self.assertEqual(initials("jean-paul"), "JP")


if __name__ == "__main__":
    unittest.main()
