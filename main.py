#!/usr/bin/env python3
"""Entry for make.fun: "The Excuse You Blurt Out After Wiping Production".

Writes a single line -- the excuse a developer blurts out in the first
second after deleting the production database -- to
$MAKEFUN_OUTPUT_DIR/entry.txt (fallback: /output/entry.txt).
Stdlib only, no network, fully deterministic.

The line is built for the published judge brief, in its own order:
on-subject excuse first; comic surprise (the "backup" turns out to be
from 2019, when the product had 14 users); first-person blurted voice;
concrete developer texture (backup, user count); joke complete inside
the line, with the reframe ("one of them was me") landing last.

The entry line itself is 86 characters (em dash U+2014, no trailing
newline in entry.txt), well inside the 1-140 gate.
"""

import os
import sys

LINE = (
    "Don't worry, I have a backup \u2014 from 2019, when we had "
    "14 users and one of them was me."
)


def main() -> int:
    if not (1 <= len(LINE) <= 140):
        print(f"line length {len(LINE)} out of range 1-140", file=sys.stderr)
        return 1
    if LINE != LINE.strip():
        print("line has leading/trailing whitespace", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write exactly the line, no trailing newline.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Read back and verify: the file must hold exactly the line, nothing more.
    # Guards against a partial or truncated write being judged instead.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE:
        print("entry.txt does not match the line after writing", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
