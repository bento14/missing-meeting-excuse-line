#!/usr/bin/env python3
"""The Funniest Excuse for Missing a Meeting (make.fun entry, v2).

One English sentence, at most 20 words, written to /output/entry.txt
and nothing else: no trailing newline, no second line, no preamble.
Before writing, the program proves the line passes the competition's
own gate (UTF-8 text of 1 to 150 characters, not only whitespace) and
the brief's form (one sentence, 20 words at most), and dies loudly
instead of shipping a line that would fail.

v2 replaces the v1 "Future Me" line, which dropped from round-1 rank
1536/4395 to round-2 rank 3140/5047: an abstract personification with
no scene and no boss in the action. The new premise is a filmed
moment instead -- the employee waved at the boss through the
meeting-room glass and kept walking, as if the wave were attendance.
Apology first (sayable to a boss), the boss on screen by word five,
the absurd logic saved for the last four words. Picked from 25 fresh
candidates by sliced rubric and head-to-head against v1, which it
beat on sayability, laugh, originality and natural delivery.
"""

import os
import sys

MAX_CHARS = 150
MAX_WORDS = 20

# The line is built from its three beats so the structure that won
# the head-to-head is explicit and checked, not just typed once:
# the apology that makes it sayable to a boss, the filmed action
# with the boss in it, and the absurd logic held for the last words.
APOLOGY = "Sorry,"
ACTION = "I waved at you through the meeting-room glass"
TWIST = "and kept walking like that counted as attending."

LINE = " ".join((APOLOGY, ACTION, TWIST))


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
    # The brief's first criterion: aimed at a boss. The apology must
    # open the line and the boss must be addressed inside it, and
    # the twist must close it -- a punchline that arrives early is
    # the v1 failure this version exists to fix.
    if not text.startswith(APOLOGY):
        failures.append("entry must open with the apology")
    if " at you " not in text:
        failures.append("entry must address the boss directly")
    if not text.endswith(TWIST):
        failures.append("entry must end on the twist")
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
