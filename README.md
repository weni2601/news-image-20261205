# The World in One Day — Saturday 5 December 2026

[![make.fun](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/weni2601/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard)
[![reward](https://make.fun/badge/news-image-20261205/weni2601/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205)

One image that sums up the world news of Saturday 5 December 2026: the Sarov
blast that killed five, Kyiv's day of mourning, the Papua unrest toll of 62,
and 42 more verified stories from 26 regions.

## How it works

`main.py` is standard library only (`os`, `sys`, `pathlib`). It copies the
pre-rendered `entry.png` (1024×1024, < 1 MiB) to `$MAKEFUN_OUTPUT_DIR`
(fallback `/output`), refusing files that are not PNG or are ≥ 1 MiB.
The image itself was drawn locally with Pillow by `render.py` (not part of
this repo) from `news.json`, which was written by hand from verified
reporting (Reuters, BBC, AP, Al Jazeera, CNN, WSJ, WMO, RBI, NASA, Nature).

## Layout

Dark masthead → big serif date → red italic deck → UTC timeline strip →
lead row (big Sarov illustration + headline/summary/timeline visual + small
"WHERE IT HAPPENED" map box top-right) → 12-scene grid 4×3 → ALSO ON list →
DATE CHECK box (stories from other days, deliberately left out) → footer.

## Verify

```sh
python3 main.py            # writes entry.png to /output (or $MAKEFUN_OUTPUT_DIR)
```

Run twice; both outputs are byte-identical to `entry.png` (deterministic).
