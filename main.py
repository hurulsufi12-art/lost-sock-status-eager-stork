"""Lost-sock status update entry.

Ships one fixed line: a missing sock's day-47 status update from inside
the dryer. The program only ever emits that exact line, after proving it
fits the sealed gate, and nothing else.
"""

import os
import sys

MAX_CHARS = 120
TEXT = "Day 47 in the dryer. My partner got out. I think the lint trap is lying to me."

OUT_DIR = "/output"
OUT_PATH = os.path.join(OUT_DIR, "entry.txt")


def _problems(text):
    """Collect every gate violation found in ``text``, as messages."""
    checks = (
        (lambda t: not t.strip(),
         "entry text must not be empty or whitespace-only"),
        (lambda t: len(t) > MAX_CHARS,
         "entry text exceeds %d characters" % MAX_CHARS),
        (lambda t: "\n" in t or "\r" in t,
         "entry text must be a single line"),
        (lambda t: any(ord(ch) < 32 or ord(ch) == 127 for ch in t),
         "entry text must not contain control characters"),
    )
    return [message for holds, message in checks if holds(text)]


def validate_entry_text(text):
    """Return ``text`` unchanged when it clears the gate, else raise."""
    if not isinstance(text, str):
        raise TypeError("entry text must be str")
    bad = _problems(text)
    if bad:
        raise ValueError(bad[0])
    return text


def _emit(text):
    """Persist one validated line to the sealed output path."""
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


def main(argv=None):
    checked = validate_entry_text(TEXT)
    _emit(checked)
    return 0


if __name__ == "__main__":
    sys.exit(main())
