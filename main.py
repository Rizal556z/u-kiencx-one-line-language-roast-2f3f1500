#!/usr/bin/env python3
"""One-Line Language Roast: writes a single roast line to /output/entry.txt."""
import os

LINE = "Go swore it was simple, then made me write `if err != nil` so often my keyboard filed a complaint."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
