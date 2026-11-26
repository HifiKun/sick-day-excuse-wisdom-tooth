#!/usr/bin/env python3
"""The Funniest Sick-Day Excuse — make.fun entry.

Writes one line (under 200 characters) to /output/entry.txt: the excuse
a wisdom tooth gives for calling in sick.
"""

import os
import sys

EXCUSE = "Sorry \u2014 my dentist says my wisdom tooth is acting up, which is the first time anyone\u2019s accused me of having wisdom."


def main() -> int:
    # Gate guard: the entry must be 1-200 characters of non-blank UTF-8 text.
    if not EXCUSE.strip() or len(EXCUSE) > 200:
        print("entry invalid: must be 1-200 non-blank characters", file=sys.stderr)
        return 1
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(EXCUSE)
    # Round-trip check: what landed on disk must be exactly the line.
    with open(path, encoding="utf-8") as f:
        if f.read() != EXCUSE:
            print("entry mismatch: file does not match the line", file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
