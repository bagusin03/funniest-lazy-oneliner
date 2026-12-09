#!/usr/bin/env python3
"""The Funniest Lazy One-Liner — make.fun entry.

Writes one lazy one-liner (max 200 characters) to /output/entry.txt.
Stdlib only, offline, deterministic.
"""

import os

MAX_CHARS = 200  # competition cap: entry must be 1–200 characters

ENTRY = "I set five alarms to wake up early, snoozed all five, then set a sixth just to apologize to the first five."

assert "\n" not in ENTRY, "entry must be a single line"
assert 1 <= len(ENTRY) <= MAX_CHARS, "entry must be 1–200 characters"


def main() -> None:
    out_path = "/output/entry.txt"
    os.makedirs("/output", exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(out_path)


if __name__ == "__main__":
    main()
