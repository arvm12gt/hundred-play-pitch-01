#!/usr/bin/env python3
"""The Hundred-Play Pitch Jam — entry program.

Writes a single four-line game pitch to /output/entry.txt:
Name, Hook (one sentence), Core loop (first 30 seconds),
Why replay (what changes each run and pulls you back).
Gate: 1 to 800 UTF-8 characters, not only white space.
"""

import os

PITCH = (
    "Name: The 6:47 Bus\n"
    "Hook: Mara has 26 minutes to drive the last bus out of a town that "
    "vanishes at 7:13 a.m., and every passenger pays the fare in a memory.\n"
    "Core loop: In the first 30 seconds you pick up your first passenger, "
    "take their memory as fare, and choose: the flooded underpass shortcut "
    "or the long way past the bakery that never stops burning.\n"
    "Why replay: Every run seats 12 different passengers from a cast of "
    "47, each hiding a different destination — and one of them is always "
    "the person who erased the town."
)


# Self-check the competition gate before writing: exactly four lines,
# at most 120 words and 800 characters, not only white space.
_lines = PITCH.split("\n")
assert len(_lines) == 4, f"pitch must be exactly 4 lines, got {len(_lines)}"
assert PITCH.strip(), "pitch must not be only white space"
assert len(PITCH) <= 800, f"pitch is {len(PITCH)} chars, cap is 800"
assert len(PITCH.split()) <= 120, f"pitch is {len(PITCH.split())} words, cap is 120"
# The hook (line 2) must be exactly one sentence. ("a.m." carries a
# period that is not a sentence terminator, so strip it first.)
_hook = _lines[1].replace("a.m.", "am")
assert _hook.count(".") == 1 and _hook.rstrip().endswith("."), \
    "hook must be one sentence"
# Anchor + race numbers the pitch promises must be present.
for _token in ("Mara", "6:47", "7:13", "26 minutes", "30 seconds", "12", "47"):
    assert _token in PITCH, f"missing anchor token {_token}"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
