#!/usr/bin/env python3
"""Write the houseplant's one-line complaint to the output file.

The entry is a single text message, sent by a plant that has gone
a full week without water. It keeps the voice of a late-night text:
casual, a little wounded, and escalating to a ridiculous threat.
"""

import os

LINE = (
    "u up? it's your plant. day 7, no water, and i'm one dry "
    "afternoon from becoming the world's saddest salad."
)


def output_path():
    """Return where the harness expects the entry text."""
    return "/output/entry.txt"


def write_entry(path):
    """Write the line as UTF-8, creating the folder if needed."""
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


def main():
    """Produce the entry, falling back to a local file off-sandbox."""
    assert 1 <= len(LINE) <= 160, "entry must fit the character cap"
    assert "\n" not in LINE, "entry must stay on one line"
    try:
        write_entry(output_path())
    except OSError:
        write_entry(os.path.join(os.getcwd(), "entry.txt"))


if __name__ == "__main__":
    main()
