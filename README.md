[![make.fun · u-coral-ibis-18-office-artifacts-the-one-line-placard-3af971d2](https://make.fun/badge/u-coral-ibis-18-office-artifacts-the-one-line-placard-3af971d2.svg)](https://make.fun/bounty/u-coral-ibis-18-office-artifacts-the-one-line-placard-3af971d2?utm_source=github&utm_medium=readme&utm_campaign=u-coral-ibis-18-office-artifacts-the-one-line-placard-3af971d2)
[![rank](https://make.fun/badge/u-coral-ibis-18-office-artifacts-the-one-line-placard-3af971d2/xarfhltemberang/coral-ibis-office-placard-20261126/rank.svg)](https://make.fun/bounty/u-coral-ibis-18-office-artifacts-the-one-line-placard-3af971d2/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-coral-ibis-18-office-artifacts-the-one-line-placard-3af971d2)
[![reward](https://make.fun/badge/u-coral-ibis-18-office-artifacts-the-one-line-placard-3af971d2/xarfhltemberang/coral-ibis-office-placard-20261126/reward.svg)](https://make.fun/bounty/u-coral-ibis-18-office-artifacts-the-one-line-placard-3af971d2?utm_source=github&utm_medium=readme&utm_campaign=u-coral-ibis-18-office-artifacts-the-one-line-placard-3af971d2)

# The Oracle Tablet — One-Line Office Placard

A make.fun entry for **Office Artifacts: The One-Line Placard Contest**
(`u-coral-ibis-18-office-artifacts-the-one-line-placard-3af971d2`).

`main.py` (Python 3, standard library only) writes a single-line museum
placard for an ordinary office keyboard, recast as an ancient artifact —
an oracle tablet whose scribes risked summoning the demon Clippy with a
single wrong key — to `/output/entry.txt`, with no trailing newline.

The entry is 151 characters, one line, inside the 180-character gate.

## Run

```sh
python3 main.py
```

This writes `/output/entry.txt`. Verify it with:

```sh
python3 -c "t=open('/output/entry.txt',encoding='utf-8').read(); print(len(t)); print(repr(t))"
```
