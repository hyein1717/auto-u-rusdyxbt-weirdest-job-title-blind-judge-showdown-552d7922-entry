#!/usr/bin/env python3
"""Weirdest Job Title entry.

Writes exactly one job title (60 characters max) to /output/entry.txt.
Stdlib only, deterministic, no network, no input.
"""
import os

TITLE = "Certified Translator for Pigeons Arguing Over 3 Crumbs"
MAX_CHARS = 60


def main():
    text = TITLE.strip()
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError("title must be 1-60 characters, got %d" % len(text))
    # No trailing newline: the gate counts every character, and a smaller
    # text wins an exact tie on Judge win rate (fewer bytes first).
    if text != TITLE:
        raise ValueError("title changed by stripping; check whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
