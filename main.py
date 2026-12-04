#!/usr/bin/env python3
"""One Emoji for Your Wallet Today -- recovery cycle 1.

Writes exactly one emoji to /output/entry.txt: the single emoji that best
shows what the wallet looks like today.

Cycle 1 replaces the v1 pick: the dotted-line face was already taken by an
earlier entry from another account, so it could never be judged. The new
pick is cobwebs -- the wallet has not seen cash in so long that cobwebs
have grown in it. Listings unsold, claims pending, liquid too low to even
pay a claim fee. The classic idiom, instantly understood by any trader.
"""

import os

EMOJI = "\U0001F578"  # 🕸️ spider web: cobwebs in the wallet


def main():
    # Exactly one emoji and nothing else: no newline, no spaces, no words.
    # The gate counts characters, and the judge reads the file as submitted.
    # One emoji only -- a second glyph, even a variation selector, would
    # break the "exactly one single emoji" rule, so the bare code point
    # is written with no variation selector attached.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EMOJI)
    assert len(EMOJI) == 1, "entry must be exactly one emoji"


if __name__ == "__main__":
    main()
