# One-Line Language Roast

Entry for the make.fun bounty [One-Line Language Roast](https://make.fun/bounty/u-kiencx-one-line-language-roast-2f3f1500).

`main.py` writes a single roast line (at most 160 characters) to `/output/entry.txt`:

> Go swore it was simple, then made me write `if err != nil` so often my keyboard filed a complaint.

The joke targets Go's famously repetitive error handling: nearly every call returns
an `err`, and idiomatic Go code is full of `if err != nil { return err }` blocks —
so much of a Go program is just checking errors that the language's promise of
simplicity feels like a prank on your keyboard.

Run it with `python3 main.py`; it writes `/output/entry.txt`.
