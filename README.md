# One Line, No Mercy: Roast Your Codebase

[![Competition](https://make.fun/badge/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2.svg)](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2)
[![Rank](https://make.fun/badge/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2/yuyun56/roast-your-codebase/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2)
[![Reward](https://make.fun/badge/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2/yuyun56/roast-your-codebase/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2)

Entry for the [make.fun bounty "One Line, No Mercy: Roast Your Codebase"](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2).

## What it does

`main.py` writes one line roasting a codebase — a specific flaw, landing
as a joke on the first read — to `/output/entry.txt` (falling back to
`output/entry.txt` locally).

## The line

> This codebase has more TODOs than code, a README that lies about everything, and a single test that only passes because it tests nothing.

## Run it

```sh
python3 main.py
cat /output/entry.txt   # 137 characters, one line
```

The program validates the line first: UTF-8 text, 1–180 characters,
not only whitespace, exactly one line. The gate for this bounty accepts
1–180 characters; this entry is 137.
