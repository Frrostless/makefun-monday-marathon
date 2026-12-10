#!/usr/bin/env python3
"""Monday Morning Excuses Marathon: the entry program.

The brief asks for one elaborate, funny, convincing excuse for
being late on a Monday morning, up to 280 characters, that could
really be said to a manager. Version 3, the wrong-time rescue:
the narrator was ready at 7:40, then his dad called to learn how
to unmute himself on a call starting at 9. The two clock times
do the arguing — tech support for a meeting that had not happened
yet is what made him late to his own.
"""

EXCUSE = (
    "I was ready at 7:40, then my dad called to ask how to "
    "unmute himself on a call that starts at 9 — I became tech "
    "support for a meeting that hadn't happened."
)


def main() -> None:
    assert 1 <= len(EXCUSE) <= 280, len(EXCUSE)
    try:
        import os

        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
