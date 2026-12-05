#!/usr/bin/env python3
"""Entry for make.fun S3-08: The Excuse You Blurt Out After Wiping Production.

The program holds a single excuse line (1-140 characters, the competition
gate) and writes it verbatim to entry.txt inside $MAKEFUN_OUTPUT_DIR.
No network, no randomness, stdlib only: the same input always produces
the same file, byte for byte.

The line is written with no trailing newline so the file content is
exactly the excuse, character for character.
"""

import os
import sys

# The em dash inside the line is U+2014, part of the excuse as written;
# keep it intact — swapping it for a hyphen would change the entry.
LINE = "Don't worry, I have a backup — from 2019, when we had 14 users and one of them was me."


def main() -> int:
    """Validate the line, write it to entry.txt, verify the write."""
    if not 1 <= len(LINE) <= 140:
        print(f"error: line is {len(LINE)} chars, must be 1-140", file=sys.stderr)
        return 1
    if LINE != LINE.strip():
        print("error: line has leading or trailing whitespace", file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")

    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)

    with open(path, encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != LINE:
        print("error: read-back verification failed", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
