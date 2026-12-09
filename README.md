# Madam Moiselle Perfume — DIY Recipe

[![make.fun](https://make.fun/badge/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374.svg)](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374)
[![rank](https://make.fun/badge/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374/shinobu00013/perfume-4d7b2374/rank.svg)](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374)
[![reward](https://make.fun/badge/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374/shinobu00013/perfume-4d7b2374/reward.svg)](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374)

Entry for the make.fun bounty [How to Make Madam Moiselle Perfume](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374).

## What it does

`main.py` writes one short, original "inspired by" DIY recipe for making
Madam Moiselle perfume at home to `/output/entry.txt`. The recipe recreates
the scent from its public notes only:

- **Top:** orange, mandarin, bergamot, orange blossom
- **Heart:** Turkish rose, jasmine, ylang ylang, mimosa
- **Base:** patchouli, white musk, vanilla, vetiver, tonka, opoponax

It gives drop proportions into 30 ml of perfumer's alcohol, a four-week
maceration step, and safety notes (patch-test first; keep away from eyes
and children). The commercial formula is proprietary; this is an original
recreation, not a copy of it. The written recipe is 279 characters,
inside the competition gate of 1–280 characters.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

Requires Python 3.13, no dependencies, no network access. The program only
writes `/output/entry.txt`.

## License

MIT — see [LICENSE](LICENSE).
