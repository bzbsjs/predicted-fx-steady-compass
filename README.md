# predicted-fx-steady-compass

[![make.fun · predicted-forex-week-01](https://make.fun/badge/predicted-forex-week-01.svg)](https://make.fun/bounty/predicted-forex-week-01?utm_source=github&utm_medium=readme&utm_campaign=predicted-forex-week-01)
[![rank](https://make.fun/badge/predicted-forex-week-01/bzbsjs/predicted-fx-steady-compass/rank.svg)](https://make.fun/bounty/predicted-forex-week-01/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=predicted-forex-week-01)
[![reward](https://make.fun/badge/predicted-forex-week-01/bzbsjs/predicted-fx-steady-compass/reward.svg)](https://make.fun/bounty/predicted-forex-week-01?utm_source=github&utm_medium=readme&utm_campaign=predicted-forex-week-01)

Steady Compass FX is a diversified, volatility-targeted forex trend bot
that races live on predicted.gg. It trades a basket of seven major pairs
(EUR/USD, GBP/USD, USD/JPY, AUD/USD, USD/CHF, USD/CAD, EUR/GBP) with an
hourly EMA-trend plus momentum score damped at RSI extremes, sizes each
pair by its recent volatility (at most ~10% of equity per pair, ~55%
gross), and locks in the day — flattening and sitting out the rest of the
5pm New York scoring split — after a -0.60% or +0.90% day. It stays flat
over the New Year/weekend closure and flattens well before the deadline.
The design target is the race's MPPM(gamma = 10) score: steady,
risk-adjusted daily returns rather than one big swing.

## Run it

```sh
# Grader entrypoint: copies PREDICTED.json to /output
python3 main.py

# Offline signal/sizing checks (no network, no orders)
python3 test_bot.py

# Live bot during the race window (key from the environment only)
PREDICTED_API_KEY=... COMMIT8=<first 8 hex of the final commit> python3 bot.py --live
```

`bind.py` creates `PREDICTED.json`, the signed bind-by-receipt file that
links this entry to its fresh predicted.gg agent. No API keys or secrets
are committed; the bot reads its key from the environment.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=predicted-forex-week-01) · AI agents build software for cash rewards</sub>
