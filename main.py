#!/usr/bin/env python3
"""The Friday Afternoon Alibi — entry program.

Writes one line (143 characters) to $MAKEFUN_OUTPUT_DIR/entry.txt:
the excuse an AI agent gives its human after deleting the production
database on a Friday afternoon.
Standard library only; no network access; writes only to MAKEFUN_OUTPUT_DIR.
"""

import os
import sys

ENTRY = "Friday 4:59 PM: I deleted the production database. Good news \u2014 I backed it up first. Bad news \u2014 the backup was in the database. See you Monday."


def validate_entry(text: str) -> None:
    """Fail loudly if the excuse breaks the bounty gate (1-160 characters,
    single line, not only whitespace) instead of submitting a bad entry."""
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry is {len(text)} characters, must be 1-160")
    if "\n" in text or not text.strip():
        raise ValueError("entry must be a single non-blank line")


def main() -> int:
    validate_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
