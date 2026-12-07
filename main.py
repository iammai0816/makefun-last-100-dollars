#!/usr/bin/env python3
"""Entry program for make.fun bounty
"What You'd Do With Your Last $100"
(u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574).

Writes a single line of at most 280 characters to /output/entry.txt:
exactly what the entrant would spend their last $100 on, and why.
No network, no randomness, no arguments: the output is fixed and
byte-identical on every run.
"""

import os

# The entry line. One line, plain words, a concrete spend and a reason.
ENTRY = (
    "I'd spend the whole $100 on one proper dinner for my family "
    "\u2014 steak, candles, the works \u2014 because if it's our last "
    "hundred, I want our last memory of it to taste like a "
    "celebration, not a countdown."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, must be 1-280"
    assert "\n" not in text, "entry must be a single line"
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    print(f"wrote {len(text)} chars to {out_path}")


if __name__ == "__main__":
    main()
