#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire — make.fun entry.

The pitch reframes four centuries of night shifts as a labour problem with
a one-bottle solution: SPF 50 buys a lunch break in the sun, and immortality
finally gets a day off. A single line, 132 characters, that sells sunscreen
to a vampire — sunscreen and vampire both unmistakable, a fresh angle (the
night shift / day off, not the usual coffin, mirror or garlic joke) and a
reason to buy by the end of the line, not a joke that forgets the product. The program writes the line to
/output/entry.txt, the file the sealed gate reads: UTF-8, a single line of
1 to 199 characters.
"""

import os

LINE = (
    "Four hundred years of night shifts, and one bottle of SPF 50 buys you a lunch break "
    "in the sun \u2014 immortality finally gets a day off."
)

OUTPUT_PATH = "/output/entry.txt"


def main():
    assert "\n" not in LINE and 1 <= len(LINE) <= 199, "entry must be one line of 1 to 199 characters"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(OUTPUT_PATH, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
