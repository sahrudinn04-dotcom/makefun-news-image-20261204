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

The five panels are filled only once each story's first-published date
has been checked on the live article page itself — the date shown on the
page, not the date in the URL, and a follow-up about an earlier event does
not count. The build began at about 02:30 UTC on 4 December, when the day
had barely started, so most of the day's news does not exist yet: the
panels below were verified in the morning where possible and the rest are
filled in the evening, once 4 December's own news exists.

Source URLs for the verified stories:

- Grid — Sara Duterte takes the stand (The Philippine Star, via balita.org): https://balita.org/n/live-sara-duterte-impeachment-trial-dec-4/113577 — page shows "Published: 2026-12-04T00:45:02+00:00". The Senate impeachment court resumes on Friday 4 December with Duterte expected to take the witness stand at 10 a.m. Manila time; the evening builder must confirm she actually testified and adjust the panel if she did not.

| Panel | Story | Source | First published |
| --- | --- | --- | --- |
| Lead | Story 1 — to be verified | To be verified | — |
| Grid | Duterte takes the stand at impeachment trial | The Philippine Star | 4 December 2026 |
| Grid | Story 3 — to be verified | To be verified | — |
| Grid | Story 4 — to be verified | To be verified | — |
| Grid | Story 5 — to be verified | To be verified | — |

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

Promising for the evening of 4 December: the Reserve Bank of India rate
decision (announced 10:00 IST, outcome not yet known in the morning);
the US November jobs report (released 13:30 UTC); the Mercosur summit in
Montevideo; King Philippe's visit to Lebanon; Singapore PM Lawrence Wong's
visit to Ipoh (4–5 Dec); the EU Justice and Home Affairs Council.

## Links

- Bounty: https://make.fun/bounty/news-image-20261204
- Referral: https://make.fun/r/2c51b8pr
