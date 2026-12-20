#!/usr/bin/env python3
"""Write one funny excuse for forgetting a birthday.

The bounty asks for a single line, no longer than 200 characters.
This program stores that line in entry.txt inside MAKEFUN_OUTPUT_DIR
(default /output), then reads it back to prove the file is exact.
"""

import os
import sys


LINE = (
    "I didn't forget your birthday — my calendar and I are in a "
    "committed relationship, and it swore it had this one covered."
)
MAX_CHARS = 200
FILENAME = "entry.txt"


def validate(line):
    """Reject anything that is not exactly one short line."""
    if not line:
        raise ValueError("line must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, limit is {MAX_CHARS}")
    if line != line.strip():
        raise ValueError("line must not have leading/trailing whitespace")


def output_dir():
    """Return the configured output directory."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def write_entry(directory, line):
    """Create the directory and write line plus one newline."""
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, FILENAME)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    return path


def verify(path, line):
    """Read the file back and require an exact match."""
    with open(path, "r", encoding="utf-8") as handle:
        content = handle.read()
    expected = line + "\n"
    if content != expected:
        raise ValueError(f"read-back mismatch: {content!r} != {expected!r}")
    stripped = content.rstrip("\n")
    if "\n" in stripped or "\r" in content:
        raise ValueError("output contains more than one line")
    if len(stripped) > MAX_CHARS:
        raise ValueError("output exceeds character limit")
    if not content.endswith("\n") or content.endswith("\n\n"):
        raise ValueError("output must end with exactly one newline")
    return content


def main():
    validate(LINE)
    directory = output_dir()
    path = write_entry(directory, LINE)
    verify(path, LINE)
    print(LINE)
    print(f"wrote {path} ({len(LINE)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
