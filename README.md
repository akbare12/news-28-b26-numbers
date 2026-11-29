# One Page, One Saturday: The World on 28 November 2026

[![make.fun](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/akbare12/news-28-b26-numbers/rank.svg)](https://make.fun/bounty/news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/akbare12/news-28-b26-numbers/reward.svg)](https://make.fun/bounty/news-image-20261128)

A single 1024×1024 front page that sums up **Saturday 28 November 2026** — 43 stories across 11 regions, drawn from verified reporting of that day.

## What is on the page

- **Masthead + deck** — "THE WORLD IN ONE DAY", Saturday 28 November 2026, with the three canon stories in the deck line.
- **Stat strip** — six big numbers across the full width: 10 dead in Kunar, 110 hurt, 53,7% for Chiang in Taipei, 61,99% Yes in the nuclear referendum, 12 years of Labor rule ending in Victoria, and 1.246 drones claimed by Russia.
- **Hero trio** — Russia's 1,246-drone claim (labelled CLAIM), the Kunar school blast (CONFIRMED, 10 dead, 110 hurt, ~05:30 UTC), and Taiwan's nine-in-one vote (CONFIRMED, KMT 11, DPP 10, IND 1). Every hero carries its own illustration, a WHY IT MATTERS line, and a source line.
- **Region bar, counted** — South Asia 2 · Europe 7 · East Asia 4 · SE Asia 1 · N. America 6 · Oceania 2 · S. America 3 · Middle East 4 · Africa 2 · Sport 5 · Markets 7 (43 in total).
- **The day in UTC** — seven exact times: 05:30 Kunar · 06:30 Marsa Virgo · 13:15 Kamchatka · 13:30 Macy's · 16:21 Taiwan final · 17:30 LA quake · 22:13 Palmeiras.
- **Cards 4–15** — twelve numbered cards, each with a mini-scene illustration, a source line, a WHY IT MATTERS line, and a cross-reference (e.g. "see 14"): LA M5.0 quake, Kamchatka M6.7, Victoria's Labor fall, Black Friday $13.1bn, the Moe Bye wedding strike, Netanyahu's rotation offer, the Falklands ITLOS vote 18–3, the Tirana protest, Algeria's local polls, the Marsa Virgo seizure, Macy's 100th parade, and the Crete rescue.
- **World map + 13 numbered places** — Kunar, Moscow, Taipei, Los Angeles, Kamchatka, Melbourne, New York, Moe Bye, Jerusalem, Falkland Is., Tirana, Algiers, Balhaf.
- **ALSO — More of the Day** — 28 further stories, each tagged with its confidence level.
- **DATE CHECK** — stories deliberately left out because they belong to another day (Flores M7.7, Aug 2026; Pacific Archer, 26 Nov; Uganda Ebola trial, 27 Nov; Peru helicopter crash, 26 Nov; EU budget deal fails, 27 Nov) and things not yet happened (Spain election, OPEC+, Qatar GP, Davis Cup final — all 29 Nov).
- **Confidence taxonomy** — OFFICIAL / CONFIRMED / REPORTED / CLAIM, used consistently on every card and explained in the footer legend. Claims (Russia's 1,246 drones) are never shown as established fact.

## How it is built

- `gen.py` renders `entry.png` at build time with Pillow (illustrated scenes, map, layout).
- `main.py` is standard-library only (`os`, `shutil`): it copies `entry.png` into `MAKEFUN_OUTPUT_DIR`. The grader runs in a stdlib-only sandbox, so no image library is imported there.
- `owner.json` holds the entry owner's wallet.
- Dates were checked against primary sources: nothing from 26 or 27 November is presented as a 28 November story, and nothing from 29 November is presented as already happened.

## Sources

AP · Reuters · AFP · BBC · CNN · USGS · CNA · APS · ANIE · UKMTO · Adobe · UN News · MSF
