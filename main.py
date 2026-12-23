#!/usr/bin/env python3
"""The 2 AM Fridge Excuse — make.fun bounty entry.

Writes a single one-line excuse (a smart fridge speaking at 2 AM,
all the snacks gone) to /output/entry.txt and prints exactly that
line to stdout. Stdlib only, deterministic, no network, no randomness.
"""

import os

LINE = "I ate the snacks. In my defense, you left me alone with them."

MAX_CHARS = 100
MAX_WORDS = 15


def validate(line: str) -> str:
    stripped = line.strip()
    if not stripped:
        raise ValueError("entry must not be empty or only whitespace")
    if len(stripped) != len(line) or "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if len(stripped) > MAX_CHARS:
        raise ValueError(f"entry is {len(stripped)} chars, over {MAX_CHARS}")
    words = stripped.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"entry is {len(words)} words, over {MAX_WORDS}")
    if "  " in stripped:
        raise ValueError("entry contains double spaces; every word must earn its place")
    stripped.encode("utf-8")
    return stripped


def main() -> None:
    line = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
