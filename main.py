#!/usr/bin/env python3
"""Write the entry text deterministically (same output every run)."""
import os

ENTRY = """★☆☆☆☆ Respawns me in the same lava, hoards 99 potions 'for later,' skips every cutscene, then rage-quits blaming lag. I need a new player."""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "."
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY.rstrip("\n") + "\n")

if __name__ == "__main__":
    main()
