#!/usr/bin/env python3
"""Madam Moiselle DIY perfume recipe entry.

Writes one short original 'inspired by' recipe (<=280 characters) to
/output/entry.txt for the make.fun bounty
"How to Make Madam Moiselle Perfume".

The recipe recreates the scent from its public notes only: top orange,
mandarin, bergamot, orange blossom; heart Turkish rose, jasmine,
ylang ylang, mimosa; base patchouli, white musk, vanilla, vetiver,
tonka, opoponax. Numbers are drops into 30 ml of perfumer's alcohol.
"""

import os

RECIPE = (
    "Madam Moiselle: mix drops in 30ml alcohol, top orange 8, mandarin 5, "
    "bergamot 5, orange blossom 4; heart Turkish rose 6, jasmine 5, "
    "ylang ylang 4, mimosa 3; base patchouli 4, white musk 4, vanilla 3, "
    "vetiver 3, tonka 2, opoponax 2. Macerate 4 weeks. "
    "Patch-test; avoid eyes, kids."
)


def main():
    text = RECIPE
    assert 1 <= len(text) <= 280, f"recipe length {len(text)} out of gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
