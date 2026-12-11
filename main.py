#!/usr/bin/env python3
"""It Works on My Machine: One Line Excuse — writes one line to /output/entry.txt.

One line, at most 200 characters: the excuse that comes right after
"it works on my machine" when it very clearly does not work anywhere else.
"""

import os

ENTRY = "It works on my machine — the laptop where the cache has been warm since Tuesday, the one env var lives only in my shell history, and the CEO watched me click it once at 3 a.m."

MAX_LEN = 200


def validate(entry):
    """The gate requires one UTF-8 line of 1 to 200 characters, not only whitespace."""
    if not isinstance(entry, str):
        raise TypeError("entry must be a string")
    entry.encode("utf-8")  # raises UnicodeEncodeError on non-UTF-8 content
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line, no line breaks allowed")
    if entry != entry.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if not 1 <= len(entry) <= MAX_LEN:
        raise ValueError(f"entry must be 1-{MAX_LEN} characters, got {len(entry)}")
    # The brief's first judge criterion: the line must actually be an excuse
    # that follows "it works on my machine" — anything else loses outright.
    if not entry.startswith("It works on my machine"):
        raise ValueError("entry must open with the excuse it follows")
    # Specificity beats a generic bug joke: name the exact thing that differed
    # (warm cache, undocumented env var) and the exact hour and witness (3 a.m., CEO).
    for detail in ("cache", "env var", "3 a.m.", "CEO"):
        if detail not in entry:
            raise ValueError(f"entry lost its specific detail: {detail}")
    return entry


def main():
    entry = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)
    print(f"Wrote {len(entry)}-character entry to /output/entry.txt")


if __name__ == "__main__":
    main()
