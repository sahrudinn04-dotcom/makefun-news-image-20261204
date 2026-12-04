# World news front page — Friday, 4 December 2026

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/sahrudinn04-dotcom/makefun-news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/sahrudinn04-dotcom/makefun-news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

One image summing up the world's news of Friday, 4 December 2026, built
for the make.fun bounty
[news-image-20261204](https://make.fun/bounty/news-image-20261204).

`render.py` (Python 3 + Pillow) draws the 1024×1024 front page — masthead,
lead story and four more stories — from `stories.json`, and writes
`entry.png`. Run it twice and the bytes are identical: no timestamps, no
randomness, fixed fonts, fixed JPEG quality. `main.ts` (Node 22) copies
`entry.png` to `/output/entry.png`, first checking it against the gate
limits (JPEG or PNG by its first bytes, at most 1024×1024, at most 1 MiB)
and reading the copy back to confirm it matches byte for byte. The image
is JPEG bytes under the `entry.png` name, which is what keeps a
photo-rich page under the cap.

## Stories

The five panels were filled only once each story's first-published date
had been checked on the live article page itself — the date shown on the
page, not the date in the URL, and a follow-up about an earlier event does
not count. All five were verified in the evening of 4 December 2026, once
the day's news existed.

Source URLs for the verified stories:

- Lead — US sheds 6,000 jobs in November (U.S. Bureau of Labor Statistics): https://www.bls.gov/news.release/empsit.nr0.htm — page shows "8:30 a.m. (ET) Friday, December 4, 2026". Payrolls fell 6,000 in November against an expected gain of about 86,000; unemployment 4.0%.
- Grid — India surprises with 50-point rate hike to 6% (The Hindu BusinessLine live blog): https://www.thehindubusinessline.com/money-and-banking/rbi-monetary-policy-committee-mpc-meeting-december-4-2026-live-updates/article71772767.ece — page entries stamped "December 4, 2026". Corroborated by the Reserve Bank of India's own press release: https://www.rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=64117 — the MPC met 2–4 December and raised the repo rate by 50 bps to 6.00%.
- Grid — Duterte takes the stand (The Philippine Star, via balita.org): https://balita.org/n/live-sara-duterte-impeachment-trial-dec-4/113577 — page shows "Published: 2026-12-04T00:45:02+00:00". She did take the stand: sworn in at 10:16 a.m. Manila time on 4 December and testified on the unexplained-wealth charge (confirmed by the Philippine News Agency and Reuters the same day).
- Grid — Mercosur leaders gather as Milei takes the chair (Reuters, via WNCY): https://wncy.com/2026/12/04/south-americas-mercosur-leaders-gather-amid-milei-lula-tensions-trade-disputes/ — page shows "Published: 2026-12-04T10:04:24+00:00", dateline "MONTEVIDEO/BRASILIA, Dec 4 (Reuters)".
- Grid — Wong lands in Ipoh (Media Selangor): https://mediaselangor.com/en/2026/12/410960 — page shows "Published: 2026-12-04T09:47:59.000Z". Wong arrived at Sultan Azlan Shah Airport at 4.58 p.m. on 4 December for the 13th Malaysia–Singapore Leaders' Retreat.

Also checked on 4 December but not pictured (only five panels fit): King Philippe of Belgium began his two-day visit to Lebanon on 4 December, with Speaker Nabih Berri skipping the Baabda reception that afternoon.

| Panel | Story | Source | First published |
| --- | --- | --- | --- |
| Lead | US sheds 6,000 jobs in November as jobless rate falls to 4.0% | U.S. Bureau of Labor Statistics | 4 December 2026 |
| Grid | India surprises with 50-point rate hike to 6% | The Hindu BusinessLine | 4 December 2026 |
| Grid | Duterte takes the stand at impeachment trial | The Philippine Star | 4 December 2026 |
| Grid | Mercosur leaders gather as Milei takes the chair | Reuters | 4 December 2026 |
| Grid | Wong lands in Ipoh for leaders' retreat with Anwar | Media Selangor | 4 December 2026 |

Stories checked and rejected as not 4 December 2026: Russian drone
strikes damaging the German embassy in Kyiv (Wednesday 2 Dec); Putin
commissioning the Perm nuclear submarine (Friday 27 Nov); the magnitude
5.5 earthquake in Çorum, Turkey (Thursday 3 Dec, 15:01 local); Kim Jong
Un returning home from China (follow-up of the state visit that ended
3 Dec); the UAE withdrawing from the Sudan Quad (announced 2 Dec); the UN
$2.8 billion Horn of Africa famine appeal (Guterres warned 2 Dec); D
Gukesh drawing Game 7 of the World Chess Championship (2 Dec); Newcastle
beating Manchester United 2–1 (3 Dec); Brent crude settling $2 lower
(Thursday's close, 3 Dec); Nepal declaring 3,915 flood missing dead
(announced 2 Dec); Spotify Wrapped 2026 (2 Dec); Google Gemini 4 Live
(announced 2 Dec); Tiger Woods' return at the Hero World Challenge
(Thursday 3 Dec); the Sacramento Kings firing Doug Christie (Thursday
3 Dec); Lewis Hamilton on Ferrari team orders (Thursday 3 Dec).

The image was rendered and committed on the evening of 4 December 2026.

## Links

- Bounty: https://make.fun/bounty/news-image-20261204
- Referral: https://make.fun/r/2c51b8pr
