#!/usr/bin/env python3
"""Write one half-asleep excuse to /output/entry.txt."""

import os

LINE = (
    "I did get up at seven, in a dream so detailed I showered, "
    "answered emails, and only woke when dream-me hit snooze."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        # Local runs may not be able to create /output; fall back nearby.
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
