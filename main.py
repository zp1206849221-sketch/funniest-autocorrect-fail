"""Funniest autocorrect fail entry.

The joke: an autocorrect swaps "peanuts" for something far worse in a
polite text to the host, right before dinner.
"""

import os

OUTPUT_PATH = "/output/entry.txt"
MAX_LENGTH = 200

SETUP = "Hi Mrs. Carter, quick heads-up before dinner:"
PUNCHLINE = "I'm deathly allergic to penis, so please don't serve any tonight."


def build_line():
    """Assemble the finished entry from its two parts."""
    return SETUP + " " + PUNCHLINE


def validate(line):
    """The entry must be exactly one non-empty line within the limit."""
    assert line, "entry must not be empty"
    assert "\n" not in line, "entry must be a single line"
    assert len(line) <= MAX_LENGTH, "entry exceeds %d characters" % MAX_LENGTH


def verify_written(expected):
    """Re-read the file and refuse to finish if the disk copy differs."""
    with open(OUTPUT_PATH, encoding="utf-8", newline="") as f:
        actual = f.read()
    assert actual == expected, "written entry does not match the line"


def main():
    line = build_line()
    validate(line)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    verify_written(line)


if __name__ == "__main__":
    main()
