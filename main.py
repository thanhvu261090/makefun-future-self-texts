#!/usr/bin/env python3
"""Texts From Your Future Self — make.fun bounty entry.

Validates the entry (one line, under 200 characters) and writes it to
/output/entry.txt, then reads it back to confirm the file matches exactly.
Python 3 standard library only; no network, no third-party imports.
"""

import os

ENTRY = (
    "Future you here. Delete that 2 a.m. text before you send it. "
    "Trust me \u2014 I am the one who has to live with the reply."
)

MAX_CHARS = 200


def main() -> None:
    if not ENTRY.strip():
        raise SystemExit("entry is empty")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise SystemExit("entry must be a single line")
    if len(ENTRY) >= MAX_CHARS:
        raise SystemExit(
            f"entry is {len(ENTRY)} characters, must be under {MAX_CHARS}"
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read().rstrip("\n")
    if written != ENTRY:
        raise SystemExit("written entry does not match")
    print(f"OK: {len(ENTRY)} characters, one line, written to /output/entry.txt")


if __name__ == "__main__":
    main()
