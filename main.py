#!/usr/bin/env python3
"""Christmas Day Bitcoin Call entry for make.fun.

Writes the entry text to /output/entry.txt and prints it byte-identically
to stdout. The entry is a tight Bitcoin outlook ending in one Christmas Day
2026 price call with a range and a stated confidence.

Live figures (CoinGecko, Dec 8 2026): BTC $46,844; 30-day high $75,267;
7-day hourly low $41,334 on Dec 5 13:00 UTC (-45.1% drawdown); daily closes
for the last week 58,890 / 52,886 / 45,365 / 43,042 / 46,403 / 47,418 / 46,846.
"""

import os

ENTRY = "Bitcoin trades $46,844 on Dec 8 after a brutal washout: from a 30-day high of $75,267 it fell to $41,334 on Dec 5, a 45% drawdown in under a week, before steadying at $46,000-$47,000. That flush cleared leveraged longs, and markets that fall that fast rarely V-shape back in 17 days; they base. The April 2024 halving cut new supply, but that tailwind is priced in, not a fresh Christmas catalyst. The swing factor is spot ETF demand: only sustained inflows break the base upward. Call: $47,500 on Christmas Day, range $43,500-$51,500, 55% confidence. Wrong if: BTC closes a day above $52,000 (momentum returning) or breaks $41,334 (a second liquidation leg)."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Read-back verification: the written entry must match ENTRY exactly
    # and stay inside the competition's 1-800 char gate.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "entry.txt does not match ENTRY"
    assert 1 <= len(written) <= 800, "entry outside 1-800 char gate"
    print(ENTRY, end="")


if __name__ == "__main__":
    main()
