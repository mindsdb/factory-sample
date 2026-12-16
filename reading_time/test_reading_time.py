import unittest

from reading_time import reading_minutes


class ReadingTimeTest(unittest.TestCase):
    def test_a_short_text_takes_one_minute(self):
        self.assertEqual(reading_minutes("A short note."), 1)

    def test_words_on_one_line(self):
        self.assertEqual(reading_minutes("word " * 600), 3)

    def test_words_on_separate_lines(self):
        self.assertEqual(reading_minutes("word\n" * 600), 3)


if __name__ == "__main__":
    unittest.main()
