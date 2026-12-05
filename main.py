#!/usr/bin/env python3
"""Sell a Comb to a Bald Man in One Line — entry 3.

Writes one sales line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

The line sells a diary to a goldfish: a fresh absurd product/buyer pair
(the judge's brief rewards an unexpected pair over the comb retold),
pitched dead straight — thing, price, a reason a buyer could act on —
with the laugh landing in the last few words.
"""

import os
import sys

LINE = (
    "Diary for a goldfish, $7 \u2014 365 pages, one per day, "
    "because with a three-second memory every morning is a fresh start."
)

MAX_CHARS = 199


def main() -> int:
    text = LINE.strip()
    if not text:
        print("entry line is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(f"entry line is {len(text)} chars, over the {MAX_CHARS} limit",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if "\n" in text or "\r" in text:
        print("entry line must be a single line", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote {len(text)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
