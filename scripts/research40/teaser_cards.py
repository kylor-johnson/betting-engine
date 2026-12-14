"""Research 40: underdog Wong legs on each of Wagerhouse's 2-team teaser cards. History only, no money, read-only.

Same leg rule as research 33 (underdog +1.5 to +2.5 on the closing line, game total <= 49, NFL regular season and playoffs, 2015 on),
teased 6, 6.5 and 7 points. Card prices are Kylor's own Wagerhouse tickets (wagers table): 2-team 6-point -110 ("WH 6/4 MIX"),
2-team 6.5-point about -120 ("WH 6.5/4.5 MIX", to_win/risk 0.833), 2-team 7-point about -140 ("WH 7/5 MIX", 0.714).
A 2-team ticket needs each leg to win sqrt(1 / decimal price); pushes are counted as losses here (a push usually cuts the ticket to one
team at a worse price, so this is the cautious reading).

Run: UV_PROJECT_ENVIRONMENT=.venv.nosync uv run python scripts/research40/teaser_cards.py
"""
from __future__ import annotations

import csv
import math
import os

PATH = os.path.join(os.path.dirname(__file__), "..", "..", "data.nosync", "raw", "nflverse_games.csv")
CARDS = ((6.0, -110), (6.5, -120), (7.0, -140))


def dec(price):
    return 1 + (100 / -price if price < 0 else price / 100)


def main():
    legs = []
    with open(PATH) as fh:
        for r in csv.DictReader(fh):
            if r["result"] in ("", None) or r["spread_line"] in ("", None) or r["total_line"] in ("", None):
                continue
            season = int(r["season"])
            if season < 2015 or float(r["total_line"]) > 49:
                continue
            sl = float(r["spread_line"])           # nflverse: home favored by sl
            margin = float(r["result"])            # home minus away
            home_line, away_line = -sl, sl
            for line, tm in ((home_line, margin), (away_line, -margin)):
                if 1.5 <= line <= 2.5:
                    legs.append((season, line, tm))
    print("| Card | Price | Each leg needs | 2015-17 | 2018-22 | 2023-25+ | All since 2015 | Luck (±2 SE) | Ticket return at the all-years rate |")
    print("|---|---|---|---|---|---|---|---|---|")
    for pts, price in CARDS:
        need = math.sqrt(1 / dec(price))
        cells = []
        for lo, hi in ((2015, 2017), (2018, 2022), (2023, 2099), (2015, 2099)):
            xs = [tm + line + pts > 0 for s, line, tm in legs if lo <= s <= hi]
            w = sum(xs)
            cells.append((w, len(xs)))
        w, n = cells[-1]
        p = w / n
        se = math.sqrt(p * (1 - p) / n)
        ret = p * p * dec(price) - 1
        print(f"| 2-team {pts:g}-point | {price} | {100 * need:.1f}% | " + " | ".join(f"{a}-{b - a} ({100 * a / b:.1f}%)" for a, b in cells)
              + f" | {100 * (p - 2 * se):.1f}-{100 * (p + 2 * se):.1f}% | {100 * ret:+.1f}% |")


if __name__ == "__main__":
    main()
