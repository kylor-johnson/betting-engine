"""Own total minus close, by closing-total level (regression to the mean?), held-out walk-forward and fit_live in-sample."""
import pickle, sys, math
from engine.models import script
S = sys.argv[1]
res = pickle.load(open(f"{S}/wf.pkl", "rb"))
rows = pickle.load(open(f"{S}/rows.pkl", "rb"))
G = res["game"]
def show(name, gs):
    print(name)
    for lo, hi in ((0, 39.5), (39.5, 42.5), (42.5, 45.5), (45.5, 48.5), (48.5, 99)):
        b = [g for g in gs if lo <= g["total"] < hi]
        if b:
            print(f"  close {lo}-{hi}: n {len(b):4d}  own-close {sum(g['own_total']-g['total'] for g in b)/len(b):+.2f}  actual-close {sum(g['actual_total']-g['total'] for g in b)/len(b):+.2f}")
    xs = [g["total"] for g in gs]; ys = [g["own_total"] - g["total"] for g in gs]
    mx, my = sum(xs)/len(xs), sum(ys)/len(ys)
    b = sum((x-mx)*(y-my) for x, y in zip(xs, ys))/sum((x-mx)**2 for x in xs)
    sd_own = math.sqrt(sum((g["own_total"] - sum(h["own_total"] for h in gs)/len(gs))**2 for g in gs)/len(gs))
    sd_c = math.sqrt(sum((x-mx)**2 for x in xs)/len(xs))
    print(f"  slope of (own-close) on close {b:+.3f}; sd own {sd_own:.2f} vs sd close {sd_c:.2f}; mean close {mx:.1f}")
show("held-out 2019-2026", G)
show("held-out 2024-2026", [g for g in G if g["season"] >= 2024])
model = script.fit_live(rows)
use = [r for r in rows if r["season"] == 2026 and r["games"] >= 2 and script.vector(r) is not None]
pr = script._pairs(use, [script.predict(model, script.vector(r)) for r in use])
show("fit_live in-sample 2026", pr)
