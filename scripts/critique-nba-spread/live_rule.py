"""The live side rule replayed on history (bets at the close, -110): blend 0.25 toward the close, 3% minimum edge, CHECK hold beyond 4
points, using the engine's own NBA spread landing table. Also: how wide is the window between 'clears 3%' and 'CHECK'?"""
import math
import sys
from collections import Counter
sys.path.insert(0, "scripts/critique-nba-spread")
import variants as V
from engine import config, stale
from engine.picks.playbook import edge_of

cfg = config.load_config()
ls, lt = stale.landings("NBA", cfg)
rows = [r for r in V.build_rows() if r["season"] >= 2025 and r.get("A") is not None]
res = Counter(); window = []
for r in rows:
    line = -r["mkt"]          # home spread at the close
    d = r["A"] - r["mkt"]
    our = r["mkt"] + 0.25 * d
    for side in ("home", "away"):
        e, p = edge_of(ls, -our, line, side, -110)
        if e >= 0.03:
            window.append(abs(d))
            if abs(d) > 4:
                res["held by CHECK"] += 1
                continue
            y = r["actual"] - r["mkt"]
            y = y if side == "home" else -y
            res["W" if y > 0 else "L" if y < 0 else "P"] += 1
print(dict(res))
w, l = res["W"], res["L"]
if w + l:
    print(f"live rule at the close: {w}-{l} {w/(w+l):.1%} luck ±{1.96*math.sqrt(.25/(w+l)):.1%} {w*100/110-l:+.1f} units")
print(f"smallest disagreement that clears 3%: {min(window):.2f} points; share of clearing candidates inside the 4-point CHECK: "
      f"{sum(x <= 4 for x in window)/len(window):.1%} of {len(window)}")
