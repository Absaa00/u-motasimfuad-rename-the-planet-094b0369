#!/usr/bin/env python3
"""Rename the Planet — one funny new name for Jupiter, plus the why.

Deterministic, no network, no randomness: writes the same single line
to /output/entry.txt on every run.
"""

import os

ENTRY = (
    "Jupiter is now 'Middle Management': 1,300 Earths of bulk, "
    "one storm that's raged 300 years, and it still takes credit "
    "for shielding us from asteroids."
)


def main() -> None:
    line = ENTRY.strip()
    assert 1 <= len(line) <= 200, f"entry is {len(line)} chars, must be 1-200"
    assert "\n" not in line, "entry must be a single line"
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
