"""Research 42, one look not in the pre-registration: CBBD closing totals average about +0.8 points under the final score in most
seasons. Is that a bettable over lean, or overtime games pulling the average up? Over rate against the closing total, pushes left out.
Usage: python3 scripts/research42/over_rate.py"""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
import data as D
cb = [g for g in D.cbbd_games() if g["total"] is not None and g["season"] <= 2026]
for lo, hi in ((2014, 2019), (2020, 2026)):
    x = [g for g in cb if lo <= g["season"] <= hi and g["total_pts"] != g["total"]]
    o = sum(g["total_pts"] > g["total"] for g in x) / len(x)
    se = math.sqrt(o * (1 - o) / len(x))
    med = sorted(g["total_pts"] - g["total"] for g in x)[len(x) // 2]
    print(f"{lo}-{hi}: overs {o*100:.1f}% of {len(x)} (luck {100*(o-2*se):.1f}-{100*(o+2*se):.1f}); median miss {med:+.1f}; break-even at -110 is 52.4%")
