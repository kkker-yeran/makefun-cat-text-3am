#!/usr/bin/env python3
"""The Funniest One-Line Text From Your Cat at 3 A.M.

Writes exactly one line (max 120 characters) to /output/entry.txt
by default, or to a path given with --output.
"""

import argparse
import os
import stat
import sys
from pathlib import Path

LINE = (
    "not an emergency. i'm just on your sternum until you "
    "address the bowl having a visible bottom."
)
MAX_CHARS = 120
DEFAULT_OUTPUT = "/output/entry.txt"


def validate(line: str) -> None:
    if not line:
        raise ValueError("entry line must not be empty")
    if "\n" in line or "\r" in line or "\t" in line:
        raise ValueError("entry must be exactly one line")
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters; maximum is {MAX_CHARS}"
        )


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        description="Write a one-line 3 A.M. cat text entry."
    )
    parser.add_argument(
        "--output",
        default=DEFAULT_OUTPUT,
        help=f"output file path (default: {DEFAULT_OUTPUT})",
    )
    args = parser.parse_args(argv)

    try:
        validate(LINE)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(output, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)  # 0644

    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
