#!/usr/bin/env python3
"""Donut Duel: The 1 kg High-Protein Recipe — make.fun entry.

Writes a one-line high-protein donut recipe (1 kg batch) to
/output/entry.txt.
"""

import os

LINE = ("1 kg high-protein donuts: mix 300 g flour, 200 g whey, 10 g "
        "yeast, 40 g sugar, 2 eggs, 150 ml warm milk, 40 g butter, 5 g "
        "salt; knead 8 min, proof 1 h, roll and cut, proof 30 min, fry "
        "2 min a side at 175 C. Glaze 1: 100 g dark chocolate + 20 g "
        "butter, melted. Glaze 2: 80 g Greek yogurt + 30 g honey + "
        "lemon zest. Anti-grease tips: keep oil at 175 C, drain on a "
        "rack not paper, fry small batches so the oil stays hot.")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
