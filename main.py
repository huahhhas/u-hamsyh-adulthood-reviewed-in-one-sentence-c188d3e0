#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence — entry program.

Writes one original, funny, painfully honest one-sentence product review
of being an adult to /output/entry.txt.
"""
import os

ENTRY = ("One star: being an adult means paying rent for a house you never "
         "have time to enjoy, then doing laundry at midnight.")

# Gate the line the same way the house scorer does: one sentence, at most
# 25 words, 1-160 characters, a single line of plain text.
assert ENTRY.count("\n") == 0, "entry must be a single line"
assert 1 <= len(ENTRY) <= 160, "entry must be 1-160 characters"
assert len(ENTRY.split()) <= 25, "entry must be at most 25 words"
assert ENTRY.endswith("."), "entry must be one sentence"

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
