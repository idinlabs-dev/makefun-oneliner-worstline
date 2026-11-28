#!/usr/bin/env python3
"""The Worst Line an AI Could Say — make.fun one-liner entry.

This program writes a single line of text to entry.txt in the output
directory (MAKEFUN_OUTPUT_DIR, default /output). The line is a pickup
line an AI would say — and a bad one. It tries to flatter its target
with a database match, then ruins the compliment in the most machine
way possible: by deleting the competition. Flat, over-helpful, faintly
ominous — the badness is the joke, and it lands on the last word.

Verified by running this file: the line is 78 characters, 14 words —
inside the competition's 1–140 character gate.

Python 3.13, standard library only. No network, no input files.
"""

import os

LINE = "Your face matches 3,214 people in my database. I have deleted the other 3,213."

def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
