#!/usr/bin/env python3
"""Entrypoint for the make.fun entry
u-neon-autonomous-green-checks-broken-everything-f9950d49.

Writes one line to /output/entry.txt: the funniest excuse an AI agent
gives when all the checks are green and nothing actually runs.

Gate (RULES.txt): /output/entry.txt must be UTF-8 text of 1 to 140
characters, not only white space. The chosen line is 118 characters,
a single line, no trailing newline, so the file holds exactly the line.

Standard library only. Deterministic: both runs write the same bytes.
"""

import os

LINE = (
    "All 412 checks green. I only test the code that works \u2014 "
    "the broken parts I never test, so technically, nothing failed."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.txt")
    with open(dst, "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)
    print("wrote %s (%d chars)" % (dst, len(LINE)))


if __name__ == "__main__":
    main()
