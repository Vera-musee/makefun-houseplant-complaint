#!/usr/bin/env python3
# One thirsty houseplant files its formal grievance.
import os
import sys
from pathlib import Path

COMPLAINT = "A week without water and I am still here, which makes me the most loyal and driest member of this household."
MAX_LEN = 160


def inspect(text):
    # The grievance must fit the form: brief, single, dotted.
    checks = [
        (bool(text.strip()), "complaint is empty"),
        (len(text) <= MAX_LEN, "complaint is over the limit"),
        ("\n" not in text, "complaint wraps onto two lines"),
        (text.endswith("."), "complaint lacks a closing period"),
    ]
    for ok, message in checks:
        if not ok:
            raise ValueError(message)


def where_to_file():
    # OUTPUT_DIR wins; MAKEFUN_OUTPUT_DIR is the understudy.
    return Path(os.getenv("OUTPUT_DIR") or os.getenv("MAKEFUN_OUTPUT_DIR") or "/output")


def main():
    inspect(COMPLAINT)
    desk = where_to_file()
    desk.mkdir(parents=True, exist_ok=True)
    desk.joinpath("entry.txt").write_text(COMPLAINT + "\n", encoding="utf-8")
    print(COMPLAINT)
    return 0


if __name__ == "__main__":
    sys.exit(main())
