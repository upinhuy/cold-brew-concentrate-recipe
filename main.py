#!/usr/bin/env python3
"""Write one home cold brew concentrate recipe to /output/entry.txt.

Stdlib only, no network, no environment secrets. The output path may be
overridden with the ENTRY_OUTPUT environment variable for local testing;
the grader default is /output/entry.txt.
"""

import os

RECIPE = (
    "Mix 80 g coarse-ground coffee and 640 g cold water in a jar. "
    "Steep 16 hours, filter twice through paper, never squeeze the grounds. "
    "Dilute 1:1 with water. Smooth, never bitter."
)


def main() -> None:
    # The sealed gate rejects anything outside 1-180 characters; fail
    # loudly here rather than shipping an invalid entry.
    if not 1 <= len(RECIPE) <= 180:
        raise ValueError(f"recipe is {len(RECIPE)} chars, must be 1-180")
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
