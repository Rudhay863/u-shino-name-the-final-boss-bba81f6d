#!/usr/bin/env python3
"""Name the Final Boss — make.fun bounty entry.

Writes one original final-boss name, and nothing else, to /output/entry.txt.
The name was invented for this bounty: it must sound epic spoken aloud,
be memorable days later, and fit the last encounter of a game.
"""

import os

BOSS_NAME = "The Ninth Silence"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(BOSS_NAME)


if __name__ == "__main__":
    main()
