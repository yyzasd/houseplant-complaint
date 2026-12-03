#!/usr/bin/env python3
"""Houseplant's Complaint, One Line -- v3 entry.

Writes the plant's single text message to /output/entry.txt.

The entry: a thirsty houseplant, after a week without water, texts its
owner. Fresh angle for v3 (v1 was the plastic succulent, v2 was the
swiped app reminders): the owner has already ordered a replacement
plant, and this one has warned it. Deadpan accusation, strongest word
last, no recycled plant jokes.

Standard library only. Deterministic: the same bytes on every run.
"""

import os

ENTRY = "A week without water, and my replacement arrives Tuesday. I have already told it everything."

MAX_CHARS = 140
MAX_WORDS = 20


def validate(text: str) -> None:
    """Enforce the competition gate: 1-140 chars, <= 20 words, one line."""
    if not text or not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if len(text) != len(text.encode("utf-8")):
        # Entry is plain ASCII; this guards against accidental non-ASCII.
        raise ValueError("entry must be plain ASCII text")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} limit")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    words = text.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"entry is {len(words)} words, over the {MAX_WORDS} limit")


def main() -> None:
    validate(ENTRY)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the gate counts characters, and a smaller
    # file wins the size tie-break.
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
