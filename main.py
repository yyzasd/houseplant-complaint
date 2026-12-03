#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line (v2).

Writes the single text a thirsty houseplant sends its owner after a week
without water to /output/entry.txt.

The line (15 words, 78 characters): the owner's phone app reminded them to
water the plant three times, and the owner swiped every reminder away. The
neglect is active, not forgetful -- the plant knows the reminders arrived,
because the plant was right there when they were dismissed. The repeated
"three times" is the punch: the first occurrence states the reminders, the
second turns them into an accusation, and the line ends on the count of how
many chances the owner threw away. No photosynthesis joke, no drama-queen
plea: just a dry, specific charge the owner cannot deny.
"""

import os

ENTRY = (
    "Your app reminded you to water me three times. "
    "You swiped it away three times."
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
