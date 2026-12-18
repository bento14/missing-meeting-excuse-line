#!/usr/bin/env python3
"""The Funniest Excuse for Missing a Meeting (make.fun entry).

One English sentence, at most 20 words, written to /output/entry.txt
and nothing else: no trailing newline, no second line, no preamble.
Before writing, the program proves the line passes the competition's
own gate (UTF-8 text of 1 to 150 characters, not only whitespace) and
the brief's form (one sentence, 20 words at most), and dies loudly
instead of shipping a line that would fail.

The excuse outsources the blame to Future Me, the one coworker who
has never once shown up — for the speaker or, pointedly, for the boss
hearing the excuse. Revised from a calendar-first draft: the apology
now opens the line (it has to be sayable to a boss), the calendar
detail was throat-clearing and got cut, and "he" personifies Future
Me so the last three words, "either of us", land as the punchline.
"""

import os
import sys

MAX_CHARS = 150
MAX_WORDS = 20

LINE = (
    "Sorry, I trusted Future Me to remember it, "
    "and he has never once shown up for either of us."
)


def resolve_output_path():
    """The grader's /output, or MAKEFUN_OUTPUT_DIR when running locally."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def gate_failures(text):
    """Every way the line could fail the gate or the brief, as messages."""
    failures = []
    if not text or not text.strip():
        failures.append("entry must not be empty or only whitespace")
    if text != text.strip():
        failures.append("entry must have no surrounding whitespace")
    if len(text) > MAX_CHARS:
        failures.append(
            "entry is %d chars, over the %d-char gate" % (len(text), MAX_CHARS)
        )
    if len(text.split()) > MAX_WORDS:
        failures.append(
            "entry is %d words, over the %d-word brief"
            % (len(text.split()), MAX_WORDS)
        )
    if "\n" in text or "\r" in text:
        failures.append("entry must be exactly one line")
    if text.count(".") != 1 or not text.endswith("."):
        failures.append("entry must be exactly one sentence")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        failures.append("entry must be valid UTF-8 text")
    return failures


def main():
    failures = gate_failures(LINE)
    if failures:
        sys.exit("; ".join(failures))
    path = resolve_output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
