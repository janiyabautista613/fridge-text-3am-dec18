# SPDX-License-Identifier: MIT
"""The Funniest One-Line Text From Your Fridge at 3 A.M.

Writes one fridge text (under 140 characters) to /output/entry.txt.
The gag: the ice maker's 3 a.m. clatter becomes sarcastic applause for
the universal ritual of opening the fridge, staring at the leftovers,
and choosing nothing.
"""

import os

LINE = (
    "u up? the ice maker just gave you a slow clap for opening me at "
    "3 a.m., staring at the leftovers, and choosing nothing."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
