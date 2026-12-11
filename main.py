#!/usr/bin/env python3
"""Write one 3-ingredient recipe line to /output/entry.txt.

The line is a specific, cookable home recipe that tastes expensive:
dry-packed scallops, butter and lemon, with browned butter as the
one small trick that makes it taste like fine dining.
"""

import os

LINE = (
    "Sear dry-packed scallops in foaming browned butter, 90 seconds a side, "
    "then finish with lemon \u2014 sweet, caramelised, golden-edged, "
    "restaurant-perfect."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if len(LINE) > 160:
        raise ValueError(
            f"recipe line is {len(LINE)} characters, over the 160 limit"
        )
    if "\n" in LINE or not LINE.strip():
        raise ValueError("recipe line must be a single non-empty line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
