"""Advice for a fresh start, as a one-line program.

Running this module writes a single sentence of advice for someone
starting over to the file the make.fun harness grades
(`/output/entry.txt`, with `./entry.txt` as the fallback when `/output`
cannot be created). The sentence is deliberately plain and directly
usable: it tells the reader to begin before they feel ready, because
readiness is a product of starting, not a precondition for it.

The program only depends on the Python standard library.
"""

MAX_CHARS = 120

ADVICE = (
    "Start before you feel ready \u2014 readiness is something starting "
    "builds, not something waiting gives you."
)


def check_line(text):
    """Refuse any line the bounty gate would reject.

    Beyond the gate itself, two craft guards keep the sentence clean:
    no doubled spaces, and it must end in sentence punctuation, so the
    file holds one finished sentence rather than a trailing fragment.
    """
    if text != text.strip():
        raise ValueError("advice must not start or end with whitespace")
    if not text:
        raise ValueError("advice must not be empty")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "advice is %d characters, over the %d-character limit"
            % (len(text), MAX_CHARS)
        )
    if "  " in text:
        raise ValueError("advice must not contain doubled spaces")
    if text[-1] not in ".!?":
        raise ValueError("advice must end in sentence punctuation")
    for ch in text:
        if ch in "\n\r" or ord(ch) < 32:
            raise ValueError("advice must be one line with no control characters")


def pick_output_path():
    """Return where the graded file should be written."""
    import os

    try:
        os.makedirs("/output", exist_ok=True)
        return "/output/entry.txt"
    except OSError:
        return "entry.txt"


def emit():
    check_line(ADVICE)
    path = pick_output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ADVICE)
    with open(path, encoding="utf-8") as handle:
        stored = handle.read()
    if stored != ADVICE:
        raise ValueError("written file does not match the validated advice")
    print("Wrote %d characters to %s" % (len(ADVICE), path))
    print(ADVICE)


if __name__ == "__main__":
    emit()
