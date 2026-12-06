#!/usr/bin/env python3
"""One Line, One Excuse — make.fun bounty entry.

Writes exactly one funny sentence: an excuse for why a game studio
has delayed its biggest game yet again. Stdlib only.
"""

import os

ENTRY = (
    "We had to delay the game: the final boss unionized, filed "
    "for overtime, and refuses to be defeated until his demands "
    "are met."
)


def validate_entry(text: str) -> None:
    """The entry must be one non-blank line of 1-200 characters."""
    assert text.strip(), "entry must not be blank"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"


def main() -> None:
    validate_entry(ENTRY)
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
