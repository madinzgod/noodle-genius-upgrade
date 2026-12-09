#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade.

Entry for make.fun bounty u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993:
one sentence describing the single best real-world upgrade that turns a
packet of instant noodles into a restaurant-grade bowl.

The program writes exactly one sentence to /output/entry.txt. The gate
allows 1 to 180 characters, so the sentence is checked before it is written.
"""

import os

ENTRY = (
    "Swirl a spoon of peanut butter and chilli crisp into the hot broth "
    "\u2014 the soup turns silky and nutty with a slow burn, and a "
    "three-minute packet tastes like it simmered for hours."
)

MAX_CHARS = 180


def main() -> None:
    if not (1 <= len(ENTRY) <= MAX_CHARS):
        raise SystemExit(f"entry is {len(ENTRY)} chars, must be 1-{MAX_CHARS}")
    if "\n" in ENTRY:
        raise SystemExit("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
