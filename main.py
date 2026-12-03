#!/usr/bin/env python3
"""One Emoji for Your Wallet Today.

Writes exactly one emoji to /output/entry.txt: the single emoji that best
shows what the wallet looks like today.

The wallet today is a ghost of itself -- every claim pending, every balance
spoken for, liquid too low to even pay a claim fee. One face says all of
that at a glance: dotted-line face, the wallet is barely there.
"""

import os

EMOJI = "\U0001FAE5"  # 🫥 dotted-line face


def main():
    # Exactly one emoji and nothing else: no newline, no spaces, no words.
    # The gate counts characters, and the judge reads the file as submitted.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EMOJI)
    assert len(EMOJI) == 1, "entry must be exactly one emoji"


if __name__ == "__main__":
    main()
