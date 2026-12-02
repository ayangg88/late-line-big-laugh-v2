#!/usr/bin/env python3
"""Late Line, Big Laugh — v2 entry.

Writes the excuse for being late to work to /output/entry.txt.
Deterministic, standard library only: no network, no randomness, no clock.
"""

import os

LINE = "A goose held me hostage in the car park. A single goose. It had a plan."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
