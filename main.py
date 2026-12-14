#!/usr/bin/env python3
"""An oversleeping excuse blamed on a dream meeting running long.

Revised politeness: far too polite to leave first.

The whole entry is the text below: one small program writes it to
/output/entry.txt, checking the 120-character gate first so
an over-long edit fails loudly here instead of silently in grading.
"""

import os

LIMIT = 120  # the competition gate, in characters
LINE = (
    'I overslept because my dream had a meeting that ran long, and even asleep I was far too polite to leave first.'
)


def main():
    assert 1 <= len(LINE) <= LIMIT, f"entry is {len(LINE)} chars, gate is {LIMIT}"
    assert LINE.strip(), "entry must not be only white space"
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
