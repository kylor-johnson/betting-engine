"""Research 33, part 3: Wong teaser legs by kind, by era (closing lines from nflverse_games.csv).

Usage: uv run python scripts/research33/teaser_legs.py /path/to/nflverse_games.csv

Rule (config teasers): underdog +1.5 to +2.5, favorite -7.5 to -8.5, game total <= 49, teased 6 points; regular season and playoffs.
Splits: 2015-2017 (after the extra-point change, before research 32's window), 2018-2022, 2023-2026. A leg wins if the teased line covers;
pushes dropped. Break-even for a 2-team 6-point teaser at -110 is 72.4% per leg. Luck = 2 standard errors.
"""
import csv
import math
import sys

BE = (1 / (1 + 100 / 110)) ** 0.5


def main(path):
    out = {}
    for r in csv.DictReader(open(path)):
        if r["result"] in ("", None) or r["spread_line"] in ("", None) or r["total_line"] in ("", None):
            continue
        season = int(r["season"])
        if season < 2015 or float(r["total_line"]) > 49:
            continue
        margin_home = float(r["result"])            # home - away
        sl = float(r["spread_line"])               # nflverse: home favored by sl
        for side_spread, side_margin in ((-sl, margin_home), (sl, -margin_home)):
            kind = "underdog" if 1.5 <= side_spread <= 2.5 else "favorite" if -8.5 <= side_spread <= -7.5 else None
            if kind is None:
                continue
            x = side_margin + side_spread + 6
            if x == 0:
                continue
            era = "2015-17" if season <= 2017 else "2018-22" if season <= 2022 else "2023-26"
            for key in ((kind, era), (kind, "2018-26" if season >= 2018 else "2015-17x"), (kind, "all 2015-26")):
                w, n = out.get(key, (0, 0))
                out[key] = (w + (x > 0), n + 1)
    print(f"break-even {BE:.1%}")
    for k in sorted(out):
        w, n = out[k]
        r = w / n
        se = math.sqrt(r * (1 - r) / n)
        print(f"{k[0]:9} {k[1]:12} {w}-{n-w}  {r:.1%}  luck {r-2*se:.1%} to {r+2*se:.1%}  {'ABOVE break-even beyond luck' if r - 2*se > BE else ''}")


if __name__ == "__main__":
    main(sys.argv[1])
