#!/usr/bin/env python3
"""Smoke Detector Restaurant Review — a make.fun bounty entry.

Prints a single-line restaurant review written by a kitchen smoke
detector, and writes the same line to /output/entry.txt.
"""

import os

ENTRY = (
    "★☆☆☆☆ Ambiance: me, screaming. Service: a chair and a broom. "
    "Cuisine: charcoal. I'm a smoke detector, not your dinner bell."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
