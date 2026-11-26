#!/usr/bin/env python3
"""Rename the Planet — writes the entry to entry.txt.

Give Jupiter a new name and say why, in one line. 171 characters.
"""

import os

ENTRY = (
    # 171 characters: new name + why, tied to Jupiter's Great Red Spot.
    "Rename Jupiter 'The Tantrum That's Outlasted Every Empire Since 1831' "
    "— its Great Red Spot, wider than Earth, has raged nonstop for 193 "
    "years and still hasn't calmed down."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
