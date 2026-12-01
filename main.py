#!/usr/bin/env python3
"""Donut Duel: The 1 kg High-Protein Recipe — make.fun entry.

Writes a one-line high-protein donut recipe (1 kg batch) to
/output/entry.txt.
"""

import os

LINE = ("High-protein donuts, 1 kg batch: 400 g Greek yogurt, 300 g "
        "oat flour, 4 scoops whey, 3 eggs, 2 tsp baking powder, 1 "
        "tsp vanilla, 60 g honey; mix, pipe into molds, bake 18 min "
        "at 180 C; glaze with 100 g dark chocolate and crushed "
        "peanuts. About 95 g protein per kg, 8 donuts.")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
