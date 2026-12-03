#!/usr/bin/env python3
"""The One-Line Laugh-Off — make.fun entry.

Writes one funny line to entry.txt in the output directory
($MAKEFUN_OUTPUT_DIR when set, else /output), then reads it back
and checks it byte for byte against what was meant to be written.

Gate (sealed scorer): /output/entry.txt must be UTF-8 text of
1 to 200 characters, not only white space. This line is 56
characters, one line, no trailing newline.
"""

import os
import sys

ENTRY = "I told my phone I needed space, so it deleted my photos."


def build_entry():
    """Return the one line that is the whole entry."""
    return ENTRY


def main():
    text = build_entry()
    # Gate self-check: 1-200 characters, not only white space, single line.
    if not (1 <= len(text) <= 200):
        print(f"entry is {len(text)} characters, outside 1-200", file=sys.stderr)
        sys.exit(1)
    if not text.strip():
        print("entry is blank", file=sys.stderr)
        sys.exit(1)
    if "\n" in text:
        print("entry must be a single line", file=sys.stderr)
        sys.exit(1)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)

    # Read back and verify byte for byte.
    with open(path, "rb") as f:
        written = f.read()
    if written != text.encode("utf-8"):
        print("read-back mismatch", file=sys.stderr)
        sys.exit(1)

    print(f"Wrote {len(text)} characters to {path}")


if __name__ == "__main__":
    main()
