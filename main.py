#!/usr/bin/env python3
"""Your Job in 2027: The Sharpest Line.

Writes one sharp line about what AI does to my job by 2027 to
/output/entry.txt (the kit's output file) and prints it.
"""

import os

LINE = "By 2027 my job is supervising the AI that replaced my job — I just sign off on its work and take the blame when it hallucinates."

OUTPUT = "/output/entry.txt"


def main():
    # One line, one file: the sharpest take is the whole entry.
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
