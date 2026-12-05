#!/usr/bin/env python3
"""Roast Wi-Fi entry: write one brutal line about the router that only
works in one corner of the flat to $MAKEFUN_OUTPUT_DIR/entry.txt."""

import os

LINE = (
    "My Wi-Fi only works in one corner of the flat, so I pay rent for "
    "four rooms and live in a square metre of signal \u2014 the most "
    "expensive square metre I own."
)


def main():
    line = LINE
    if not line or not line.strip():
        raise SystemExit("entry line is empty")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry line must be a single line")
    if len(line) > 180:
        raise SystemExit("entry line exceeds 180 characters")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")

    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")

    os.chmod(out_path, 0o644)

    # Read-back verification: what landed on disk must be exactly the
    # validated line plus one trailing newline, nothing more.
    with open(out_path, "r", encoding="utf-8", newline="") as fh:
        written = fh.read()
    if written != line + "\n":
        raise SystemExit("read-back mismatch: entry.txt does not match the validated line")


if __name__ == "__main__":
    main()
