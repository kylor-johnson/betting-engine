"""Research 33 addendum: grade ArmchairLogan's locked NFL projections (football.armchairlogan.workers.dev /api/state, public JSON).

Usage: python3 scripts/research33/logan_grade.py /path/to/state.json

Uses each game's kickoff-locked projection (consensus, locked_at) against the market margin and total stored with it, and the final score.
Straight up, against the spread at the locked market line, totals at the locked market total, by size of disagreement. Luck = 2 SE.
Also lists the forecast sources the site names (forecast_label, components, count).
"""
import json
import math
import sys
from collections import Counter


def rec(xs):
    w = sum(1 for x in xs if x == 1); l = sum(1 for x in xs if x == 0)
    n = w + l
    if not n:
        return "0-0"
    r = w / n
    return f"{w}-{l} ({r:.1%}, ±{200*math.sqrt(r*(1-r)/n):.1f})"


def main(path):
    d = json.load(open(path))
    su, ats, tot, fav = [], [], [], []
    by = {"<1": [], "1-2": [], "2-3": [], "3+": []}
    src = Counter()
    for g in d["games"]:
        c = g.get("consensus") or {}
        if g.get("home_final") is None or c.get("margin") is None or not c.get("locked_at"):
            continue
        src[(c.get("forecast_label"), c.get("count"), json.dumps(c.get("components"))[:80])] += 1
        m = g["home_final"] - g["away_final"]
        pm = c["margin"]                                   # projected home margin
        if m != 0:
            su.append(1 if (m > 0) == (pm > 0) else 0)
        mk = c.get("market_home_margin")                   # market home margin (home favoured by)
        if mk is not None and pm != mk:
            diff = pm - mk
            x = m - mk
            if x != 0:
                hit = 1 if (x > 0) == (diff > 0) else 0
                ats.append(hit)
                a = abs(diff)
                by["<1" if a < 1 else "1-2" if a < 2 else "2-3" if a < 3 else "3+"].append(hit)
            if mk != 0 and m != 0:
                fav.append(1 if (m > 0) == (mk > 0) else 0)
        mt = c.get("market_total")
        if mt is not None and c.get("total") is not None and c["total"] != mt:
            t = g["home_final"] + g["away_final"]
            if t != mt:
                tot.append(1 if (t > mt) == (c["total"] > mt) else 0)
    print("Locked, graded games:", len(su))
    print("Straight up:", rec(su), "| the market favourite on the same games:", rec(fav))
    print("Against the spread at the locked market line:", rec(ats), "(needs 52.4% at -110)")
    for k, v in by.items():
        print(f"  disagreement {k} pts:", rec(v))
    print("Totals at the locked market total:", rec(tot))
    print("Forecast sources named:", src.most_common(5))


if __name__ == "__main__":
    main(sys.argv[1])
