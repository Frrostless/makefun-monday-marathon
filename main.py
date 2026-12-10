#!/usr/bin/env python3
"""Monday Morning Excuses Marathon: the entry program.

The brief asks for one elaborate, funny, convincing excuse for
being late on a Monday morning, up to 280 characters, that could
really be said to a manager. Version 2, the early-finish
self-sabotage: the slides were finished Sunday night, and Monday
morning was spent re-recording the one slide containing a single
"um". Finishing early created the delay — perfection cost 25
minutes, and the confession is the excuse.
"""

EXCUSE = (
    "I finished my slides Sunday night, then spent Monday "
    "morning re-recording the one slide where I said \"um\" — "
    "perfection cost me 25 minutes."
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
