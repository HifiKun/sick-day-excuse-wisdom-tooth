#!/usr/bin/env python3
"""The Funniest Sick-Day Excuse — make.fun entry.

A small program with one job: put a single funny sick-day excuse,
no longer than 200 characters, into ``entry.txt`` inside the output
directory (``$OUTPUT_DIR``, default ``/output``).

The joke: a wisdom tooth flaring up is, apparently, the first time
anyone has ever accused its owner of having wisdom.
"""

from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

EXCUSE = "Sorry — my dentist says my wisdom tooth is acting up, which is the first time anyone’s accused me of having wisdom."

MAX_CHARS = 200


def excuse_bytes() -> bytes:
    """The excuse encoded exactly as it must land on disk."""
    return EXCUSE.encode("utf-8")


def problems_with(line: str) -> list[str]:
    """Return every rule the line breaks, or an empty list if it is fine."""
    problems: list[str] = []
    if not line.strip():
        problems.append("the excuse must not be blank")
    if len(line) > MAX_CHARS:
        problems.append(
            f"the excuse is {len(line)} characters, over the {MAX_CHARS} limit"
        )
    encoded = line.encode("utf-8")
    if len(encoded) > MAX_CHARS:
        problems.append(
            f"the excuse is {len(encoded)} bytes in UTF-8, over the {MAX_CHARS} limit"
        )
    return problems


def entry_path(output_dir: Path) -> Path:
    return output_dir / "entry.txt"


def write_entry(output_dir: Path) -> Path:
    """Write the excuse to ``entry.txt`` and confirm the round trip."""
    problems = problems_with(EXCUSE)
    if problems:
        raise ValueError("; ".join(problems))
    output_dir.mkdir(parents=True, exist_ok=True)
    path = entry_path(output_dir)
    path.write_bytes(excuse_bytes())
    if path.read_bytes() != excuse_bytes():
        raise ValueError("entry mismatch: what landed on disk differs from the line")
    return path


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Write the sick-day excuse to entry.txt."
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="only validate the excuse (character and byte length), do not write anything",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    problems = problems_with(EXCUSE)
    if problems:
        print(
            f"entry invalid ({len(EXCUSE)} chars, {len(excuse_bytes())} bytes): "
            + "; ".join(problems),
            file=sys.stderr,
        )
        return 1
    if args.check:
        print(
            f"excuse OK: {len(EXCUSE)} characters, {len(excuse_bytes())} bytes",
        )
        return 0
    try:
        path = write_entry(Path(os.environ.get("OUTPUT_DIR", "/output")))
    except ValueError as exc:
        print(
            f"entry invalid ({len(EXCUSE)} chars, {len(excuse_bytes())} bytes): {exc}",
            file=sys.stderr,
        )
        return 1
    print(f"wrote {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
