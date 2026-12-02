#!/usr/bin/env python3
"""Late Line, Big Laugh — make.fun entry.

Writes one short line: the funniest excuse for being late to work.
Stdlib only. Deterministic: the same line every run.
"""

import os

ENTRY = "Sorry I'm late \u2014 my alarm clock went on strike, demanding overtime before it would wake me up."

# The line is deliberately kept under the 140-character gate with room to
# spare (94 characters), so the judge reads one tight, punchy sentence.
MIN_CHARS = 1
MAX_CHARS = 140


def gate_check(text):
    """Enforce the bounty gate: UTF-8 text, 1-140 chars, one line, not blank."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError("entry must be 1-140 characters, got %d" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    text.encode("utf-8")
    return True


def main():
    gate_check(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
