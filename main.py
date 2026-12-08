FORMULA = (
    "Daily Solana Research Formula - runs 07:00 UTC by cron. "
    "1) INGEST: SOL/USD price and volume via CoinGecko and Binance; "
    "TPS, active wallets, DEX volume from Helius and Dune. "
    "2) SIGNAL: flag a 24h move over 5%, TPS under 2,000, "
    "DEX volume swing over 30%, or a whale transfer over $1M. "
    "3) CONTEXT: an LLM scans X and Discord news, keeping only items "
    "matching a flagged signal. "
    "4) ALERT: Telegram instantly for each flag plus one 08:00 UTC digest; "
    "dedupe by event ID, silence repeats 6h. "
    "5) HARDEN: retry 3 times with backoff, cache the last good data, "
    "page loudly when a feed goes missing."
)

print(FORMULA)
