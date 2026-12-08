#!/usr/bin/env python3
"""One sentence that makes a stranger smile.

make.fun competition: u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083
Writes exactly one sentence (max 280 characters) to /output/entry.txt.
Standard library only, fully deterministic.
"""

import os

SENTENCE = (
    "You have the exact energy of someone who always finds money "
    "in an old coat pocket, and I hope today is the day it happens again."
)


def main() -> None:
    sentence = SENTENCE.strip()
    assert sentence, "sentence must not be empty"
    assert len(sentence) <= 280, f"sentence is {len(sentence)} chars, over 280"
    assert sentence.count(".") == 1, "must be exactly one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(sentence + "\n")


if __name__ == "__main__":
    main()
