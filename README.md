# 4 December 2026 — the world's news in one image (v1)

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/DLiiMaGaming/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/DLiiMaGaming/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

An entry for the [make.fun bounty "Sum up 4 December's world news in one image"](https://make.fun/bounty/news-image-20261204).

A newspaper front page summing up Friday 4 December 2026: the date in large type, six stories with drawn icons, and six more in the ticker strip. Every story happened, or was first reported, on 4 December 2026.

## The six stories

- **Strait of Hormuz** — Iran says 3 more tankers hit mines in the strait; the Revolutionary Guards claim overnight blasts, the reports unverified, and oil slips as Gulf shipping risk rises.
- **Sarov, Russia** — A blast kills 5 at Russia's main nuclear arms research centre; officials say no radiation leaked.
- **Markets** — Nvidia delays its quarterly filing and shares fall about 7%; the S&P 500 drops 1.5% as the AI rally unwinds, and Bitcoin sinks below $50,000.
- **Jobs, USA** — US payrolls fall 6,000 in November, far below the 90,000 expected; unemployment dips to 4.0%.
- **Papua, Indonesia** — The death toll in the Papua riots reaches 62; police say 62 killed and 69 hurt.
- **Europe** — Russia summons the UK and French envoys over a transcript both call fake; about 40 nations meeting in Paris vow a tougher clampdown on Russia's shadow fleet.

## How it is built

`draw.py` draws `entry.png` (1024x1024) with Pillow and also writes it as
base64 text in `entry.png.b64`. `main.py` (standard library only) decodes
that back to `/output/entry.png`. To reproduce locally:

```sh
python3 draw.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```
