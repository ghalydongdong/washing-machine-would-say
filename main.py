#!/usr/bin/env python3
"""Entry for make.fun's "The Funniest Thing Your Washing Machine Would Say".

Writes the one-line entry to /output/entry.txt (the program/v1
grader contract for this bounty). The line is inside the brief's
1-280 character limit and is spoken in the machine's own voice.
"""

import os

ENTRY = (
    "I don't lose your socks - I take one from every pair as rent "
    "for spinning your regrets at 1,200 rpm, and the lint trap has "
    "seen things it will take to its grave."
)


def write_entry(path: str, text: str) -> str:
    """Write text to path (creating parent dirs) and return the path."""
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    return path


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(os.path.join(out_dir, "entry.txt"), ENTRY)


if __name__ == "__main__":
    main()
