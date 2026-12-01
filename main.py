#!/usr/bin/env python3
"""Robot vacuum dating bio: emit one line to /output/entry.txt."""

import os

BIO = (
    "Low-maintenance, great listener, terrible at stairs. "
    "I'll map your flat on date one and eat one sock by date three."
)

MAX_CHARS = 160


def build_entry():
    text = BIO.strip()
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry must be between 1 and 160 characters")
    return text


def main():
    os.makedirs("/output", exist_ok=True)
    path = os.path.join("/output", "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(build_entry())
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
