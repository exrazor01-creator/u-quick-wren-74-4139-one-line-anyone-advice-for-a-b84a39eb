#!/usr/bin/env python3
"""Advice for a fresh start, as one line.

Starting over rarely needs a grand gesture. It needs one small promise
kept today, and then another one tomorrow. This program carries that
advice: a single sentence for someone beginning again, checked against
the competition's gate and saved to /output/entry.txt (or ./entry.txt
when the shared folder cannot be created).

Run it with `python3 main.py`, or `python3 main.py --out <path>` to
choose where the line lands. Pure Python standard library only.
"""

import os
import sys

LINE = (
    "Keep one small promise to yourself today \u2014 a fresh start "
    "is a promise kept, not a past erased."
)

LIMIT = 120
SHARED_OUT = "/output/entry.txt"
LOCAL_OUT = "entry.txt"


class GateError(ValueError):
    """The advice line breaks the competition's one-line gate."""


def validate(line):
    """Return a list of gate violations, empty when the line is fine."""
    violations = []
    if not line.strip():
        violations.append("empty line")
    if line.strip() != line:
        violations.append("surrounding whitespace")
    if len(line) > LIMIT:
        violations.append(f"{len(line)} chars exceeds {LIMIT}")
    for bad in ("\n", "\r", "\t"):
        if bad in line:
            violations.append("must stay on one line")
            break
    if not line.endswith("."):
        violations.append("must end with a full stop")
    sentences = sum(
        1 for i, ch in enumerate(line)
        if ch == "." and (i + 1 == len(line) or not line[i + 1].isdigit())
    )
    if sentences != 1:
        violations.append("must be exactly one sentence")
    if any(ord(ch) < 32 for ch in line):
        violations.append("control character found")
    if "promise" not in line.lower():
        violations.append("the promise went missing")
    return violations


def describe(line):
    """One short summary of the line: characters and words."""
    words = len(line.split())
    return f"{len(line)} characters, {words} words"


def store(line, path):
    """Save the line and read it back to prove it landed exactly."""
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    with open(path, encoding="utf-8") as handle:
        back = handle.read()
    if back != line:
        raise GateError(f"{path} does not hold the advice line exactly")
    return path


def target(argv):
    """Resolve where the line goes: --out, the shared folder, or local."""
    if len(argv) >= 3 and argv[1] == "--out":
        return argv[2]
    try:
        os.makedirs(os.path.dirname(SHARED_OUT), exist_ok=True)
        return SHARED_OUT
    except OSError:
        return LOCAL_OUT


def run(argv):
    """Check the line, store it, and print the line with its summary."""
    bad = validate(LINE)
    if bad:
        raise GateError("advice line rejected: " + "; ".join(bad))
    where = store(LINE, target(argv))
    print(f"Saved to {where} ({describe(LINE)})")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(run(sys.argv))
