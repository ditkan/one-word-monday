#!/usr/bin/env python3
"""One Word for Monday — make.fun entry.

Writes a single word to /output/entry.txt: the proposed replacement
name for Monday. Deterministic, no network, no input.

The word: Firstlight — the first light of the day. It reads as a name,
not a description or a joke; it is short, easy to say after hearing it
once, brisk rather than gloomy, and it slides into any sentence where
Monday would go ("See you Firstlight", "Firstlight morning").
"""

import os

WORD = "Firstlight"


def main() -> None:
    # The sealed gate: /output/entry.txt must be UTF-8 text of 1 to 20
    # characters, not only white space. Fail loudly here rather than
    # shipping a file the judge never sees.
    assert 1 <= len(WORD) <= 20 and WORD.strip() and " " not in WORD, (
        "entry word violates the gate"
    )
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
