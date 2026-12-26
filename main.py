#!/usr/bin/env python3
"""Two Drops Left: write the passive-aggressive coffee machine note.

Stdlib only. Writes one line (<=180 chars) to /output/entry.txt,
falling back to $MAKEFUN_OUTPUT_DIR/entry.txt, then ./entry.txt.
"""

import os
import sys

ENTRY = (
    "Thank you for leaving exactly two drops; the 14 of us will share "
    "them by eyedropper at 9:04 a.m. \u2014 HR calls it team building."
)

MAX_CHARS = 180


def output_path() -> str:
    """Pick the first writable destination, in kit order."""
    candidates = []
    if os.path.isdir("/output"):
        candidates.append("/output/entry.txt")
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        candidates.append(os.path.join(env_dir, "entry.txt"))
    candidates.append(os.path.join(os.getcwd(), "entry.txt"))
    for path in candidates:
        parent = os.path.dirname(path) or "."
        if os.path.isdir(parent) and os.access(parent, os.W_OK):
            return path
    return candidates[-1]


def main() -> int:
    line = ENTRY.strip()
    if not line or len(line) > MAX_CHARS:
        print(f"entry invalid: {len(line)} chars (limit {MAX_CHARS})", file=sys.stderr)
        return 1
    path = output_path()
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(f"wrote {len(line)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
