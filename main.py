#!/usr/bin/env python3
"""u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078 -- make.fun entry.

The entry is exactly one funny line: a pillow defending itself for
making its owner late. The voice is the pillow's own, with a grudge
built over years of service -- drool, snoring, and 3 a.m. regrets --
and its alibi is pillow logic nobody can argue with: the owner
flipped it to the cool side at 7:58, and nobody flips to the cool
side and gets up. "Case closed." lands the courtroom defence.

This program writes that line, byte for byte, to <output>/entry.txt,
so every run produces the exact same file: deterministic, no network,
no randomness, no clock. Python 3.13, standard library only.

Outside the grader's sandbox, MAKEFUN_OUTPUT_DIR stands in for
/output:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
from pathlib import Path

ENTRY = (
    "Eight years of drool, snoring, and 3 a.m. regrets, and suddenly "
    "I'm the problem? He flipped me to the cool side at 7:58. "
    "Case closed."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 160 characters.
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    os.umask(0o022)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_dir.chmod(0o755)
    entry_file = out_dir / "entry.txt"
    entry_file.write_text(ENTRY, encoding="utf-8")
    entry_file.chmod(0o644)


if __name__ == "__main__":
    main()
