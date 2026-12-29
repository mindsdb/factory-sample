"""A small function for the Engineering Factory's first run."""

import re


def slugify(title: str) -> str:
    """Turn a title into a URL slug: lowercase words joined by single hyphens.

    >>> slugify("Hello, World!")
    'hello-world'
    """
    return re.sub(r"[^a-z0-9]", "-", title.lower())


def initials(text: str) -> str:
    """Return the first letter of each whitespace-separated word, in upper case.

    >>> initials("ada lovelace")
    'AL'
    """
    return "".join(word[0].upper() for word in text.split())
