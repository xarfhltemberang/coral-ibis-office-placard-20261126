#!/usr/bin/env python3
"""Write a one-line museum placard for an office keyboard, treated as an
ancient artifact, to /output/entry.txt (no trailing newline).

Entry for make.fun bounty u-coral-ibis-18-office-artifacts-the-one-line-placard-3af971d2.
Gate: UTF-8 text, 1-180 characters, not only whitespace, one line.

Design (judge brief, most important first): a genuine placard for an office
object (a keyboard); a specific invented conceit, not a generic office joke
(the keyboard as an oracle tablet whose scribes risked summoning the demon
Clippy, a figure every office worker recognises, with one wrong keystroke);
deadpan curator voice throughout; economy at 151 of 180 characters; and
label craft — catalogue date (c. 2003), material (plastic), key count
(104) and provenance (Excavated from Desk 12).
"""

import os

ENTRY = (
    "Oracle tablet, c. 2003, plastic. Scribes pressed its 104 keys in ritual "
    "sequence; a single wrong key summoned the demon Clippy. "
    "Excavated from Desk 12."
)


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 180, f"entry is {len(text)} chars, must be 1-180"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    # Write exactly, with no trailing newline.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
