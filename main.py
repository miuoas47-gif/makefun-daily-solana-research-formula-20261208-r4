#!/usr/bin/env python3
"""Daily Solana research formula.

Writes the formula as exactly one entry to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Deterministic: no clock, randomness, network,
or unordered iteration. Python standard library only.
"""

import os

FORMULA = (
    "06:00 UTC pull CoinGecko SOL/USD + 24h volume, Helius RPC "
    "transactions/TPS, Solana Beach validator stake, LunarCrush sentiment; "
    "compute 7-day z-scores. 07:00 triage: act only if 2 of 3 fire - price "
    "move over 3%, volume z over 2, TPS change over 15% - and the 7-day "
    "momentum model agrees. 12:00 and 18:00 recheck; quiet day (move under "
    "1%, all z under 1) logs only, no alert. Alerts go to Telegram bot "
    "@SolDailyBot, deduped by signal hash, 4h cooldown, max 3/day; a move "
    "over 8% escalates to SMS and halves the cooldown. 23:00 journal the "
    "day and reset counters."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(FORMULA)


if __name__ == "__main__":
    main()
