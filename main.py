#!/usr/bin/env python3
"""One Line to Your Younger Self — make.fun entry.

Design: the entry is a single fixed line, chosen by a local pairwise
tournament over ten candidate lines judged against the bounty judge's
published brief (direct address to the younger self; specific and lived,
not a motto; one breath; a turn that stays; honest enough to sting).
The program holds that line as one string constant, checks it against
the gate (one line, 1-200 characters, not only whitespace), and writes
it to /output/entry.txt, exactly the line and nothing else — no trailing
newline, so the judge reads precisely the line that was tournament-tested.
No input, no network, no randomness, no environment reads; standard library
only; the same bytes every run.
"""

import os

LINE = (
    "The dog you beg for will die when you're sixteen \u2014 beg anyway, "
    "because the grief is the receipt for the best years of your life."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def main():
    line = LINE.strip()
    if not line:
        raise SystemExit("entry is empty")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise SystemExit("entry exceeds 200 characters")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()
