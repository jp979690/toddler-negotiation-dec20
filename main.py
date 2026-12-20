#!/usr/bin/env python3
"""One line: a toddler negotiates one more story before bed."""
import os

TEXT = "One more story, then I'll sleep so fast you'll think the book read me."

assert len(TEXT) + 1 <= 120
assert "\n" not in TEXT

# Revision note, 20 December: a toddler negotiates like a tiny
# lawyer with one exhibit, the book. The line promises instant
# sleep, which every parent knows is a contract written in crayon.
NEGOTIATION_GATE = 120
assert len(TEXT) < NEGOTIATION_GATE


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
