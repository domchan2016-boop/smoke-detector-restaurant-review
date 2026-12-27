#!/usr/bin/env python3
"""Smoke Detector Restaurant Review — a make.fun bounty entry.

The joke: a kitchen smoke detector reviews the restaurant it hangs in,
rating the ambiance, service, and cuisine from its own point of view.

Behaviour (kept intentionally minimal for the bounty runner):
- Prints the one-line review (ENTRY) to stdout.
- Writes the same line, plus a trailing newline, to /output/entry.txt,
  creating the /output directory first if it does not already exist.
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
