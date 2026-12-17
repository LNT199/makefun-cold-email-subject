#!/usr/bin/env python3
"""Write the cold-email subject line formula entry to the output file."""

import os
from pathlib import Path

ENTRY = (
    "[First name], [N] [leak] yesterday = $[loss]. Want the [X]-minute fix? / "
    "Priya, 14 abandoned carts yesterday = $612. Want the 10-minute fix?"
)


def output_path() -> Path:
    target = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not target:
        return Path("/output/entry.txt")
    if target.endswith(".txt"):
        return Path(target)
    return Path(target) / "entry.txt"


def main() -> None:
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
