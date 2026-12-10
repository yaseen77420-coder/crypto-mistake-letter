#!/usr/bin/env python3
"""Entry for "Write the Letter a Friend Needs After Their First Crypto Mistake".

Writes one short, warm letter (at most 700 characters) to /output/entry.txt:
how the mistake feels, one honest lesson, and real encouragement.
Standard library only, no network, reads nothing.
"""

import os

MAX_CHARS = 700  # the sealed scorer's limit for this bounty

LETTER = (
    "Hey. I know how that feels — the 3 a.m. refresh, the sinking stomach, "
    "the urge to sell everything before it gets worse. I did exactly that "
    "once, and the price had bounced back by Friday.\n\n"
    "Here's the one thing I'd keep: never make a money decision at 3 a.m. "
    "Sleep on it, write down why you bought in the first place, and only "
    "sell in daylight if that reason changed.\n\n"
    "You didn't lose your judgment, you just paid tuition for it. The "
    "market will still be there tomorrow — and so will you."
)

assert LETTER.strip(), "entry must not be only white space"
assert 1 <= len(LETTER) <= MAX_CHARS, f"entry must be 1-{MAX_CHARS} characters"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LETTER + "\n")


if __name__ == "__main__":
    main()
