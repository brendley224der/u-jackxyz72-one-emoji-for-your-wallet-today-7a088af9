#!/usr/bin/env python3
"""One Emoji for Your Wallet Today — make.fun entry.

The wallet today: drained to zero. Not spending, not mooning, not even
bleeding anymore — just flat, empty, out of charge. One emoji says it all:

    low battery

Pure standard library. Deterministic: the same single emoji on every run.
Writes exactly one emoji — no words, no letters, no numbers, no newline —
to /output/entry.txt, the file the grader reads.
"""

import os

# U+1FAAB LOW BATTERY: the wallet is on 0%. Nothing left to spend,
# nothing left to lose, nothing left to charge. Every trader has seen
# this icon on their phone at the worst possible moment — and that is
# exactly what this wallet looks like today.
EMOJI = "\U0001faab"

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # Write the single emoji and nothing else: no trailing newline,
    # no spaces, so the file holds exactly one character.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(EMOJI)
    # Self-check: the file must read back as exactly one character,
    # the same emoji — never blank, never more than one.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == EMOJI, "entry.txt must hold exactly one emoji"


if __name__ == "__main__":
    main()
