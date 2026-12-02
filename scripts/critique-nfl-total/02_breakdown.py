"""Held-out total records by season, side (over/under) and gap, with luck ranges; bias of own total vs close."""
import math, pickle, sys
from collections import defaultdict
S = sys.argv[1]
res = pickle.load(open(f"{S}/wf.pkl", "rb"))
G = res["game"]
def rec(gs, thr, w=1.0):
    out = defaultdict(lambda: [0, 0])
    for g in gs:
        d = w * (g["own_total"] - g["total"])
        if abs(d) < thr or g["actual_total"] == g["total"]:
            continue
        side = "over" if d > 0 else "under"
        win = (g["actual_total"] > g["total"]) == (d > 0)
        out[side][0 if win else 1] += 1
        out["all"][0 if win else 1] += 1
    return out
def fmt(wl):
    w, l = wl; n = w + l
    if not n: return "0-0"
    p = w / n; u = w * 100 / 110 - l
    return f"{w}-{l} ({p:.1%} ±{1.96*math.sqrt(.25/n):.1%}, {u:+.1f}u)"
print("by season (own - close >= 3):")
for s in sorted({g["season"] for g in G}):
    gs = [g for g in G if g["season"] == s]
    bias = sum(g["own_total"] - g["total"] for g in gs) / len(gs)
    mbias = sum(g["actual_total"] - g["total"] for g in gs) / len(gs)
    r = rec(gs, 3.0)
    print(s, len(gs), f"own-close {bias:+.2f}  actual-close {mbias:+.2f}", "all", fmt(r["all"]), "over", fmt(r["over"]), "under", fmt(r["under"]))
for era, lo, hi in (("2019-2022", 2019, 2022), ("2023-2026", 2023, 2026), ("2024-2026", 2024, 2026)):
    gs = [g for g in G if lo <= g["season"] <= hi]
    for thr in (2.0, 3.0, 4.0, 6.0):
        r = rec(gs, thr)
        print(era, "gap", thr, "all", fmt(r["all"]), "over", fmt(r["over"]), "under", fmt(r["under"]))
# correlation of (own-close) with (actual-close): does the disagreement carry information?
for era, lo, hi in (("2019-2022", 2019, 2022), ("2023-2026", 2023, 2026)):
    gs = [g for g in G if lo <= g["season"] <= hi]
    xs = [g["own_total"] - g["total"] for g in gs]; ys = [g["actual_total"] - g["total"] for g in gs]
    mx, my = sum(xs)/len(xs), sum(ys)/len(ys)
    sxx = sum((x-mx)**2 for x in xs); sxy = sum((x-mx)*(y-my) for x, y in zip(xs, ys)); syy = sum((y-my)**2 for y in ys)
    b = sxy/sxx; se = math.sqrt((syy - b*sxy)/(len(xs)-2)/sxx)
    # through-origin weight (what fit_weight does, unclipped)
    w0 = sum(x*y for x, y in zip(xs, ys)) / sum(x*x for x in xs)
    print(era, f"n={len(gs)} slope of (actual-close) on (own-close) {b:+.3f} ± {se:.3f}; unclipped weight through 0 {w0:+.3f}; sd(own-close) {math.sqrt(sxx/len(xs)):.2f}")
