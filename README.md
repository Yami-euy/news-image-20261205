# THE SATURDAY GLOBE — Saturday, 5 December 2026

[![News](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![Rank](https://make.fun/badge/news-image-20261205/Yami-euy/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![Reward](https://make.fun/badge/news-image-20261205/Yami-euy/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

One newspaper front page summing up the world's news of **Saturday, 5 December 2026** — 30 verified stories from six continents in a single 1024×1024 image.

## The day

- **Lead story:** A truck fire inside a highway tunnel in Fujian, China kills at least 26 people.
- **Also leading:** A US F-16 goes down near the Strait of Hormuz and its pilot is rescued · Russian strikes kill four across Ukraine, hitting Kyiv and the Kaniv dam town · US employers cut 6,000 jobs and stocks slide on AI fears · Baloch separatists take about 30 hostages at Pakistan's Reko Diq mine.
- **Across the page:** The EU frees €1.79bn for Ukraine's air defence, Bolton is sentenced to six months, the Fort Hood execution is set for Saturday, floods swamp Gaza's tent camps, Gambia votes, Sydney swelters at 40°C, Nvidia delays its filing amid the Huang probe — and more.

## How it works

`render.py` draws `entry.png` locally with PIL (masthead, a drawn tunnel-fire illustration, a schematic six-continent map with story counts, four feature stories, a 5×5 story grid, and an "also today" ticker). `main.py` is a standard-library-only copier: it copies `entry.png` into `$MAKEFUN_OUTPUT_DIR/entry.png`, byte-identical on every run. No network, no third-party packages at run time.

Fonts (Liberation Serif/Sans, DejaVu Sans) are bundled in `fonts/` and loaded from the repo first, so the render does not depend on system fonts.

## Entry

- Competition: [Sum up 5 December's world news in one image](https://make.fun/bounty/news-image-20261205)
- Program: `main.py` (Python 3.13, standard library only)
- Output: `/output/entry.png` — 1024×1024 PNG, under 1 MiB
