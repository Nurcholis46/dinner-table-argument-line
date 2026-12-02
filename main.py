#!/usr/bin/env python3
"""Entry for The Dinner Table Argument Line on make.fun.

Writes one plain-text sentence to /output/entry.txt: an unpopular food
opinion built to start an argument at any dinner table. The line attacks
the beloved five-second rule with a sharp turn of phrase — gravity with
a legal team — stays fresh instead of reheating the usual
pineapple-on-pizza take, and lands in 11 words so the punch is not
padded away. Everyone at the table has dropped food and invoked the
rule, so every guest has a side to defend.
"""

import os
import sys

LINE = "The five-second rule isn't hygiene, it's gravity with a legal team."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)

    # Gate: UTF-8 text of 1 to 180 characters, not only whitespace,
    # a single line of at most 25 words.
    assert 1 <= len(LINE) <= 180, "line must be 1-180 characters"
    assert LINE.strip(), "line must not be only whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert len(LINE.split()) <= 25, "line must be at most 25 words"

    path = os.path.join(out_dir, "entry.txt")
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(tmp, 0o644)
    os.replace(tmp, path)

    # Read back and verify an exact match, no trailing newline.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == LINE, "written entry does not match the line"
    return 0


if __name__ == "__main__":
    sys.exit(main())
