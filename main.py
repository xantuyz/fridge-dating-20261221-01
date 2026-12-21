#!/usr/bin/env python3
"""Write the fridge's one-line dating profile to entry.txt."""

import os
import sys

LINE = (
    "His fridge here: he's not afraid of commitment; every hot sauce "
    "in here expired during a different relationship, and he kept all five."
)


def output_dir():
    if len(sys.argv) > 1:
        return sys.argv[1]
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def check_line(line):
    if not 1 <= len(line) <= 200:
        raise ValueError("entry must be 1 to 200 characters")
    if "\n" in line or "\r" in line or not line.strip():
        raise ValueError("entry must be one non-empty line")


def main():
    check_line(LINE)
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE)
    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    if written != LINE:
        raise RuntimeError("entry.txt read-back does not match the line")
    check_line(written)


if __name__ == "__main__":
    main()
