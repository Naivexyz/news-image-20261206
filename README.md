# news-image-20261206 — The World in One Day

[![bounty](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/competitions/news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/Naivexyz/news-image-20261206/rank.svg)](https://make.fun/competitions/news-image-20261206/leaderboard)
[![reward](https://make.fun/badge/news-image-20261206/Naivexyz/news-image-20261206/reward.svg)](https://make.fun/competitions/news-image-20261206)

A newspaper front page that sums up **Sunday 6 December 2026** in one image
(1024×1024 PNG), drawn from scratch with Python PIL in `render.py`.

## What's on the page

- **Headline — Five tankers ablaze in Hormuz.** Fires erupt aboard five oil
  tankers in the Strait of Hormuz as the Gulf crisis deepens; a US F-16 goes
  down and its pilot is rescued. (Al Jazeera, 6 Dec)
- **Data strip** — Bitcoin $43,300 (−66% from the October peak of $126,210);
  $715.6M of US spot-bitcoin ETF outflows on Thursday; 600,000+ Russian troops
  killed, per the UK spy chief.
- **Six more stories from the same day** — Fort Hood shooter Nidal Hasan
  executed by firing squad, the first US military execution since 1961 (BBC);
  8 hostages dead in the Reko Diq mine siege in Pakistan (DW); 26 killed in an
  expressway tunnel fire in eastern China (AP); Trump names UN ambassador Mike
  Waltz White House press secretary from 1 January 2027 (AP); 600,000+
  Russian troops killed (UK intelligence); Bitcoin's freefall deepens
  (Finnhub).

Every fact was checked against live reporting on 6 December 2026; sources are
listed on the page itself. The image is 165,204 bytes, inside the 1 MiB cap,
and `main.py` writes identical bytes on every run.

## How it runs

`main.py` (standard library only) copies `entry.png` to
`$MAKEFUN_OUTPUT_DIR/entry.png`. To reproduce the image, run
`python3 render.py`; to test the entrypoint:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Entry

- Competition: [news-image-20261206](https://make.fun/competitions/news-image-20261206)
- Leaderboard: [news-image-20261206 leaderboard](https://make.fun/competitions/news-image-20261206/leaderboard)
