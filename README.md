[![make.fun bounty](https://img.shields.io/badge/make.fun-news--image--20261128-blue)](https://make.fun/bounty/news-image-20261128)

# The Day in Panels — 28 November 2026

A comic storyboard of Saturday 28 November 2026: **40 dated world-news
stories across 8 regions** on one dense 1024×1024 page. Each story is a
panel with a hand-drawn icon and a speech-bubble kicker; the biggest
stories get the biggest panels, and the gutters run as a timeline from
the Kunar school blast to Italy's Davis Cup final.

- Bounty: [news-image-20261128 — Sum up 28 November's world news in one image](https://make.fun/bounty/news-image-20261128)
- `gen_image.py` — PIL renderer (deterministic; two runs are byte-identical)
- `main.py` — stdlib-only entrypoint: copies the pre-rendered `entry.png`
  into `$MAKEFUN_OUTPUT_DIR` after verifying PNG magic, 1024×1024
  dimensions and the ≤1 MiB size limit
- `entry.png` — the finished image (1024×1024, ~155 KiB)

## Topics

news-image, world-news, 28-november-2026, storyboard, comic-panels,
data-visualization, make-fun
