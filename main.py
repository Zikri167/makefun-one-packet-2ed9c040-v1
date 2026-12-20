#!/usr/bin/env python3
"""Write the one-packet upgrade entry sentence to entry.txt."""

import os

SENTENCE = (
    "Fry an egg in chili crisp for lacy, crunchy edges and a molten yolk, then "
    "drape it over instant noodles so garlicky heat and jammy yolk gloss each "
    "strand like a ramen shop."
)


def main() -> None:
    output_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
