#!/usr/bin/env python3
"""Small Refactor, 214 Files, One Line entry.

Writes exactly one commit-message line to /output/entry.txt and prints it.
The champion line is held in a named constant below so the emitted text
has a single source of truth; every run therefore produces identical
bytes, with no trailing newline added to the file.
"""

import os

# Champion text: 97 characters, one line, kept byte-identical across runs.
CHAMPION_LINE = (
    "refactor: renamed one variable, 214 files (+214 -213); "
    "net change: one word, have a great weekend"
)
LINE = CHAMPION_LINE


def validate(text: str) -> str:
    """Assert the brief constraints and return the text unchanged.

    The entry must be a single non-blank line of 1-140 characters
    with no embedded newline or carriage return.
    """
    assert isinstance(text, str), "entry must be a string"
    assert text.strip(), "entry must not be blank or whitespace-only"
    assert "\n" not in text and "\r" not in text, (
        "entry must occupy exactly one line"
    )
    assert 1 <= len(text) <= 140, (
        f"entry length {len(text)} is outside the 1-140 character gate"
    )
    return text


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
