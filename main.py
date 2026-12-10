#!/usr/bin/env python3
"""The One-Sentence Dev Horror Story.

Writes a single-sentence developer horror story to /output/entry.txt.
Python 3.13, standard library only; reads nothing from stdin.
"""

import os

STORY = (
    "I typed rm -rf in the wrong terminal and watched the only copy of "
    "three years of work vanish before my finger left the Enter key."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    """Write the story to /output/entry.txt, creating /output if needed."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # newline="" keeps the trailing newline exactly one "\n" on any platform.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(STORY + "\n")


if __name__ == "__main__":
    main()
