#!/usr/bin/env python3
"""solana-one-liner: write one original line pitching Solana to entry.txt.

The program is fully deterministic: it holds a single fixed line of copy,
validates it against the competition gate (1-200 characters, one line,
not only whitespace), writes it as UTF-8 to <output>/entry.txt, then
reads the file back and verifies the bytes match exactly what was written.

Usage:
    python3 main.py

The output directory comes from the MAKEFUN_OUTPUT_DIR environment
variable and falls back to /output when it is not set.
"""

import os
import sys

# The line: one original pitch for the Solana network. It names something
# real the network does well (sub-second settlement, ~0.4s per block) and
# frames it through an everyday moment everyone knows -- the beep of a
# card reader. No coin, no price, no promised return, no jargon.
LINE = "A payment on Solana settles in about half a second \u2014 before your card reader even beeps."

MAX_CHARS = 200


def validate(line):
    """Check the line against the gate. Raise ValueError with a reason."""
    if not line:
        raise ValueError("line is empty")
    if not line.strip():
        raise ValueError("line is only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "line is %d characters, over the %d-character cap"
            % (len(line), MAX_CHARS)
        )


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError as exc:
        raise SystemExit("cannot create output directory %r: %s" % (out_dir, exc))
    target = os.path.join(out_dir, "entry.txt")

    validate(LINE)

    payload = LINE.encode("utf-8")
    try:
        with open(target, "wb") as handle:
            handle.write(payload)
    except OSError as exc:
        raise SystemExit("cannot write %r: %s" % (target, exc))

    # Read it back and verify byte-for-byte, so a partial or mangled
    # write can never pass silently.
    with open(target, "rb") as handle:
        written = handle.read()
    if written != payload:
        raise SystemExit("verification failed: entry.txt does not match the line")

    print("wrote %s (%d characters, %d bytes)" % (target, len(LINE), len(payload)))
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
