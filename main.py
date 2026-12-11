#!/usr/bin/env python3
"""The Funniest One-Line Thing Your Laptop Said Before Dying.

Writes the entry to /output/entry.txt.
Gate (from the competition kit): /output/entry.txt must be UTF-8 text of
one line, 1 to 120 characters, not only white space.

Three candidates, judged pairwise (last-words authenticity first, then
immediate punchline, distinct laptop voice, short and sharp):

A. "I die as I lived: stuck at 99% updated, restarting in ten minutes."
   Laptop-specific and neat, but "I die as I lived" is a borrowed frame
   and the voice is a caption, not a dying machine speaking.

B. "I saw what you searched at 3 a.m. — I'll take it to my grave.
   You're welcome."
   A loyal, sarcastic deathbed confession: the laptop's final act is
   keeping its owner's secrets. Instantly readable, unmistakably the
   machine talking, and "to my grave" makes it true last words.

   REVISION (second pass, tightened): "what you searched" is four words
   doing one word's job, and the em dash slows the deathbed rhythm.
   Cut to three flat sentences, each shorter than the last:
   "I saw your 3 a.m. searches. I'll take them to my grave.
   You're welcome." Same joke, faster fade-out.

C. "Don't mourn me. Mourn the unsaved document."
   Shortest and sharp, but generic — any dying computer could say it,
   and it has no personality beyond the one twist.

Pairwise: B beats A (real voice, fresher angle than the update joke),
B beats C (more character, punchline lands harder), C beats A (tighter).
Winner: B.
"""

import os

ENTRY = "I saw your 3 a.m. searches. I'll take them to my grave. You're welcome."


def main():
    # Gate self-check: exactly one line, 1-120 characters, non-blank.
    assert "\n" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 120, f"entry is {len(ENTRY)} chars, must be 1-120"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
