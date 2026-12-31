"""A small function for the Engineering Factory's first run."""

import re


def slugify(title: str) -> str:
    """Turn a title into a URL slug: lowercase words joined by single hyphens.

    >>> slugify("Hello, World!")
    'hello-world'
    """
    return re.sub(r"[^a-z0-9]", "-", title.lower())


def line_count(text: str) -> int:
    """Count the lines in text, as str.splitlines() splits them.

    >>> line_count("a\\nb\\n")
    2
    """
    return len(text.splitlines())
