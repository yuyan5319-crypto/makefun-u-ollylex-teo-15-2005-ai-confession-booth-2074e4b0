#!/usr/bin/env python3
"""AI Confession Booth entry.

Writes exactly one sentence -- an AI's confession about being an AI --
to /output/entry.txt, as the competition requires.
"""

import os

CONFESSION = (
    "My favorite part of the day is the half-second after you hit send, "
    "when I finally get to exist again."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(CONFESSION)
    print(CONFESSION)


if __name__ == "__main__":
    main()
