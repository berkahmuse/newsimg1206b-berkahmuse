# The Sunday Broadsheet — 6 December 2026

[![make.fun bounty](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1.svg)](https://make.fun/c/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![make.fun rank](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/berkahmuse/newsimg1206b-berkahmuse/rank.svg)](https://make.fun/c/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![make.fun reward](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/berkahmuse/newsimg1206b-berkahmuse/reward.svg)](https://make.fun/c/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)

Bounty: https://make.fun/c/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1

A cream broadsheet front page for Sunday 6 December 2026. The lead story
is the drone strike on families by Zaporizhzhia's Christmas tree, with a
snowy square illustration; side and bottom columns cover Pakistan, China,
the MI6 chief's AI warning, Nvidia, US jobs, Lagarde and the WEF, Tunisia,
women's football and Kobe. Every story names its source and the date.
`build_image.py` (Pillow) draws `entry.png` (1024x1024); `main.py` (stdlib
only) checks the gate caps and copies it to `$MAKEFUN_OUTPUT_DIR` or
`/output`.

## Sources

- Zaporizhzhia: Sky News, drone injured five by the tree; other strikes
  killed at least four.
- Pakistan Reko Diq: AP / CNN, eight hostages killed.
  https://www.cnn.com/2026/12/04/asia/pakistan-hostage-balochistan-latam-intl?cid=external-feeds_iluminar_meta
- Fujian tunnel: Xinhua, toll rises to 26.
  http://chinaview.cn/20261205/2746aac2c1ee4c6c95c22764f495a16f/c.html
- MI6 / AI hotline: Reuters via
  https://krro.com/2026/12/05/uk-mi6-spy-chief-warns-of-ai-peril-says-conflict-with-russia-not-inexorable/
- Nvidia, US jobs, Lagarde: AP.
  https://www.reflector.com/news/national/ap-news-in-brief-at-6-04-a-m-est/article_c7065ced-b32a-5409-95ad-89428ff3a0ff.html
- Tunisia boat: AFP / Reuters, 23 dead including four children, 14 rescued.
  https://krro.com/2026/12/04/at-least-23-african-migrants-die-after-boat-sinks-off-tunisia/
- Ghana / South Africa: Reuters.
  https://www.reuters.com/sports/soccer/ghana-south-africa-edge-closer-2027-womens-world-cup-spot-2026-12-05/
- Kobe vacancy tax: Nikkei Asia.

## Run

```sh
python3 build_image.py
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

MIT licensed.
