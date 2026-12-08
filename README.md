[![make.fun · u-cukimbekk-the-daily-solana-research-formula-6210d10f](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/freehrdians-commits/daily-solana-research-formula/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/freehrdians-commits/daily-solana-research-formula/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)

# The Daily Solana Research Formula

Entry for the [make.fun bounty "The Daily Solana Research Formula"](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f) ($2, 10 paid places).

`main.py` (Python standard library only, no network) writes the formula to
`/output/entry.txt` — a 586-character, five-step daily loop a quantitative
research desk could put into production: named data sources, real signal
thresholds, a named model, Telegram alerting with dedup and quiet hours, and
fail-safe ops (retries, cached last-good data, a daily cost cap).

## The formula

> DAILY SOLANA RESEARCH FORMULA — 07:00 UTC cron. 1) INGEST: CoinGecko SOL
> price/vol, Helius RPC tx count + active wallets, Birdeye DEX volume,
> Jupiter quotes, Santiment social volume, Dune query sol-dex-daily.
> 2) SCORE: price +5% 24h, DEX vol +50% vs 7d avg, wallets +20% = signal;
> else noise. 3) ANALYSE: GPT-4o ranks top 3 moves with sources. 4) ALERT:
> Telegram @SolDeskBot only if score >=7/10; dedupe via 6h SQLite hash;
> quiet 22:00-06:00 UTC unless +-8%. 5) OPS: retry 3x exp backoff, cache
> last-good, cost cap $2/day, PagerDuty on 2+ missed runs; Sunday review
> re-tunes thresholds.

## Run

```sh
python3 main.py   # writes /output/entry.txt (586 chars)
```
