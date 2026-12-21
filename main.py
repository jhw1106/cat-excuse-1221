#!/usr/bin/env python3
"""Promoted to Floor.

Writes one line: the excuse a cat gave for knocking it over
(at most 280 characters) to /output/entry.txt.
"""

import os

LINE = (
    "I didn't knock it over; I promoted it to floor, where it can "
    "finally be honest about how fragile it always was."
)


def main():
    # A promotion, not a crime — the cat insists on the distinction.
    assert 1 <= len(LINE) <= 280, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
