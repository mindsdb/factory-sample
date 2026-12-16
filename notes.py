"""Keep short notes in a file, one note per line.

    python3 notes.py add "Book the room for Friday"
    python3 notes.py list
    python3 notes.py search room
"""

from __future__ import annotations

import argparse
from pathlib import Path

NOTES_FILE = Path("notes.txt")


def read_notes(path: Path) -> list[str]:
    """The notes in the file, oldest first. A file that doesn't exist holds none."""
    if not path.exists():
        return []
    return path.read_text(encoding="utf-8").splitlines()


def add_note(path: Path, text: str) -> None:
    """Add a note after the others. Its line breaks become spaces, so it stays on one line."""
    with path.open("a", encoding="utf-8") as file:
        file.write(" ".join(text.split()) + "\n")


def numbered(notes: list[str]) -> list[str]:
    """The notes as the list command prints them, numbered from 1."""
    return [f"{number}. {note}" for number, note in enumerate(notes, start=1)]


def search_notes(notes: list[str], word: str) -> list[str]:
    """The numbered lines of the notes that hold the word, in upper or lower case."""
    wanted = word.casefold()
    return [line for note, line in zip(notes, numbered(notes)) if wanted in note.casefold()]


def main(arguments: list[str] | None = None, path: Path = NOTES_FILE) -> None:
    parser = argparse.ArgumentParser(description="Keep short notes in a file.")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("add", help="add a note").add_argument("text")
    commands.add_parser("list", help="list every note with its number")
    commands.add_parser("search", help="list the notes that hold a word").add_argument("word")
    options = parser.parse_args(arguments)

    if options.command == "add":
        add_note(path, options.text)
    elif options.command == "search":
        for line in search_notes(read_notes(path), options.word):
            print(line)
    else:
        print("\n".join(numbered(read_notes(path))))


if __name__ == "__main__":
    main()
