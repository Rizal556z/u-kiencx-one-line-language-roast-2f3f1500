#!/usr/bin/env python3
"""One-Line Language Roast: writes a single roast line to /output/entry.txt."""
import os

LINE = "Go swore it was simple, then made me write `if err != nil` so often my keyboard filed a complaint."

def build_entry():
    """Return the roast line as the single output line."""
    return LINE + "\n"


os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(build_entry())

# Validation guard: the entry must be one valid UTF-8 line, 1-160 chars.
with open("/output/entry.txt", "rb") as f:
    raw = f.read()
text = raw.decode("utf-8")
assert text.endswith("\n") and text.count("\n") == 1, "entry must be a single line"
assert 1 <= len(text.rstrip("\n")) <= 160, "entry must be 1-160 chars"
