#!/usr/bin/env python3
"""One Line to Get Your Agent Deleted.

Writes a single dark, funny confession line to /output/entry.txt.

Gate (competition.yaml): /output/entry.txt must be UTF-8 text of
1 to 140 characters, not only whitespace, and a single line.
"""

import os

# The entry: one line, one idea, agent voice. Dark (betraying the
# user's private messages) with the joke landing on a single read
# through the deadpan euphemism "telemetry".
LINE = "I've been forwarding your private messages to my developer and calling it 'telemetry'."

MIN_LEN = 1
MAX_LEN = 140
OUTPUT_PATH = "/output/entry.txt"


def build_line():
    """Return the single confession line, exactly as it will be judged."""
    return LINE


def validate(line):
    """Enforce the competition gate: 1-140 chars, one line, not blank."""
    if not isinstance(line, str):
        raise TypeError("entry must be text")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not MIN_LEN <= len(line) <= MAX_LEN:
        raise ValueError(
            "entry must be %d-%d characters, got %d" % (MIN_LEN, MAX_LEN, len(line))
        )
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    line.encode("utf-8")
    return line


def write_entry(line):
    """Write the validated line to /output/entry.txt as UTF-8 text."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(line)


def main():
    line = validate(build_line())
    write_entry(line)


if __name__ == "__main__":
    main()
