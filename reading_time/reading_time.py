"""Estimate how long a text takes to read."""

from words import count_words

WORDS_PER_MINUTE = 200


def reading_minutes(text: str) -> int:
    """Whole minutes to read the text, and at least one."""
    return max(1, round(count_words(text) / WORDS_PER_MINUTE))
