# -*- coding: utf-8 -*-
"""make.fun entry program (extra: Phone Dies at 1%).

Bounty: Phone Dies at 1%: One-Line Joke Contest
(make.fun slug: u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29)

Writes the exact approved one-line entry to /output/entry.txt.
Approved 2026-12-12 by the authorized review subagent (Zhang delegated
approval; free entries may all be entered). Verified at 113 characters
(limit 140). No trailing newline is added, so the file is byte-identical
to the approved line.

Character-limit rule (from the bounty gate): /output/entry.txt must be
UTF-8 text of 1 to 140 characters. This program asserts that bound
before writing, so a miscounted draft fails loudly here instead of
at grading.
"""
import os

# The approved entry line, verbatim.
ENTRY = "At 1%, my phone turns philosopher: 'You had 99 chances to charge me, and you chose this exact moment to need me.'"
MAX_CHARS = 140  # bounty gate: 1-140 characters

def main():
    assert "\n" not in ENTRY, "entry must be exactly one line"
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars, gate is 1-{MAX_CHARS}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(ENTRY)

if __name__ == "__main__":
    main()
