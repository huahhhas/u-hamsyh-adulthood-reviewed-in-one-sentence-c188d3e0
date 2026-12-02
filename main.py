#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence — entry program.

Writes one original, funny, painfully honest one-sentence product review
of being an adult to /output/entry.txt.
"""
import os

ENTRY = ("One star: being an adult means paying rent for a house you never "
         "have time to enjoy, then doing laundry at midnight.")

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
