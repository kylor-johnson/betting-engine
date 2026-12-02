"""Team totals held-out: own team points vs the market-implied team points (total/2 +- spread/2), by era and gap; the live rule
(our = implied + 0.4 (own - implied), bell sd 9, bet at implied at -110 when edge >= 3%, CHECK > 4)."""
import math, pickle, sys
from collections import defaultdict
from engine.picks.pricing import Landing, bell_rows
from engine.picks.playbook import edge_of
S = sys.argv[1]
res = pickle.load(open(f"{S}/wf.pkl", "rb"))
T = res["team"]
tl = Landing(bell_rows("total", 9.0, 3, 50), "total", window=0.25, min_n=100)
def fmt(w, l):
    n = w + l
    return f"{w}-{l} ({w/n:.1%} ±{1.96*math.sqrt(.25/n):.1%}, {w*100/110-l:+.1f}u)" if n else "none"
for era, lo, hi in (("2019-22", 2019, 2022), ("2023-26", 2023, 2026)):
    ts = [t for t in T if lo <= t["season"] <= hi]
    xs = [t["own"] - t["implied"] for t in ts]; ys = [t["points"] - t["implied"] for t in ts]
    mx, my = sum(xs)/len(xs), sum(ys)/len(ys); sxx = sum((x-mx)**2 for x in xs)
    b = sum((x-mx)*(y-my) for x, y in zip(xs, ys))/sxx; se = math.sqrt(sum((y-my-b*(x-mx))**2 for x, y in zip(xs, ys))/(len(xs)-2)/sxx)
    print(f"{era}: n {len(ts)} slope (points-implied) on (own-implied) {b:+.3f} ± {se:.3f}; mean own-implied {mx:+.2f}; mean points-implied {my:+.2f}")
    for thr in (2.0, 3.0, 4.0):
        r = defaultdict(lambda: [0, 0])
        for x, y in zip(xs, ys):
            if abs(x) < thr or y == 0: continue
            k = "over" if x > 0 else "under"; win = (y > 0) == (x > 0)
            r[k][0 if win else 1] += 1; r["all"][0 if win else 1] += 1
        print(f"   gap {thr}: all {fmt(*r['all'])}  over {fmt(*r['over'])}  under {fmt(*r['under'])}")
    r = defaultdict(lambda: [0, 0])
    for t in ts:
        our = t["implied"] + 0.4 * (t["own"] - t["implied"])
        line = round(t["implied"] * 2) / 2
        for side in ("over", "under"):
            e, _ = edge_of(tl, our, line, side, -110)
            if e < 0.03 or t["points"] == line: continue
            chk = "check" if abs(t["own"] - t["implied"]) > 4 else "no-check"
            win = (t["points"] > line) == (side == "over")
            r[chk][0 if win else 1] += 1
    print(f"   live rule at the implied line: no-check {fmt(*r['no-check'])}; check {fmt(*r['check'])}")
