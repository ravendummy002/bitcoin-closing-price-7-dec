#!/usr/bin/env python3
"""Bitcoin closing price call for 7 December 2026.

Writes exactly one short text to /output/entry.txt: one exact BTC closing
price in USD for the Binance BTC/USDT daily close on 7 December 2026, plus
one sentence of concrete reasoning behind that number. No network, no extra
files, fully deterministic.
"""

import os

ENTRY_TEXT = (
    "$41,386. Bitcoin holds just above the $40,833 weekend flush low after "
    "the leveraged long wipeout, but the bounce stalls under the $42,000 "
    "breakdown level as thin post-liquidation liquidity caps the recovery."
)


def main() -> None:
    # Gate: the entry must be UTF-8 text of 1 to 240 characters.
    assert 1 <= len(ENTRY_TEXT) <= 240, "entry text outside 1-240 chars"
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
