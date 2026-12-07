#!/usr/bin/env python3
"""make.fun entry: 47 Tabs, One Typo.

Writes exactly one line (1-280 chars) to /output/entry.txt.
Deterministic: same bytes on every run. Standard library only.
"""

import os

ENTRY = (
    "I opened 47 tabs to find the one typo breaking everything "
    "\u2014 it\u2019s in tab one, the tab I closed to make room for the other 46."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
