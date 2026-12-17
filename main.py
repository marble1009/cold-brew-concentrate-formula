#!/usr/bin/env python3
"""The 3-Minute Barista Cold Brew Concentrate Formula (make.fun, free entry).

Writes one recipe (<=180 chars) to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""
import os

# Ratio 1:8 concentrate; the salt pinch is the whole trick.
LINE = (
    "100g coarse-ground coffee + 800g cold water in a jar, stir, lid on, "
    "steep 16h at room temp, filter twice. Dilute 1:1. Secret: a pinch "
    "of salt kills bitterness."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if os.path.isdir(out_dir) and os.access(out_dir, os.W_OK):
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    else:
        print(LINE)


if __name__ == "__main__":
    main()
