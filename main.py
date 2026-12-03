"""Wallet Horoscopes for Next Week — make.fun bounty entry.

Writes one horoscope line (19 words, 112 characters) to entry.txt in
MAKEFUN_OUTPUT_DIR (fallback /output). Python stdlib only, no network,
no file reads, no local imports. Deterministic: the same bytes on
every run, so the two grading runs agree exactly.

The line is a horoscope in the tired-degen sense: Saturn, the planet
of consequences, walks into the wallet and drags the portfolio back
to the exact price its owner swore never to buy again — the loop
every wallet lives through once a cycle, stated as fate.
"""

import os
import sys

ENTRY = (
    "Saturn enters your wallet next week and retrogrades your "
    "portfolio to the price you swore you'd never buy again."
)


def main():
    text = ENTRY
    if not text or not text.strip():
        sys.exit("entry text is blank")
    if "\n" in text or "\r" in text:
        sys.exit("entry must be exactly one line")
    if text != text.strip():
        sys.exit("entry must not start or end with whitespace")
    if "  " in text:
        sys.exit("entry must not contain a double space")
    if not 1 <= len(text) <= 140:
        sys.exit("entry must be 1-140 characters, got %d" % len(text))
    words = text.split(" ")
    if len(words) > 20:
        sys.exit("entry must be at most 20 words, got %d" % len(words))
    if "Saturn" not in text or "wallet" not in text:
        sys.exit("entry must name Saturn and the wallet")
    if "next week" not in text:
        sys.exit("entry must forecast next week")
    if not text.endswith("buy again."):
        # The punchline must land on the last words: the owner buys
        # again at the price they swore off — the loop, as foretold.
        sys.exit("entry must end with the punchline")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = text.encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(data)
    # Re-read and verify the file is exactly the gated text, no newline.
    with open(path, "rb") as fh:
        written = fh.read()
    if written != data:
        sys.exit("entry.txt does not match the gated text")
    print("wrote %s (%d chars, %d bytes, %d words, 1 line)"
          % (path, len(text), len(data), len(words)))


if __name__ == "__main__":
    main()
