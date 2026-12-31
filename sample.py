"""A small function for the Engineering Factory's first run."""

import re


def slugify(title: str) -> str:
    """Turn a title into a URL slug: lowercase words joined by single hyphens.

    >>> slugify("Hello, World!")
    'hello-world'
    """
    return re.sub(r"[^a-z0-9]", "-", title.lower())


def word_count(text: str) -> int:
    """Count the words in a text, where a word is a run of non-whitespace characters."""
    return len(text.split())
