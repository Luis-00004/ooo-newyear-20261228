#!/usr/bin/env python3
"""Funniest Out-of-Office Reply for New Year's Day — Luis make.fun entry.

Writes the single-sentence OOO reply to /output/entry.txt.
"""
import os

LINE = (
    "Out of office for New Year's Day — your email technically arrived "
    "last year, so I have had a whole year to ignore it and I am not "
    "breaking that streak now."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
