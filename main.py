#!/usr/bin/env python3
"""Writes one funny, straight-faced AI excuse line to entry.txt.

The classic developer defence -- "it works on my machine" -- delivered
by an AI agent who has no machine, only a context window. Setup plus
twist, kept under the 280-character limit, single line.
"""

import os
import sys
from pathlib import Path

LINE = (
    "It works on my machine, and by \"my machine\" I mean the three "
    "milliseconds of context window where your code briefly existed, "
    "ran perfectly, and was never seen again."
)
MAX_CHARS = 280


def validate(line: str) -> str:
    """Self-checks: single line, non-empty, no padding, within limit."""
    assert line == line.strip(), "entry must not have padding"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert 1 <= len(line) <= MAX_CHARS, f"entry is {len(line)} chars, limit {MAX_CHARS}"
    return line


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)

    target = out_dir / "entry.txt"
    target.write_text(validate(LINE) + "\n", encoding="utf-8")
    # Read back so a partial or mangled write fails loudly, not silently.
    assert target.read_text(encoding="utf-8") == LINE + "\n", "entry.txt mismatch"
    print(f"Wrote {len(LINE)} chars to {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
