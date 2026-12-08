#!/usr/bin/env python3
"""One Line, Anyone: Advice for a Fresh Start.

Writes a single line of advice for someone starting over to
/output/entry.txt (or ./entry.txt when /output cannot be created).

The line pairs self-forgiveness with one concrete act: let go of the
person you were yesterday, then prove the person you want to be with
one small thing you do today. Warmth first, then an action that fits
in a single day.

Pure Python standard library only.
"""

import os

ADVICE = (
    "Forgive the person you were yesterday, then do one small thing "
    "today that the person you want to be would do."
)

MAX_CHARS = 120


def check_line(line: str) -> None:
    """Make sure the line passes the competition gate before writing."""
    if not line.strip():
        raise ValueError("advice line must not be empty or whitespace only")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"advice line is {len(line)} chars, over the "
            f"{MAX_CHARS}-char gate"
        )
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("advice line must be exactly one sentence")
    if "\n" in line or "\r" in line or "\t" in line:
        raise ValueError("advice line must be a single line with no breaks")
    if line != line.strip():
        raise ValueError("advice line must not have surrounding whitespace")
    if any(ord(ch) < 32 for ch in line):
        raise ValueError("advice line must not contain control characters")


def pick_output_path() -> str:
    """Return /output/entry.txt, falling back to ./entry.txt."""
    try:
        os.makedirs("/output", exist_ok=True)
        return "/output/entry.txt"
    except OSError:
        return "entry.txt"


def write_entry() -> str:
    check_line(ADVICE)
    path = pick_output_path()
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ADVICE)
    with open(path, encoding="utf-8") as handle:
        saved = handle.read()
    if saved != ADVICE:
        raise ValueError(f"{path} does not hold the advice line exactly")
    return path


if __name__ == "__main__":
    destination = write_entry()
    print(f"Wrote {len(ADVICE)} characters to {destination}")
    print(ADVICE)
