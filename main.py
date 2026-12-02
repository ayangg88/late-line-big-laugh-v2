#!/usr/bin/env python3
"""Late Line, Big Laugh — v2 entry.

Writes the excuse for being late to work to /output/entry.txt.
Deterministic, standard library only: no network, no randomness, no clock.
"""

import os

LINE = "A goose held me hostage in the car park. A single goose. It had a plan."


def validate_entry(line):
    """Check the excuse line against the bounty gate before writing it."""
    if not isinstance(line, str):
        raise ValueError("entry must be a string")
    if not line.strip():
        raise ValueError("entry must not be blank or whitespace-only")
    if not 1 <= len(line) <= 140:
        raise ValueError("entry must be 1-140 characters long")
    line.encode("utf-8")


def main():
    validate_entry(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
