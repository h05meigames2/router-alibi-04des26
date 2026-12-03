#!/usr/bin/env python3
"""The Router's Alibi — make.fun bounty entry.

Writes one comedic line, in the voice of a WiFi router, explaining why it
dropped the connection at exactly the wrong moment. Deterministic: no
randomness, no network, no API keys.
"""

import os

ENTRY = "I heard you say 'I love you' on the call, so I dropped the connection — you never say that to me."
# The alibi's joke: the router is jealous. It overheard a tender moment on
# the video call and cut the line out of spite — petty, specific, and in
# the router's own voice, not a generic "weak signal" excuse.


def main() -> None:
    if not 1 <= len(ENTRY) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(ENTRY)}")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
