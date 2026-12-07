#!/usr/bin/env python3
"""One Line Only: The Late-for-Work Excuse Contest.

Writes a single original one-line excuse for being late to work into
the output directory (MAKEFUN_OUTPUT_DIR when set, else /output/entry.txt).
Standard library only; no network, no git history, no files outside this
repository are read at run time.
"""

import os

LINE = (
    "Sorry I\u2019m late \u2014 the lift jammed between floors and I spent "
    "twenty minutes trapped with a groom rehearsing his vows."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
