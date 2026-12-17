#!/usr/bin/env python3
"""Emit a single bug-report subject line whose reporter caused the bug.

The comedy is built in three beats, and the order matters:

- Loss first. "My 40-hour saved game vanished" sounds like a sincere
  support ticket, and the number does the heavy lifting: forty hours
  is a real chunk of someone's life, so the reader feels the sting
  before they know anything else.
- Cause second, smuggled in plain sight. The reporter pressed a
  button labelled "Erase saved game". Nothing malfunctioned; the
  software obeyed. Anyone reading already knows whose fault this is.
- Motive last, where the laugh lives. They pressed it "just to see
  if it meant it" -- not to erase, not by accident, but to call the
  button's bluff. The tiny word "just" shrinks the reason until it
  is absurd next to the forty hours it cost.

Crucially, the reporter never connects these dots. The line is
filed in complete sincerity, which is what makes it self-incriminating
rather than merely self-aware. It also needs no technical vocabulary:
saved games, buttons, and bluffing are understood by everyone.
"""

import os
import sys
from pathlib import Path

# The entry text. Kept on one logical line because the gate allows a
# single line of at most 200 characters; the split below is only
# source formatting and joins without adding spaces of its own.
LINE = (
    'My 40-hour saved game vanished after I pressed '
    '"Erase saved game" just to see if it meant it'
)

MAX_CHARS = 200
DEFAULT_OUTPUT = "/output/entry.txt"


def check_gate(line: str) -> int:
    """Validate the line against the gate and return its length.

    Rules: non-blank, exactly one line, no leading or trailing
    whitespace (so the judged text is exactly what is written),
    at most MAX_CHARS characters, and encodable as UTF-8.
    """
    if not line.strip():
        raise ValueError("entry line must not be blank")
    if line != line.strip():
        raise ValueError("entry line must not have edge whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters; limit is {MAX_CHARS}"
        )
    line.encode("utf-8")
    return len(line)


def main() -> int:
    count = check_gate(LINE)
    destination = Path(os.environ.get("ENTRY_OUTPUT", DEFAULT_OUTPUT))
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(LINE + "\n", encoding="utf-8", newline="\n")
    print(LINE)
    print(f"({count} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
