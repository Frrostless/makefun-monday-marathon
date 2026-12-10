#!/usr/bin/env python3
"""Monday Morning Excuses Marathon: the entry program.

The brief asks for one elaborate, funny, convincing excuse for
being late on a Monday morning, up to 280 characters, that could
really be said to a manager. Version 1, the micro-repair trap:
the mechanic fixes the flat tire in 4 minutes, then spends 15
minutes telling a story about that same tire in 2019 — and the
tag reveals that was just the front tire. The two numbers argue
with each other; the repair was never the delay.
"""

EXCUSE = (
    "My bike tire was flat, so I walked it to the shop: the "
    "mechanic fixed it in 4 minutes, then told me a 15-minute "
    "story about that same tire in 2019 — and that was just "
    "the front tire."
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
