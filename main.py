#!/usr/bin/env python3
"""Entry for "Your Fridge Writes Your Dating Profile".

Writes one funny line (1-200 characters) to /output/entry.txt: the dating
profile a fridge would write about its owner, based on what is inside it.
"""
import os

SEGMENTS = [
    "Loyal past expiration: he's kept three mustards,",
    "a cucumber-turned-soup, and his ex's birthday cake in my freezer",
    "\u2014 swipe right and I'll finally defrost his past.",
]
LINE = " ".join(SEGMENTS)


def main():
    assert 1 <= len(LINE) <= 200
    assert LINE.strip() == LINE and LINE.strip()
    assert "\n" not in LINE and "\r" not in LINE
    assert "defrost his past" in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
