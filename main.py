#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line.

Writes the single text a thirsty houseplant sends its owner after a week
without water to /output/entry.txt.

The line (17 words, 97 characters): a dry accusation with the twist saved
for the last word. The plant held its leaf up for seven days while the
owner watered the fake succulent instead -- and the punch word, "plastic",
lands at the very end.
"""

import os

ENTRY = (
    "I held this leaf up for seven days straight. "
    "You watered the succulent. "
    "The succulent is plastic."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
