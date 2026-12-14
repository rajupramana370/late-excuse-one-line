#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late.

Writes exactly one line (1-200 characters, UTF-8, single line) to
/output/entry.txt, as required by the make.fun bounty gate.
"""

import os
import sys

# The excuse. Deadpan and specific: hazard lights on, roadside therapy
# session for a navigation unit having a quiet breakdown.
LINE = (
    "My GPS kept whispering 'recalculating,' so I pulled over, put the "
    "hazards on, and spent ten minutes telling it none of this was its fault."
)


def write_entry() -> str:
    """Write the one-line excuse and return the path that was written."""
    line = LINE.strip()
    assert 1 <= len(line) <= 200, f"line must be 1-200 chars, got {len(line)}"
    assert "\n" not in line, "line must be a single line"

    candidates = ["/output/entry.txt", os.path.join(os.getcwd(), "entry.txt")]
    last_error: OSError | None = None
    for path in candidates:
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(line + "\n")
            # Verify what landed on disk: exactly one non-empty line.
            with open(path, encoding="utf-8") as fh:
                written = fh.read()
            assert written == line + "\n", "entry.txt content mismatch"
            return path
        except OSError as exc:  # /output unwritable on a local run: fall back
            last_error = exc
    raise RuntimeError(f"could not write entry.txt anywhere: {last_error}")


def main() -> int:
    path = write_entry()
    print(f"Wrote one line ({len(LINE)} chars) to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
