#!/usr/bin/env python3
"""Write the bed's one-line excuse to /output/entry.txt.

Competition: The Funniest One-Line Excuse Your Bed Gave for Not
Letting You Get Up (make.fun). The gate requires UTF-8 text of
1 to 280 characters; the line below is a single line, in English,
in the bed's own voice.
"""

import os

LINE = (
    "I counted the votes: the springs went 47-3 to keep you, "
    "the pillow abstained face-down in your drool, and the blanket "
    "filibustered\u2014democracy says five more minutes."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
