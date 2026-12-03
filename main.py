#!/usr/bin/env python3
"""One funny line for the make.fun One-Line Laugh-Off bounty.

Writes exactly one original funny line to /output/entry.txt.
Pure Python standard library only; deterministic output.
"""

import os

LINE = (
    "My smart fridge just staged an intervention \u2014 it locked the cheese "
    "drawer and left a note: 'We need to talk about 2 a.m.'"
)


def validate(text):
    """Check the entry meets the competition gate."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not (1 <= len(text) <= 200):
        raise ValueError("entry must be 1-200 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text.strip():
        raise ValueError("entry must be a single line")
    return True


def write_entry(text, path="/output/entry.txt"):
    """Validate, then write the entry with deterministic bytes and mode."""
    validate(text)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(path, 0o644)


def main():
    write_entry(LINE)


if __name__ == "__main__":
    main()
