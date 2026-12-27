#!/usr/bin/env python3
"""Write the coffee machine's one-line Monday excuse."""

import os

LINE = "I'm rationing Monday's drip: one drop for every hour my descale light has blinked at you, ignored, since October."


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
