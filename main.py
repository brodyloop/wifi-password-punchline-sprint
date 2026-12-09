#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint — one line of comedy about Wi-Fi passwords."""

import os

LINE = "I renamed the network 'No Free Wi-Fi' and set the password to 'BuyACoffeeFirst' — the café next door went bankrupt."

# The entry is a single fixed line: the joke turns on both the network
# name and the password, and snaps shut with a concrete consequence
# (the café next door going bankrupt) rather than an abstract feeling.
OUTPUT_PATH = "/output/entry.txt"


def write_entry(line):
    """Write the line with no trailing newline, UTF-8, exactly as-is."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(line)


def main():
    write_entry(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
