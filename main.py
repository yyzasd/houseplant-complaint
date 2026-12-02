#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line.

Writes the single text a thirsty houseplant sends its owner after a week
without water to /output/entry.txt.

The line (14 words, 81 characters): a dry accusation with the twist saved
for the last word. The plant has gone seven days without water while the
owner kept misting the fake succulent instead -- and the punch word,
"plastic", lands at the very end. The clipped opening ("Seven days, no
water.") reads like a real text message, and "watched you mist" makes the
neglect concrete: the owner tended the plant that never needed it.
"""

import os

ENTRY = (
    "Seven days, no water. "
    "I watched you mist the succulent. "
    "The succulent is plastic."
)

MAX_CHARS = 140
MAX_WORDS = 20


def main() -> None:
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(ENTRY)}")
    if len(ENTRY.split()) > MAX_WORDS:
        raise ValueError(f"entry must be <= {MAX_WORDS} words")
    if "\n" in ENTRY:
        raise ValueError("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
