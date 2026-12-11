#!/usr/bin/env python3
"""Write the 3 a.m. refactor commit message to /output/entry.txt.

The bounty wants one sentence of about twenty-five words; this one is 28.
"""

import os

LINE = "Refactored the entire auth system at 3 a.m. because the comments said TODO and I take instructions literally, and all tests pass, though definitions of pass may vary."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
