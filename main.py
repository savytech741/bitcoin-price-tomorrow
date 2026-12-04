#!/usr/bin/env python3
"""Bitcoin price forecast for the close of 6 December 2026.

make.fun bounty: Bitcoin Prediction Price Tomorrow
(u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe)

Writes one short forecast to $MAKEFUN_OUTPUT_DIR/entry.txt
(falls back to ./entry.txt) and prints it.
Research (4 Dec 2026, ~12:20 UTC): BTC ~$51,300, down ~9% in 24h
after the 3 Dec flush; $50,000 held as support on both 3 and 4 Dec.
Sources: Finnhub/Binance, CoinGlass, CoinDesk, CoinGecko aggregates.
"""

import os

ENTRY = (
    "Bitcoin closes 6 December 2026 at $53,400. "
    "The 3 Dec flush ($59,640 to $50,855, $81.7B volume, "
    "$870.9M ETF outflows) tested $50,000 twice and held. "
    "The bounce retraces a third of the drop, stalling under $55,000. "
    "Falsified by a close below $50,000 - that opens $48,000."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, must be 1-280"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
