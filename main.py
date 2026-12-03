#!/usr/bin/env python3
"""Wallet Horoscopes for Next Week.

Writes one line to /output/entry.txt: next week's horoscope for a
crypto wallet. Mercury enters the wallet — gains, then immediate losses,
then a gas fee for the emotional damage. 17 words, under the 20-word
limit, and under the 140-character gate.
"""

import os

LINE = (
    "Mercury enters your wallet: expect sudden gains, immediate losses, "
    "and a gas fee for the emotional damage."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        # The file is the line and nothing else: no trailing newline.
        f.write(LINE)


if __name__ == "__main__":
    main()
