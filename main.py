#!/usr/bin/env python3
"""Emit a one-line commit message about a surprisingly wide refactor.

A rename that looked harmless touched 214 files, so the commit note
leans into the absurdity instead of pretending the change was small.
This program keeps that note honest and boring in every other respect:
one fixed sentence, checked for shape, written to /output/entry.txt
with no trailing newline and identical bytes on every run. It uses
only the standard library, touches no network, and rolls no dice.
"""

from pathlib import Path

MESSAGE = (
    "refactor: renamed one apparently load-bearing variable, 214 files; "
    "213 showed up for moral support, one brought snacks"
)
TARGET = Path("/output/entry.txt")


def check_message(text: str) -> None:
    if not isinstance(text, str):
        raise TypeError("message must be text")
    if text != text.strip():
        raise ValueError("message must not carry leading or trailing space")
    if "\n" in text or "\r" in text:
        raise ValueError("message must stay on a single line")
    if not 1 <= len(text) <= 140:
        raise ValueError("message length must be between 1 and 140 characters")
    if not text.isprintable():
        raise ValueError("message may only contain printable characters")
    text.encode("utf-8")


def emit(text: str, target: Path = TARGET) -> None:
    check_message(text)
    payload = text.encode("utf-8")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(payload)


def main() -> None:
    emit(MESSAGE)


if __name__ == "__main__":
    main()
