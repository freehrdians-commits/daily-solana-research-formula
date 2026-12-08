#!/usr/bin/env python3
"""The Daily Solana Research Formula.

Writes a practical AI workflow formula for automating daily Solana
market research and alerting to /output/entry.txt (1-600 chars, UTF-8).
Standard library only; no network access at run time.
"""

import os

FORMULA = (
    "DAILY SOLANA RESEARCH FORMULA \u2014 07:00 UTC cron. "
    "1) INGEST: CoinGecko SOL price/vol, Helius RPC tx count + active "
    "wallets, Birdeye DEX volume, Jupiter quotes, Santiment social "
    "volume, Dune query sol-dex-daily. "
    "2) SCORE: price +5% 24h, DEX vol +50% vs 7d avg, wallets +20% = "
    "signal; else noise. "
    "3) ANALYSE: GPT-4o ranks top 3 moves with sources. "
    "4) ALERT: Telegram @SolDeskBot only if score >=7/10; dedupe via 6h "
    "SQLite hash; quiet 22:00-06:00 UTC unless +-8%. "
    "5) OPS: retry 3x exp backoff, cache last-good, cost cap $2/day, "
    "PagerDuty on 2 missed runs; Sunday review re-tunes thresholds."
)


def main() -> None:
    text = FORMULA.strip()
    if not (1 <= len(text) <= 600):
        raise SystemExit(f"entry length {len(text)} outside 1..600 chars")
    # Grader mounts /output; allow an override only for local testing.
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote {path}: {len(text)} chars")


if __name__ == "__main__":
    main()
