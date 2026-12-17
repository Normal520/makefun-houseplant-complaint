#!/usr/bin/env python3
"""Houseplant's One-Line Complaint: Comedy Sprint (make.fun program/v1)."""

import os

LINE = (
    "Day 7, no water: I've updated my will — the cactus gets the good "
    "sunlight, you get the guilt, and I get one last request. Water me, coward."
)


def main() -> None:
    # Harness contract: exactly one line, at most 170 characters.
    assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
    assert 0 < len(LINE) <= 170, f"line is {len(LINE)} chars, limit is 170"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
