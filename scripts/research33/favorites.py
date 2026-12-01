"""Research 33, part 5: how often the Vegas favorite wins straight up (to judge a 42-14 straight-up record). Regular season 2015-2026.

Usage: uv run python scripts/research33/favorites.py /path/to/nflverse_games.csv
Also: a model that always picks the favorite, on 56 games drawn like the post's, would be expected to go about what?
"""
import csv
import math
import sys


def main(path):
    b = {}
    for r in csv.DictReader(open(path)):
        if r["game_type"] != "REG" or r["result"] in ("", None) or r["spread_line"] in ("", None) or int(r["season"]) < 2015:
            continue
        sl, res = float(r["spread_line"]), float(r["result"])
        if sl == 0 or res == 0:
            continue
        k = "under 3" if abs(sl) < 3 else "3 to 5.5" if abs(sl) < 6 else "6+"
        w, n = b.get(k, (0, 0))
        b[k] = (w + ((res > 0) == (sl > 0)), n + 1)
    tot_w = sum(v[0] for v in b.values()); tot_n = sum(v[1] for v in b.values())
    for k in ("under 3", "3 to 5.5", "6+"):
        w, n = b[k]; r = w / n
        print(f"favorite by {k}: {w}-{n-w}, {r:.1%} (±{200*math.sqrt(r*(1-r)/n):.1f})")
    r = tot_w / tot_n
    print(f"all favorites: {tot_w}-{tot_n-tot_w}, {r:.1%}; on 56 picks that is {56*r:.0f}-{56-56*r:.0f}, luck ±{2*math.sqrt(56*r*(1-r)):.1f} wins")


if __name__ == "__main__":
    main(sys.argv[1])
