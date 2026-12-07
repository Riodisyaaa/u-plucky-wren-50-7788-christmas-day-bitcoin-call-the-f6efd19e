#!/usr/bin/env python3
"""Christmas Day Bitcoin Call entry.

Writes a short, deterministic Bitcoin outlook ending with one
Christmas Day 2026 price call to /output/entry.txt.
"""

import os

ENTRY = (
    "Bitcoin trades near $47,000 after a violent round trip: it closed 4 "
    "Dec at $45,500, fell to a $40,833 low on 5 Dec - the cheapest since "
    "January 2024 - then rebounded to $47,201 on 6 Dec, up 6-8% in a day, "
    "still down ~21% weekly and 38% monthly. The trigger: fear AI "
    "advances could break current encryption, pushing capital to safer "
    "assets. The bounce looks like forced sellers exhausting, not a new "
    "bull leg: the fear is still live and Christmas week is thin. But "
    "halving issuance is only 450 BTC/day since April 2024, and ~20.12M "
    "of 21M max is mined, so supply cannot flood the market. Call: "
    "$44,000 on Christmas Day 2026, range $38,000-$50,000, confidence "
    "55%. Wrong if BTC closes below $40,000 before 20 December, or a "
    "fresh encryption scare breaks the $40,953 low."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 800:
        raise ValueError(f"entry length {len(ENTRY)} outside 1-800 chars")
    if not ENTRY.strip():
        raise ValueError("entry is only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
