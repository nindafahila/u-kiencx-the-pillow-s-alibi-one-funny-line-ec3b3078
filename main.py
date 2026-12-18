#!/usr/bin/env python3
"""The Pillow's Alibi: one funny line, spoken by the pillow itself.

Writes entry.txt (1-160 characters, a single line) into the directory
named by MAKEFUN_OUTPUT_DIR, defaulting to /output.
Standard library only; identical bytes on every run.
"""

import os
import stat
from pathlib import Path

CHAR_LIMIT = 160

# The defence rests on three exhibits only a pillow could present:
# years of drool, years of snoring, and one fatal flip to the cool side.
YEARS_OF_SERVICE = 8
BURDENS = ("drool", "snoring", "3 a.m. regrets")
FLIP_TIME = "7:58"


def grievance() -> str:
    """Open with the pillow's long, damp record of service."""
    burdens = ", ".join(BURDENS[:-1]) + f", and {BURDENS[-1]}"
    return f"{YEARS_OF_SERVICE} years of {burdens}"


def alibi() -> str:
    """The cool-side flip is the timestamp nobody sleeps through."""
    return f"He flipped me to the cool side at {FLIP_TIME}."


def build_line() -> str:
    """One line, one joke, no second punchline sneaking in behind it."""
    line = (
        f"{grievance()}, and suddenly I'm the problem? "
        f"{alibi()} Case closed."
    )
    if "\n" in line:
        raise ValueError("the alibi must stay on a single line")
    if not 1 <= len(line) <= CHAR_LIMIT:
        raise ValueError(f"line is {len(line)} chars, limit is {CHAR_LIMIT}")
    return line


def output_path() -> Path:
    """The harness points MAKEFUN_OUTPUT_DIR at its collection folder."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"


def write_entry() -> Path:
    """File the testimony as UTF-8 with plain readable permissions."""
    destination = output_path()
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(build_line(), encoding="utf-8")
    destination.chmod(stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    return destination


def main() -> None:
    written = write_entry()
    print(f"wrote {written} ({len(build_line())} characters)")


if __name__ == "__main__":
    main()
