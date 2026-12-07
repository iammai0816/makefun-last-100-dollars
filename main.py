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
# Revised after a duplicate check: the first draft (a family dinner) shared
# four-word runs with several live entries, so this line uses a different
# spend — welding gear that earns the next hundred — with wording no live
# entry shares.
ENTRY = (
    "A secondhand welding mask, a spool of wire and a tank refill "
    "\u2014 my neighbour's gate pays $120, and that's the next "
    "hundred sorted."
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
