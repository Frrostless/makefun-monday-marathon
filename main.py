#!/usr/bin/env python3
"""Monday Morning Excuses Marathon: the entry program.

The brief asks for one elaborate, funny, convincing excuse for
being late on a Monday morning, up to 280 characters, that could
really be said to a manager. Challenger prepared 2026-12-11 after
round 1 (the mechanic line scored 54.63%, 3rd of 3): the politeness
trap with a quoted promise. The landlord says "two minutes", the
sofa has to go up 4 floors, and the arithmetic closes the joke —
the sofa is still on floor 3, and so was the speaker. The numbers
argue with each other; the promise was the delay.
"""

EXCUSE = (
    "I helped my landlord carry a sofa up 4 floors because he "
    "said \"two minutes\"; the sofa is still on floor 3, and "
    "so was I."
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
