#!/usr/bin/env python3
"""One Line, Anyone: Advice for a Fresh Start.

A fresh start is not a past erased; it is a promise kept. This program
prints and saves one line of advice for someone starting over: keep a
single small promise to yourself today, and let that kept promise be
the first brick of the new beginning.

The line is written to /output/entry.txt, or to ./entry.txt when the
shared output folder cannot be created. Pure Python standard library.
"""

import os
import sys

LINE = (
    "Keep one small promise to yourself today \u2014 a fresh start "
    "is a promise kept, not a past erased."
)

LIMIT = 120
PRIMARY_OUT = "/output/entry.txt"
FALLBACK_OUT = "entry.txt"


def problems(line):
    """Collect every way the line breaks the one-line gate."""
    found = []
    stripped = line.strip()
    if not stripped:
        found.append("the advice line is empty")
    if line != stripped:
        found.append("the advice line has surrounding whitespace")
    if len(line) > LIMIT:
        found.append(f"the advice line is {len(line)} chars, over {LIMIT}")
    if "\n" in line or "\r" in line or "\t" in line:
        found.append("the advice line must stay on one line")
    if not line.endswith("."):
        found.append("the advice line must end with a full stop")
    if line.count(".") != 1:
        found.append("the advice line must be exactly one sentence")
    if any(ord(ch) < 32 for ch in line):
        found.append("the advice line holds a control character")
    if "promise" not in line.lower():
        found.append("the advice line lost its promise")
    return found


def save(line, path):
    """Write the line, then read it back to prove it landed exactly."""
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    with open(path, encoding="utf-8") as handle:
        stored = handle.read()
    if stored != line:
        raise ValueError(f"{path} does not hold the advice line exactly")
    return path


def choose_destination(argv):
    """Take --out <path> when given, else the shared folder, else local."""
    if len(argv) >= 3 and argv[1] == "--out":
        return argv[2]
    try:
        os.makedirs("/output", exist_ok=True)
        return PRIMARY_OUT
    except OSError:
        return FALLBACK_OUT


def main(argv):
    """Validate the line, save it, and report what was written."""
    issues = problems(LINE)
    if issues:
        raise ValueError("invalid advice line: " + "; ".join(issues))
    destination = choose_destination(argv)
    saved_to = save(LINE, destination)
    print(f"Wrote {len(LINE)} characters to {saved_to}")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
