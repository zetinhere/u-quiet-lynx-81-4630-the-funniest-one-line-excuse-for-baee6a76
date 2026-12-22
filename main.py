"""Entry for make.fun: The Funniest One-Line Excuse for Wearing Pajamas All Day.

Writes exactly one line (1-200 characters) to /output/entry.txt.
Pure standard library, no network, no input.
"""

import os

LINE = (
    "I did put jeans on at 8 this morning and took them off at 8:04, and me, "
    "the jeans and these pajamas have all agreed to pretend it never happened."
)


def main() -> None:
    # Gate: exactly one line of 1-200 characters, not only white space.
    assert "\n" not in LINE and 1 <= len(LINE) <= 200 and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
