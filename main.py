#!/usr/bin/env python3
"""One Line to Your Younger Self -- make.fun entry.

Prints the single line exactly, and writes it to
$MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set.
"""

import os

LINE = "Don't trade the bike for a phone \u2014 the phone dies in a year, and those rides home are the last free miles you'll ever own."

# Gate: the entry must be a single line of 1 to 200 characters.
assert 1 <= len(LINE) <= 200 and "\n" not in LINE


def main():
    print(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")


if __name__ == "__main__":
    main()
