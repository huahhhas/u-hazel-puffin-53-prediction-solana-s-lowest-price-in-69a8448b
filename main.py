#!/usr/bin/env python3
"""Prediction: Solana's lowest price in the next 24 hours.

Writes exactly one line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Stdlib only, no network calls.
"""
import os

LINE = "$57.14 — dips under today's $58.68 low toward the $56.49 Dec 6 floor after the Dec 4 crash to $52.00, 7-day slide still -17%."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
