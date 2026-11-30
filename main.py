#!/usr/bin/env python3
"""The Funniest Gym Excuse.

Writes one funny one-line excuse for skipping the gym today.
Standard library only. Deterministic: the same line every run.
"""
import os


ENTRY = (
    "I'm skipping the gym today — I already got my workout in carrying "
    "every grocery bag inside in one trip, and my arms have officially retired."
)


def validate_entry(text):
    """Gate check: UTF-8 text, 1 to 200 characters, single line, not blank."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if not text or not text.strip():
        raise ValueError("entry must not be blank")
    if len(text) > 200:
        raise ValueError("entry is %d characters, over the 200 limit" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")


def main():
    validate_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
