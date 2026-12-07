#!/usr/bin/env python3
"""Indonesia in One Line — make.fun bounty entry.

The program holds one sentence that sells Indonesia to a reader
who has never been there: a dawn, a sunset, a taste, a sound, a smile.
It prints that sentence and nothing else.
"""

MAX_CHARS = 280

LINE = "From sunrise over Bromo to sunset on Raja Ampat's turquoise reefs, Indonesia serves rendang at dawn, gamelan at dusk, and smiles everywhere — come hungry, leave changed."


def build_line():
    """Return the entry line, checked against the 280-character limit."""
    if len(LINE) > MAX_CHARS:
        raise ValueError("entry line is longer than 280 characters")
    return LINE


def main():
    # One line out, exactly as the judges will read it.
    print(build_line())


if __name__ == "__main__":
    main()
