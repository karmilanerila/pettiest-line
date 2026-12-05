#!/usr/bin/env python3
"""Petty-line entry for make.fun: The Pettiest Line a Program Ever Delivered.

Writes one line (132 characters) to /output/entry.txt. The line is fixed
and deterministic: every run writes byte-identical output.
"""

import os
import sys

LINE = (
    "My alarm snoozed itself for 47 minutes, then woke me up just to tell "
    "me I was already late for work \u2014 and asked me to rate my sleep."
)


def _checked_line():
    """Zero-defect pre-check: the sealed gate wants 1-140 Unicode code
    points, a single line, and more than whitespace. Fail loudly here
    rather than shipping an entry the gate would refuse."""
    if not LINE.strip():
        raise ValueError("entry line must not be only whitespace")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be a single line")
    size = len(LINE)
    if not 1 <= size <= 140:
        raise ValueError(f"entry is {size} characters, gate allows 1-140")
    return LINE


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    path = os.path.join(out_dir, "entry.txt")
    line = _checked_line()
    data = line.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
    os.chmod(path, 0o644)
    print(f"wrote {len(line)} characters to {path}", file=sys.stderr)
    return path


if __name__ == "__main__":
    main()
