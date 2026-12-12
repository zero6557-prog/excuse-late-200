"""Funniest One-Line Excuse for Being Late - entry program.

Writes the excuse line to /output/entry.txt.
"""

import os

LINE = (
    "Sorry I'm late: my toddler hid my shoe in the fridge, "
    "and I found it chilling with the leftovers."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
