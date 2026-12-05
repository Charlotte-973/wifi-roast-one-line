#!/usr/bin/env python3
"""Write one brutal Wi-Fi roast line to $MAKEFUN_OUTPUT_DIR/entry.txt."""

import os

LINE = "My Wi-Fi only works in one corner of the flat, so I pay rent for four rooms and live in a square metre of signal — the most expensive square metre I own."


def main():
    if not LINE or not LINE.strip():
        raise SystemExit("entry line is empty")
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("entry line must be a single line")
    if len(LINE) > 180:
        raise SystemExit("entry line exceeds 180 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    with open(out_path, "r", encoding="utf-8") as f:
        if f.read() != LINE + "\n":
            raise SystemExit("read-back verification failed")
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
