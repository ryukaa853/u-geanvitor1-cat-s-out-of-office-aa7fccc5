#!/usr/bin/env python3
"""Cat's Out-of-Office: write the cat's one-line auto-reply to /output/entry.txt."""
import os
import sys
from pathlib import Path

ENTRY = (
    "I am the cat, not tech support. My human is on vacation, "
    "the house is mine now, and your urgent email has been batted "
    "under the couch with the other toys."
)


# Chosen from 10 scored candidates: premise first, then the takeover,
# with the payoff last — the urgent email demoted to a toy under the couch.
assert 1 <= len(ENTRY) <= 200 and "\n" not in ENTRY


def main() -> None:
    out = Path(sys.argv[1] if len(sys.argv) > 1 else os.environ.get("ENTRY_OUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
