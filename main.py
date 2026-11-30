#!/usr/bin/env python3
"""Defend Your Weirdest Food Combo in One Line.

Writes one line of text to /output/entry.txt: a defence of soy sauce on
vanilla ice cream, argued on flavour logic (salt makes sweet taste sweeter,
cold tames the soy) so the pairing reads as salted caramel.
"""

import os

LINE = (
    "Soy sauce on vanilla ice cream: salt makes the vanilla taste more "
    "like vanilla, cold keeps the soy from tasting like soy, and together "
    "they taste like salted caramel that took the long way round."
)


def validate(text):
    """Mirror the bounty gate: 1-199 chars, not only whitespace, one line."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if not (1 <= len(text) <= 199):
        raise ValueError("entry must be 1-199 characters, got %d" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return True


def main():
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
