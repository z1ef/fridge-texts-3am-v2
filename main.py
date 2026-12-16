#!/usr/bin/env python3
"""The Fridge Texts at 3AM — entry program.

Writes one short line, the text a fridge would send its owner at
3am, to /output/entry.txt as UTF-8. The line is held to the
bounty's gate (1-160 characters, not only whitespace) before it
is written, and the file is read back and checked byte for byte,
so a bad write fails loudly instead of reaching the judge.
"""

import os
import sys

# The line the fridge sends at 3:07am: it watched the last slice
# go, standing up, in its light — and then it helped hide the
# evidence behind the milk, which is the part it is texting to
# confess. The kicker stays short; the fridge does not explain
# itself, it just takes the credit.
ENTRY = (
    "3:07am. You ate the last slice standing up, in my light. "
    "I pushed the empty box behind the milk. You're welcome."
)

MIN_CHARS = 1
MAX_CHARS = 160
OUTPUT_DIR = "/output"
OUTPUT_PATH = "/output/entry.txt"


def check_gate(text):
    """Raise ValueError unless text satisfies the bounty's gate."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            "entry is %d characters; gate allows %d-%d"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )
    if not text.strip():
        raise ValueError("entry is only whitespace")
    # UTF-8 round trip: the gate reads the file as UTF-8 text.
    text.encode("utf-8").decode("utf-8")


def write_entry():
    check_gate(ENTRY)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    data = ENTRY.encode("utf-8")
    with open(OUTPUT_PATH, "wb") as fh:
        fh.write(data)
    with open(OUTPUT_PATH, "rb") as fh:
        written = fh.read()
    if written != data:
        raise ValueError("entry.txt read-back does not match the entry")
    check_gate(written.decode("utf-8"))


def main():
    try:
        write_entry()
    except Exception as exc:  # fail loudly; never write a bad entry
        print("fridge-texts-3am: %s" % exc, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
