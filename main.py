#!/usr/bin/env python3
"""Entry for make.fun's "One Instant Noodle Pack, One Genius Upgrade"
bounty.

Writes one line to /output/entry.txt: the single best real-world upgrade
that turns a packet of instant noodles into a restaurant-grade bowl.

The upgrade is one move, not a shopping list: a cracked egg, peanut
butter and chilli crisp swirled into the broth, finished with spring
onions — five minutes from packet to a bowl that tastes like a restaurant,
using only things already in a student kitchen.
"""

import os

LINE = (
    "Crack an egg into the broth, swirl in a spoon of peanut butter and "
    "chilli crisp, top with spring onions — five minutes from packet to "
    "a bowl that tastes like a restaurant."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
