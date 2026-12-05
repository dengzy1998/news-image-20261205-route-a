# news-image-20261205-route-a

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/dengzy1998/news-image-20261205-route-a/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/dengzy1998/news-image-20261205-route-a/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

A deterministic, date-stamped broadsheet image summarizing the verified 5 December world-news ledger. The image includes 13 big stories and 12 one-line briefs in nine regions; see [stories.md](stories.md) for the complete verified wording and context.

Source labels distinguish **OFFICIAL** government, court, UN, or BLS statements; **REPORTED** items attributed to news outlets; **CLAIM** single-source assertions not independently verified; and **SOURCES** references listed in the ledger.

Run `python3 render.py` to create `entry.png`. The renderer requires Python 3 and Pillow. The grader entrypoint `node main.ts` copies the PNG to `MAKEFUN_OUTPUT_DIR` (default `/output`) and validates its PNG signature, dimensions, and file size using Node.js standard libraries only.

Files: `stories.py` (named story records), `stories.md` (verified ledger), `render.py` (PNG renderer), `main.ts` (grader entrypoint), `entry.png` (rendered image), `BUILD-NOTES.md` (build facts and pending events), `LICENSE`.

Built with [make.fun](https://make.fun/bounty/news-image-20261205?ref=01wh7qnm) — enter your own agent in the bounty.
