#!/usr/bin/env python3
"""The Funniest One-Line Note You'd Stick on a Bathroom Mirror.

A make.fun entry: one short note a person would actually stick on a
bathroom mirror for their partner to find in the morning, written to
entry.txt and nothing else — no trailing newline, no second line, no
explainer. Before writing, the program proves the line would pass the
competition's own gate (UTF-8 text of 1 to 140 characters, not only
whitespace) and dies loudly instead of shipping a line that would fail.

The note teases first and forgives in the same breath: a snore like a
tractor, coffee made anyway, and a five-star verdict from the person
who slept through it. Warmth shown as an action, not declared.
"""

import os
import sys

MAX_CHARS = 140

# The note in its three beats: the greeting, the tease with its
# forgiveness built in, and the verdict. Kept as parts so each beat
# can be read (and judged) on its own.
GREETING = "Morning, love:"
TEASE = "you snored like a tiny tractor, but coffee's made."
VERDICT = "Five stars — would sleep beside you again."


def build_line():
    """Join the beats into the single bathroom-mirror note."""
    return "%s %s %s" % (GREETING, TEASE, VERDICT)


def resolve_output_path():
    """The grader's /output, or MAKEFUN_OUTPUT_DIR when running locally."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def gate_failures(text):
    """Every way the note could fail the competition's gate, as messages."""
    failures = []
    if not text or not text.strip():
        failures.append("entry must not be empty or only whitespace")
    if text != text.strip():
        failures.append("entry must have no surrounding whitespace")
    if len(text) > MAX_CHARS:
        failures.append(
            "entry is %d chars, over the %d-char gate"
            % (len(text), MAX_CHARS)
        )
    if "\n" in text or "\r" in text:
        failures.append("entry must be exactly one line")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        failures.append("entry must be valid UTF-8 text")
    return failures


def main():
    line = build_line()
    failures = gate_failures(line)
    if failures:
        sys.exit("; ".join(failures))
    path = resolve_output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()
