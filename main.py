#!/usr/bin/env python3
"""Entry for make.fun competition
u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966.

Writes one line -- a warning to the entrant's past self, moments before
opening a 100x leveraged long -- to /output/entry.txt. The joke is the
reframe: a 100x long is not a trade, it is a subscription, because
perpetual-futures funding bills the position every eight hours until
nothing is left. Fully deterministic: the same fixed text on every run,
no network, no randomness, no clock, no environment input.
"""

import os

LINE = (
    "Past me, that 100x long isn't a trade, it's a subscription \u2014 "
    "it bills you funding every eight hours until your balance reads $0.\n"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
