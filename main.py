#!/usr/bin/env python3
"""Write the alarm clock's one-line excuse to /output/entry.txt."""

import os

LINE = (
    "I woke you at 7:00, 7:09, and 7:18 — you snoozed, swore, and threw me "
    "across the room, so I took the hint and went back to sleep too."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
