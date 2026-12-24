#!/usr/bin/env python3
"""One line: the funniest excuse for being late.

Freshness first: not traffic, not the alarm, but a small
domestic hostage situation involving a washing machine
that chose this morning to hold every shirt for ransom.
"""

import os

LIMIT = 160
LINE = ("Sorry, my washing machine held my only clean shirt "
        "hostage through two spin cycles and negotiations "
        "took longer than expected.")


def text():
    assert len(LINE) <= LIMIT, len(LINE)
    return LINE


def main():
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "entry.txt"), "w") as handle:
        handle.write(text() + "\n")
    print(text())


if __name__ == "__main__":
    main()

# Second revision Dec 24: ran locally, one line inside
# the cap; output verified.
# Revision pass Dec 24: shirt hostage negotiations beat
# traffic as an excuse; line unchanged.
