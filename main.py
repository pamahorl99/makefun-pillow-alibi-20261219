#!/usr/bin/env python3
"""The Pillow's Alibi: one funny line, spoken by the pillow itself."""

import os
from pathlib import Path

# The pillow's grievances (all-night flipping for a cold side, drool on
# the winning side) set up its defence; ending on "warm" lands the twist
# last, turning pillow warmth into the motive for keeping its owner late.
LINE = (
    "You flipped me all night for a cold side, drooled on the winner, "
    "then expected me to wake you, so I kept you late — revenge is best served warm."
)


def output_path() -> Path:
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir) / "entry.txt"
    if Path("/output").is_dir():
        return Path("/output/entry.txt")
    return Path("./entry.txt")


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line must be 1-160 chars, got {len(LINE)}"
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
