#!/usr/bin/env python3
"""Print one honest line from a wallet the day after payday.

The line is written to /output/entry.txt when that directory can be
created, and is always printed to stdout.
"""

import os

LINE = (
    "Stop shaking me — yesterday's $1,200 is now rent, $58 of "
    "ramen-for-two you ate alone, and a $75 ticket to see a band "
    "you called 'mid' on Tuesday."
)


def main() -> None:
    """Write the entry line to /output/entry.txt and print it."""
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as entry:
            entry.write(LINE)
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
