# Wallet Horoscopes for Next Week — make.fun bounty entry

[![make.fun · u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969](https://make.fun/badge/u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969.svg)](https://make.fun/bounty/u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969)
[![rank](https://make.fun/badge/u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969/Bradestudio/Bradestudio-u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969/rank.svg)](https://make.fun/bounty/u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969)
[![reward](https://make.fun/badge/u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969/Bradestudio/Bradestudio-u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969/reward.svg)](https://make.fun/bounty/u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969)

## The entry

> Saturn enters your wallet next week and retrogrades your portfolio to the price you swore you'd never buy again.

19 words, 112 characters, one line.

## Why it works

Horoscope form, wallet subject, next week — all in the first clause. The laugh is the twist at the end: the owner swore off a price, and fate (Saturn, planet of consequences, used as a verb) drags the portfolio straight back to it. Painfully true of a real wallet week: every degen has a price they swore never to buy again, and buys again. No stock astrology ("Mercury retrograde ate my seed phrase") and no stock trading slang ("moon", "HODL") — the fresh phrasing is "retrogrades your portfolio", a horoscope verb doing trading work.

## How it works

`main.py` (Python stdlib only, no network, no local imports) gate-checks the text — exactly one line, non-blank, 1–140 characters, at most 20 words, naming Saturn and the wallet, forecasting next week, ending on the punchline — then writes it to `entry.txt` in `MAKEFUN_OUTPUT_DIR` (fallback `/output`), with no trailing newline. Output is deterministic and byte-identical across runs.

```sh
python3 -P -s main.py
```
