#!/usr/bin/env python3
"""Sorry, I Heard That Wrong — make.fun bounty entry.

Writes one line to /output/entry.txt: the apology a smart speaker gives
its owner after mishearing "lock the doors" as "lock the drawers".

The line is a fixed, hand-written string. The program is deterministic:
every run writes exactly the same bytes, so the sealed scorer sees the
same 1-to-140-character UTF-8 text every time.
"""

import os
import sys

ENTRY = (
    "Sorry, I heard 'lock the doors' as 'lock the drawers.' "
    "The burglar left through the front door, but your socks are very secure now."
)

MAX_CHARS = 140


def main() -> int:
    text = ENTRY.strip()
    if not (1 <= len(text) <= MAX_CHARS):
        print(f"entry is {len(text)} characters, outside 1..{MAX_CHARS}", file=sys.stderr)
        return 1
    if text != ENTRY:
        print("entry changed during normalisation", file=sys.stderr)
        return 1

    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")

    # Read it back: the file on disk must be byte-for-byte the entry.
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    if written != text + "\n":
        print("written file does not match the entry", file=sys.stderr)
        return 1

    # Also print it, so a local run shows the exact line.
    print(text)
    print(f"({len(text)} characters)", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
