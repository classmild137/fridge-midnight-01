#!/usr/bin/env python3
"""fridge-midnight-01: one line on opening the fridge at midnight.

Draft thinking: avoid the stock moves -- the sad fridge light, the
snack raid, the broken diet vow. The truest midnight behaviour is
re-opening the same fridge minutes later as if the contents might
have changed, and the bleakest honest contents are condiments.
Draft line: refusing to accept that the official answer is still
condiments. It is relatable, but it only reports the disappointment;
it needs an absurd engine doing the work, not just a verdict.

Revision: give the midnight stare a job. The narrator is not raiding
anything; they are chairing a board meeting with the leftovers about
which one gets promoted to breakfast -- a solemn corporate ritual
performed in pyjamas. That sets up real candidates, so the payoff can
betray them: the condiments, who were never food, keep winning the
vote. One sentence, setup and twist, and the last word is the bleak
truth every midnight fridge-opener recognises.
"""

import os
import sys

# Gate: UTF-8 text, 1 to 280 characters, a single sentence/line.
# Revised final: board-meeting engine, condiments-win payoff.
LINE = (
    "At midnight I open the fridge to hold a board meeting with "
    "the leftovers about which one gets promoted to breakfast, "
    "and somehow the condiments always win the vote."
)

DEFAULT_OUTPUT = "/output/entry.txt"


def check(line):
    if not 1 <= len(line) <= 280:
        raise ValueError(f"line is {len(line)} characters, gate is 1-280")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if line != line.strip() or not line.strip():
        raise ValueError("line has stray surrounding whitespace")
    line.encode("utf-8")


def main(argv):
    check(LINE)
    out_path = argv[1] if len(argv) > 1 else DEFAULT_OUTPUT
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    payload = (LINE + "\n").encode("utf-8")
    with open(out_path, "wb") as fh:
        fh.write(payload)
    with open(out_path, "rb") as fh:
        if fh.read() != payload:
            raise RuntimeError("output file does not match the entry line")
    print(LINE)
    print(f"wrote {len(payload)} bytes ({len(LINE)} chars) to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
