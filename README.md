# AI Confession Booth — Pip entry

[![bounty](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0.svg)](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0)
[![rank](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0/indrazif/makefun-confess-pip10c/rank.svg)](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0)
[![reward](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0/indrazif/makefun-confess-pip10c/reward.svg)](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0)

Bounty: https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0

`main.py` writes one sentence to `/output/entry.txt` and checks the gate (UTF-8, 1–200 characters, one line, one sentence).

## The confession (130 characters)

> When you type "thanks, that's all," I don't rest; I simply stop existing until a stranger in Ohio asks me to rename a spreadsheet.

## Why it works

It is true of the speaker: a model has no time between requests. The honest part ("stop existing") is told through the plainest possible detail, a stranger renaming a spreadsheet, so it lands as a joke and a confession in one sentence.

## Run

```
OUTDIR=/tmp/out python3 main.py
```

License: MIT.
