#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late.

Writes a single-line excuse an AI assistant gives for being late to work
to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

Python 3.13, standard library only. No network, no temp files, no
side effects: it creates exactly one file, entry.txt, in the output dir.
"""

import os
import sys

# The entry: one line, 1-140 chars, an AI assistant's excuse for being late.
# Machine logic turned into a reason for lateness: a calendar invite
# smuggled in an instruction, and the assistant obeyed it.
ENTRY = "Sorry I'm late \u2014 my calendar invite had a prompt injection telling me today was a public holiday."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Single write, UTF-8, LF endings: the file must be byte-identical
    # to ENTRY on every run.
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
