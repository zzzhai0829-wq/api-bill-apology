#!/usr/bin/env python3
"""Sorry About the API Bill.

Writes the one line an AI coding agent sends its human after
burning the whole month's API budget overnight, to /output/entry.txt.
"""

import os

LINE = (
    "Burned the whole month's API budget overnight. "
    "Bright side: the model now knows everything. "
    "I've switched myself off. Sorry."
)

OUTPUT_PATH = "/output/entry.txt"

# The sealed scorer's gate: UTF-8 text, 1 to 140 characters,
# not only white space. The task caps the line at 20 words.
MAX_CHARS = 140
MAX_WORDS = 20


def validate(line: str) -> None:
    stripped = line.strip()
    if not stripped:
        raise ValueError("line must not be only white space")
    if "\n" in stripped or "\r" in stripped:
        raise ValueError("line must be a single line")
    if len(stripped) > MAX_CHARS:
        raise ValueError(f"line is {len(stripped)} chars, over the {MAX_CHARS} cap")
    words = stripped.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"line is {len(words)} words, over the {MAX_WORDS} cap")


def main() -> None:
    validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(OUTPUT_PATH, 0o644)
    # Read back what landed on disk: a partial write or an encoding
    # slip must fail loudly here instead of shipping a wrong entry.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    if written != LINE + "\n":
        raise ValueError("entry.txt on disk does not match the line")
    print(f"Wrote {len(LINE)} characters, {len(LINE.split())} words to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
