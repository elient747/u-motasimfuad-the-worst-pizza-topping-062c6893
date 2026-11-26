#!/usr/bin/env python3
"""The Worst Pizza Topping — one original line, 1 to 200 characters,
pitching a terrible pizza topping with a real joke.

Pure Python 3 standard library only (os). No network, no randomness,
no clock: every run writes the same single line to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""
# Revised: the onion stays in its skin and cries harder than the
# eater will — the topping itself does the crying, which is the joke.
import os


def write_entry():
    line = (
        "Our new topping: a single unpeeled onion, still in its skin, "
        "crying harder than you will after the first bite."
    )
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    return line


if __name__ == "__main__":
    print(write_entry())
