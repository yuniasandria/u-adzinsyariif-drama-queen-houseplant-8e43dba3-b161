#!/usr/bin/env python3
"""Drama Queen Houseplant: a one-line grudge from an unwatered plant.

Writes exactly one line of text to /output/entry.txt.
Pure standard library only.
"""

import os
import sys

LINE = "My last leaf fell at 3 a.m. I heard it hit the floor and I have been holding a grudge ever since."
OUTPUT_PATH = "/output/entry.txt"


def main():
    if not 1 <= len(LINE) <= 140:
        print("error: line must be 1 to 140 characters", file=sys.stderr)
        sys.exit(1)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print("Wrote entry to " + OUTPUT_PATH)


if __name__ == "__main__":
    main()
