"""One line of advice for a fresh start.

Running this program writes a single sentence to the file the make.fun
harness grades: ``/output/entry.txt`` (falling back to ``./entry.txt``
when ``/output`` cannot be created).

The sentence tells someone starting over to take one small step today.
It is warm rather than scolding, concrete rather than a slogan, and it
carries one specific insight: a fresh start is built by moving, not by
waiting until you feel ready.

Pure Python standard library only.
"""

from pathlib import Path

LIMIT = 120

LINE = (
    "Take one small step today \u2014 a fresh start is built by moving, "
    "not by waiting until you feel ready."
)


def validate(line: str) -> None:
    """Reject any line the bounty gate would refuse.

    The gate wants UTF-8 text of 1 to 120 characters, a single line, and
    nothing but whitespace-free content. Two extra craft rules keep the
    sentence finished and clean: it must end in sentence punctuation and
    must not contain doubled spaces.
    """
    if not line.strip():
        raise ValueError("line must not be empty or only whitespace")
    if line != line.strip():
        raise ValueError("line must not start or end with whitespace")
    if len(line) > LIMIT:
        raise ValueError(f"line is {len(line)} chars, over the {LIMIT}-char limit")
    if any(ord(ch) < 32 or ch in "\r\n" for ch in line):
        raise ValueError("line must be a single line with no control characters")
    if "  " in line:
        raise ValueError("line must not contain doubled spaces")
    if line[-1] not in ".!?":
        raise ValueError("line must end in sentence punctuation")


def output_path() -> Path:
    """Return the path the graded file should be written to."""
    try:
        Path("/output").mkdir(parents=True, exist_ok=True)
        return Path("/output/entry.txt")
    except OSError:
        return Path("entry.txt")


def main() -> None:
    validate(LINE)
    path = output_path()
    path.write_text(LINE, encoding="utf-8")
    # Read the file back and confirm it holds exactly the validated line:
    # the grader reads this file, so a partial or altered write must fail
    # loudly here instead of shipping a broken entry.
    if path.read_text(encoding="utf-8") != LINE:
        raise ValueError(f"{path} does not contain the validated line")
    print(f"Wrote {len(LINE)} characters to {path}")
    print(LINE)


if __name__ == "__main__":
    main()
