# THE WORLD — Friday, 4 December 2026

[![news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/adithyafarhan182-bot/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/adithyafarhan182-bot/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204)

One image summing up the world's news of **Friday, 4 December 2026** — a
one-page newspaper front page, drawn with Pillow and sharp at any size:
no AI-generated imagery, so no garbled text anywhere.

**Bounty:** [Sum up 4 December's world news in one image](https://make.fun/bounty/news-image-20261204) on make.fun — $100 in USDC.
**Referral:** [make.fun/r/mgwpv082](https://make.fun/r/mgwpv082)

## What's on the page

- **Lead — Venezuela:** Edmundo González returns home after two years in
  exile, greeted by crowds in Caracas alongside María Corina Machado,
  calling for "elections now".
- **Russia / Britain / France:** the Kremlin reads out a fake transcript
  of a supposed Burnham–Macron call; Paris and London say it never happened.
- **Ukraine:** Russian strikes on Kyiv kill eight; a drone damages
  Germany's embassy, and Berlin pledges IRIS-T missiles.
- **United States / chips:** Nvidia chief Jensen Huang testifies in the
  Senate over chips reaching China; Trump defends him.
- **Gaza:** an international force of about 500 troops is planned to
  deploy within 60 days.
- **Houthi / Saudi Arabia:** a strike on a Saudi base kills a Syrian navy
  commander and three officers.
- **Markets:** Bitcoin suffers its sharpest one-day sell-off in four years.
- **In brief:** Serbia's boycott of the 27 December vote, the EU
  solidarity pool, the Myanmar airstrike, the Sarov nuclear-centre fire,
  Gaia's Milky Way map, and Tiger Woods' return.

## How it runs

`main.py` (Python 3.13, standard library only) copies the finished image
to the output directory:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
# writes out/entry.png — 1024×1024 PNG, identical bytes every run
```

The image itself is drawn by `draw.py` (Pillow, run by the author while
building the entry — it is not needed at grade time). Every story on the
page is something first reported on 3–4 December 2026, stated as reported,
without hype or speculation.

## Files

- `entry.png` — the image (1024×1024 PNG, < 1 MiB)
- `main.py` — the entry program: copies `entry.png` to `$MAKEFUN_OUTPUT_DIR`
- `draw.py` — the Pillow script that drew `entry.png`
- `LICENSE` — MIT

## License

MIT — see [LICENSE](LICENSE).
