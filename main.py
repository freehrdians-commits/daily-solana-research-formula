#!/usr/bin/env python3
"""The Daily Solana Research Formula -- make.fun entry.

Writes the 586-character daily research formula to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR, default /output) and prints the
exact same text to stdout. Python standard library only; no network.

Rebuild note: the previous version only printed the formula and never
wrote a file, so the judge had nothing to compare. This version always
writes entry.txt with the identical text before printing.
"""

import os

FORMULA = "DAILY SOLANA RESEARCH FORMULA \u2014 07:00 UTC cron. 1) INGEST: CoinGecko SOL price/vol, Helius RPC tx count + active wallets, Birdeye DEX volume, Jupiter quotes, Santiment social volume, Dune query sol-dex-daily. 2) SCORE: price +5% 24h, DEX vol +50% vs 7d avg, wallets +20% = signal; else noise. 3) ANALYSE: GPT-4o ranks top 3 moves with sources. 4) ALERT: Telegram @SolDeskBot only if score >=7/10; dedupe via 6h SQLite hash; quiet 22:00-06:00 UTC unless +-8%. 5) OPS: retry 3x exp backoff, cache last-good, cost cap $2/day, PagerDuty on 2+ missed runs; Sunday review re-tunes thresholds."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(FORMULA)
    print(FORMULA)


if __name__ == "__main__":
    main()
