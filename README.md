# The World in One Day — Saturday, 5 December 2026

[![make.fun](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/c/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/Levi0108/news-image-20261205/rank.svg)](https://make.fun/c/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/Levi0108/news-image-20261205/reward.svg)](https://make.fun/c/news-image-20261205)

Entry for the make.fun competition [Sum up 5 December's world news in one image](https://make.fun/c/news-image-20261205).

## The image

A newspaper front page summing up Saturday 5 December 2026:

- **Lead story, Strait of Hormuz:** a US F-16 crashes near the strait and its pilot is rescued. Iran says three tankers hit mines, a claim that is not verified. Two more tankers catch fire off the UAE.
- **Pakistan, Balochistan:** militants storm the Barrick copper-gold camp at Reko Diq, killing 5; about two dozen workers, including foreigners, are still held hostage.
- **China, Fujian:** a truck fire in a highway tunnel kills 26, most of them from smoke, state media say.
- **Ukraine, Kyiv:** Russian strikes hit the capital and nearby Kaniv, killing 4.
- **The Gambia:** voters drop marbles into drums in a seven-candidate presidential race; President Barrow seeks a third term, with results expected on Sunday.
- **Also on 5 December:** US employers cut 6,000 jobs in November and the S&P 500 falls 1.47%; the UN says this El Nino is the strongest on record; floods hit Gaza tent camps.

Sources: AP, Reuters, AFP, Al Jazeera, CNN. Wording follows what was reported that day: the Hormuz mine strikes are attributed to Iran's claim, and the tunnel toll to state media.

## How it is built

`draw.py` draws `entry.png` (1024x1024, deterministic, no network) with Python's Pillow and DejaVu fonts. `main.ts` (Node 22, standard library only) copies `entry.png` to `/output/entry.png` and checks it is a whole PNG within the 1 MiB and 1024x1024 limits.

Run it locally:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

Running it twice writes identical bytes.
