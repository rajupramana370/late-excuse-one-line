#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late.

Writes exactly one line (1-200 characters, UTF-8, single line) to
/output/entry.txt, as required by the make.fun bounty gate.
"""

import os
import sys

# The excuse. Deadpan, specific, and entirely the GPS's fault — emotionally.
LINE = (
    "My GPS kept whispering 'recalculating,' so I pulled over for ten "
    "minutes to comfort it and tell it none of this was its fault."
)


def write_entry() -> str:
    """Write the one-line excuse and return the path that was written."""
    line = LINE.strip()
    assert 1 <= len(line) <= 200, f"line must be 1-200 chars, got {len(line)}"
    assert "\n" not in line, "line must be a single line"

    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(line + "\n")
        return path
    except OSError:
        # Local run fallback: /output may not exist or be writable.
        path = os.path.join(os.getcwd(), "entry.txt")
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(line + "\n")
        return path


def main() -> int:
    path = write_entry()
    print(f"Wrote one line ({len(LINE)} chars) to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
