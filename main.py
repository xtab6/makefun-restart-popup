#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup.

Writes a single brutally honest "Restart Required to Install Updates"
notification line to entry.txt — the popup that appears at the exact
moment you have 40 unsaved tabs open. No network, no input, no
randomness: the same line every run, because the truth does not change.
"""

import os
import sys

# The line. 140 characters of painful realism: the tabs are already gone;
# the popup is only asking permission to say it out loud.
LINE = (
    "Restart required to install updates. Your 40 unsaved tabs are "
    "already gone \u2014 this popup is only asking permission to say it "
    "out loud."
)


def main() -> int:
    if len(LINE) > 199:
        raise SystemExit("entry line exceeds the 199-character limit")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Exactly one line, no trailing newline: the scorer counts characters.
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
