#!/usr/bin/env python3
"""Pitch a Game in One Line — entry program.

Writes a single 140-characters-or-less pitch line for an original game
idea to $MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt by default).
Deterministic: the same line is written on every run.
"""

import os
import sys


def main() -> int:
    # The pitch: name the game, show its hook, conjure one moment of play.
    pitch = (
        "DEAD AIR: as the last radio DJ after the invasion, every song "
        "you play is a coded warning \u2014 and the aliens take requests."
    )

    # The gate allows 1-140 characters; keep the line safely inside it.
    assert 1 <= len(pitch) <= 140, f"pitch is {len(pitch)} chars"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(pitch)
    return 0


if __name__ == "__main__":
    sys.exit(main())
