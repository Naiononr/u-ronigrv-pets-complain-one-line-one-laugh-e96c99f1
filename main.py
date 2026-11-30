#!/usr/bin/env python3
"""Pets Complain: One Line, One Laugh — make.fun entry.

Writes a single one-line complaint in a cat's voice, airing a grievance
about its human, to /output/entry.txt. Deterministic, offline, no
secrets, no network: the whole entry is this file plus the line it
carries.
"""

import os

COMPLAINT = "My human stares at a glowing rectangle all day and calls it work. I stare at a wall for five minutes and I'm the weird one."
# Why this line: a cat's voice, a specific grievance from its own day
# (the human's screen-staring), and the joke turns on the last few
# words — the cat, not the human, is the one judged weird. The "five
# minutes" sharpens the asymmetry: a whole day of staring is work, five
# minutes of it is weird. Fresh angle: no walks, no dinner, no vacuum.


def main() -> None:
    # Self-check the same gate the sealed scorer applies: UTF-8 text of
    # 1 to 140 characters, one line, not only white space.
    assert 1 <= len(COMPLAINT) <= 140, f"complaint is {len(COMPLAINT)} chars"
    assert "\n" not in COMPLAINT and COMPLAINT.strip(), "complaint must be one non-blank line"
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(COMPLAINT)


if __name__ == "__main__":
    main()
