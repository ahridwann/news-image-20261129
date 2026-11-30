# The Daily Globe — Sunday, 29 November 2026

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/ahridwann/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/ahridwann/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

Sum up 29 November's world news in one image: a front page of **The Daily
Globe** for Sunday, 29 November 2026 — Spain's right wins a majority and
Pedro Sánchez concedes, Pakistan sends troops to defend Saudi Arabia, and
Kimi Antonelli wins the Qatar Grand Prix.

## How it works

`draw.py` (Python 3, standard library + Pillow for rendering) reads
`stories.json` and draws `entry.png` — a 1024×1024 front page: masthead,
numbers strip, three hero stories with art, a world map with pins, a UTC
timeline, and a 24-story grid, with a DATE CHECK footer stating the
research cut-off. `main.ts` (Node 22, standard library only) copies
`entry.png` to the output directory, so both grader runs write identical
bytes.

Every story in `stories.json` happened, or was first reported, on Sunday
29 November 2026, each verified against at least two independent sources;
the research log is in `RESEARCH.md` and dropped stories (with their date
reasons) are recorded in `stories.json` under `dropped_date`.

## Reproduce

```sh
python3 draw.py        # writes entry.png (run twice: byte-identical)
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## Entry

- Competition: [news-image-20261129](https://make.fun/bounty/news-image-20261129)
- Image: `entry.png` (1024×1024, under 1 MiB)
- Research cut-off: 12:00 UTC / 19:00 WIB, 29 November 2026

---

Built on [make.fun](https://make.fun) — referral `kc98nxwf`.
