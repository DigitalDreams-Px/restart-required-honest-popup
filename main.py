#!/usr/bin/env python3
"""Writes one brutally honest 'Restart Required to Install Updates' popup line."""

import os

# The line: the popup frames a forced restart as a polite request, while
# the user's mid-work unsaved progress is the real casualty of the patch.
# Revised punchline: 'Remind me later' has retired, so the choice is gone.
LINE = (
    "Restart required to install updates: your unsaved work will be "
    "sacrificed for a security patch you never asked for \u2014 and "
    "'Remind me later' has officially retired."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
