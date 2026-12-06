#!/usr/bin/env python3
"""47 Tabs, One Typo -- make.fun bounty entry.

Writes a single line to /output/entry.txt (or $OUTPUT_DIR/entry.txt).
Stdlib only, deterministic.
"""

import os

LINE = (
    "I opened 47 tabs to fix one typo because tab 41 is a 2009 forum "
    "thread insisting 'teh' is correct, and I refuse to lose an "
    "argument to a website that died in 2011."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR") or "/output"
    if not os.path.isdir(out_dir):
        os.makedirs(out_dir, mode=0o755, exist_ok=True)
        os.chmod(out_dir, 0o755)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
