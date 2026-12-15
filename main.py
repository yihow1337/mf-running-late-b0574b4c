#!/usr/bin/env python3
"""Write the competition artifact: one line, the funniest late excuse.

Deterministic by construction - the line is a module constant, written as
UTF-8 with a single trailing newline, so every run produces identical bytes.
"""

import os
import sys

# The final line. Lost time up front so it reads as a late excuse, the reveal
# at the end of the clause, and a three-word button that makes it quotable.
LINE = (
    "I spent ten minutes helping a stranger push a car "
    "he was only leaning on, and he let me."
)


def main() -> int:
    text = LINE + "\n"
    # Gate self-check, kept outside assert so -O cannot strip it:
    # UTF-8 text, 1 to 200 characters, not only whitespace.
    if not text.strip() or not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1-200 characters and not blank")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    print(path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
