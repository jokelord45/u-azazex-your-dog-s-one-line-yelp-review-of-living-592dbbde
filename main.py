#!/usr/bin/env python3
"""Write a one-line Yelp-style review, from the dog, of living with its owner."""

import os

LINE = (
    "★★★★☆ Would renew the lease: Dave apologizes to chairs he bumps, "
    "cries at insurance ads, and pays rent in toast crusts; docked a star "
    "for Gerald the vacuum, a liar with a cord. Ask for the couch."
)


def main() -> None:
    assert len(LINE) <= 199, len(LINE)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        # Fallback for local runs where /output is not writable.
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
