#!/usr/bin/env python3
"""The Funniest One-Line Out-of-Office Auto-Reply entry.

Writes one line: an away message that routes urgent matters
to the office microwave, which beeps with authority and
ignores everyone equally. Deterministic, standard library
only.
"""
import os
import sys

# Revised from the draft candidates: the calendar-with-anxiety
# line was a clever nod rather than a laugh, and the seagull
# line ended in the crowded inbox/boundaries pool (inbox in 26
# of 439 titles, houseplant in 25). The microwave line keeps a
# real away-message shape up front, then one concrete absurd
# instruction, and ends on its strongest beat. "Please" was
# dropped because the politeness slowed the turn; "beeps with
# authority" gives the microwave rank so the final clause
# demotes the sender. Final line is 145 characters, one line,
# inside the 1-200 gate.
LINE = (
    "I'm out of office until Monday. For urgent matters, "
    "shout my name at the office microwave — it beeps with "
    "authority and ignores everyone equally."
)


def main() -> None:
    # Gate self-check: one line, 1-200 characters, not blank.
    assert 1 <= len(LINE) <= 200 and LINE.strip() and "\n" not in LINE
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
