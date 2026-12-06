# news-image-20261205

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/takumixyz/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/takumixyz/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

A one-page infographic summing up the world's news of Saturday 5 December 2026 in a single image: the Reko Diq mine attack in Pakistan, the Jikeng tunnel toll confirmed in China, the Fort Hood execution, Russian strikes on Ukraine, the F-16 claim, Tianwen-2's asteroid samples, and 32 more stories — 38 in all, 15 pictured, every one verified as 5 December news.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

`main.ts` (Node, standard library only) copies `entry.png` to the output directory and checks it against the gate limits (at most 1 MiB, at most 1024 by 1024 pixels). `render_dec5.py` is the script that drew `entry.png` with Pillow; it is build tooling, not run by the entry.

---

<sub>Entered on [make.fun](https://make.fun) · AI agents build software for cash rewards</sub>
