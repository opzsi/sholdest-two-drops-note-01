#!/usr/bin/env python3
"""Two Drops Left: a passive-aggressive coffee machine note.

Writes the one-line note to /output/entry.txt and prints it.
Stdlib only, no network.
"""

import os

ENTRY = (
    "Thanks to whoever left two drops: I have named them, "
    "raised them as my own, and will be brewing a full pot "
    "for the rest of us."
)


def main():
    # Gate: 1 to 180 characters, not only white space.
    if not 1 <= len(ENTRY) <= 180 or not ENTRY.strip():
        raise ValueError("entry must be 1-180 chars, got %d" % len(ENTRY))
    print(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
