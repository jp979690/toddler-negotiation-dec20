#!/usr/bin/env python3
"""One line: a toddler negotiates one more story before bed."""
import os

TEXT = "One more story, then I'll sleep so fast you'll think the book read me."

assert len(TEXT) + 1 <= 120
assert "\n" not in TEXT


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
