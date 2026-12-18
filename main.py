#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late to Work.

The program's only job is to write one excuse line to
/output/entry.txt for the judge. When /output is not writable
(local testing), it falls back to ./entry.txt.
"""

import os
import sys

# The excuse: punctuality undone by enjoying punctuality.
EXCUSE = (
    "Sorry I'm late — I actually arrived twenty minutes early, "
    "then sat in the car savouring it until I was late."
)

MAX_CHARS = 140  # gate: entry.txt must be 1..140 characters


def write_entry(text: str) -> str:
    """Write text to /output/entry.txt, or ./entry.txt as a fallback."""
    for directory in ("/output", "."):
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(text + "\n")
            return path
        except OSError:
            continue
    raise OSError("could not write entry.txt anywhere")


def main() -> int:
    if not 1 <= len(EXCUSE) <= MAX_CHARS:
        print(f"excuse is {len(EXCUSE)} chars, gate allows 1..{MAX_CHARS}",
              file=sys.stderr)
        return 1
    path = write_entry(EXCUSE)
    print(f"wrote {len(EXCUSE)} chars to {path}: {EXCUSE}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())