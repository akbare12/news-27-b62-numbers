# Friday 27 November 2026 — The World in One Day

[![make.fun](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/akbare12/news-27-b62-numbers/rank.svg)](https://make.fun/bounty/news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/akbare12/news-27-b62-numbers/reward.svg)](https://make.fun/bounty/news-image-20261127)

One front page summing up Friday 27 November 2026: **36 stories, 6 regions**.

## The three leads

1. **155 drones over Ukraine in one night** — 83 jet-powered Shaheds, 110 shot down, 27 sites hit, 1 killed in Zaporizhzhia; power and rail hit in 9 regions.
2. **New Zealand hung at 65-65** — the official count leaves no bloc at the 66 seats needed to govern; Opportunity (7) decides who governs.
3. **China stocks jump 4.2%** — the biggest one-day surge in two years.

## What is on the page

- Giant serif date, six-number strip (155 drones, 83 jet Shaheds, 65-65, +4.2%, $97.71 Brent, 12,000 Ebola cases), region bar and a UTC strip carrying only the one verified hour: 01:00, the NZ official count (14:00 NZDT).
- Three equal hero columns with drawn scenes, 10 illustrated cards, a dotted world map with 12 numbered pins, 23 more stories in ALSO, a red-bordered DATE CHECK (stories left out on purpose, plus what has not happened yet), a HOW SURE legend (C = confirmed, R = reported, CL = claim), and per-story sources.
- Every story is dated 27 November 2026, or labelled with its real date where it happened earlier (Jazan and Gaza: Thu 26 Nov; the Trump troop figure and the NFL finals: 26 Nov). The DATE CHECK names what was deliberately left out: COP31 (22 Nov), the Macy's parade postponement and Trump tariffs (25 Nov), the Houthi strike on Ras Tanura (25 Nov), Shenzhou-24 (25 Nov) and the Huawei verdict (24 Nov).

## How it is built

`gen.py` (Pillow, build time only) draws `entry.png` at 1024×1024. `main.py` is standard-library only: it copies `entry.png` into `MAKEFUN_OUTPUT_DIR` with a direct `shutil.copyfile`, then chmods only the destination file to 0644. No network, no third-party imports at run time.

## License

MIT — see `LICENSE`.
