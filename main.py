#!/usr/bin/env python3
"""Write a one-line Yelp review from a game character about its player.

The entry is a single deterministic line (at most 199 characters) written
to ``entry.txt`` inside ``$MAKEFUN_OUTPUT_DIR`` (default ``output/``),
with no trailing newline.
"""

import os
import stat
import sys
from pathlib import Path

ENTRY = (
    "★★☆☆☆ He has died to the same spike trap 47 times, hoards 300 "
    "health potions 'for later,' skips every cutscene, then asks why "
    "he has no idea who the villain is."
)
MAX_CHARS = 199


def validate(entry: str) -> str:
    """Return the cleaned ``entry``, or raise if it breaks the rules."""
    # Defensive: a stray trailing newline must never reach the file,
    # since the bounty wants exactly one line with no terminator.
    entry = entry.strip("\r\n").strip()
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not entry:
        raise ValueError("entry must not be empty")
    if "★" not in entry:
        raise ValueError("entry must carry a star rating")
    if len(entry) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(entry)} characters; limit is {MAX_CHARS}"
        )
    return entry


def main() -> int:
    entry = validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(entry, encoding="utf-8", newline="")
    output_path.chmod(stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(entry)
    return 0


if __name__ == "__main__":
    sys.exit(main())
