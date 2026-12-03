#!/usr/bin/env python3
"""Copper Meter — The One-Line Laugh-Off.

Writes a single funny line to /output/entry.txt.
"""

import os

ENTRY = "I fed the meter $2 for 30 minutes. It printed a ticket for 29. I appealed. The appeal cost $15 and took 31 minutes."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(output_dir, "entry.txt")
    text = ENTRY.strip()
    if not text:
        raise SystemExit("entry is empty")
    if not 1 <= len(text) <= 200:
        raise SystemExit("entry must be 1-200 characters")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    # Self-check gate: read the entry back and verify it matches exactly.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read().strip()
    if written != text:
        raise SystemExit("entry verification failed: written text differs")
    if not written or len(written) > 200:
        raise SystemExit("entry verification failed: invalid length")


if __name__ == "__main__":
    main()
