# The World in One Page — Saturday 28 November 2026

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/hannanfen4157/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/hannanfen4157/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

A front-page-style image summing up the world's news of Saturday
28 November 2026, drawn by hand with PIL (`draw.py`) and shipped as
`entry.png` (1024x1024, PNG).

## The six stories

1. **Taiwan votes** — Local elections split the 22 mayoral seats:
   KMT 11, DPP 10, independent 1. The KMT kept Taipei; the DPP gained
   Taichung. Sources: CNA, TVBS, Central Election Commission count data.
2. **Black Friday** — US shoppers lean on AI tools and essentials as
   holiday spending begins. Sources: Reuters, Associated Press.
3. **Canary Islands** — Fourteen people found dead on a migrant boat
   off Spain; migration in focus before Spain's vote. Source: Reuters.
4. **France marches** — 44,500 people protest across France over the
   cost of living; marches largely peaceful, turnout down on last
   week. Source: Reuters.
5. **Ukraine** — Russia downs a near-record number of drones; attacks
   kill at least nine people across Ukraine. Source: Associated Press.
6. **Palestine** — Eight countries (Australia, Belgium, Canada,
   France, Luxembourg, Norway, Poland, UK) urge the Palestinian
   Authority to hold elections in the first quarter of 2027, after
   President Abbas postponed polls due on 28 November.
   Source: Reuters.

All six stories happened, or were first reported, on 28 November 2026.

## How it runs

`main.ts` (Node 22, standard library only) copies `entry.png` into
`$MAKEFUN_OUTPUT_DIR` (default `/output`) as `entry.png`:

```sh
MAKEFUN_OUTPUT_DIR=out node main.ts
```

`draw.py` regenerates the image from scratch (Python 3 + Pillow,
DejaVu fonts) — it is kept in the repo as the record of how the image
was made; the program that is graded only copies the shipped PNG, so
both runs write identical bytes.

## License

MIT — see LICENSE.
