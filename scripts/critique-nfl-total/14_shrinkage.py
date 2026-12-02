"""Is the disagreement mostly the model being less extreme than the market? Regress (own - implied) on (implied - mean) and test what's left."""
import math, pickle, sys
S = sys.argv[1]
res = pickle.load(open(f"{S}/wf.pkl", "rb"))
def ols(xs, ys):
    n = len(xs); mx, my = sum(xs)/n, sum(ys)/n; sxx = sum((x-mx)**2 for x in xs)
    b = sum((x-mx)*(y-my) for x, y in zip(xs, ys))/sxx
    se = math.sqrt(sum((y-my-b*(x-mx))**2 for x, y in zip(xs, ys))/(n-2)/sxx)
    return b, se, my - b*mx
for name, D, mk, own, act in (("team", res["team"], "implied", "own", "points"), ("game total", res["game"], "total", "own_total", "actual_total")):
    for lo, hi in ((2019, 2022), (2023, 2026)):
        ds = [d for d in D if lo <= d["season"] <= hi]
        m = sum(d[mk] for d in ds)/len(ds)
        b1, se1, _ = ols([d[mk] - m for d in ds], [d[own] - d[mk] for d in ds])
        b2, se2, _ = ols([d[mk] - m for d in ds], [d[act] - d[mk] for d in ds])
        # residual disagreement after removing the shrink part
        _, _, a1 = ols([d[mk] - m for d in ds], [d[own] - d[mk] for d in ds])
        res_dis = [d[own] - d[mk] - (a1 + b1 * (d[mk] - m)) for d in ds]
        b3, se3, _ = ols(res_dis, [d[act] - d[mk] for d in ds])
        print(f"{name} {lo}-{hi}: (own-mkt) on mkt {b1:+.3f}±{se1:.3f} | (actual-mkt) on mkt {b2:+.3f}±{se2:.3f} | (actual-mkt) on leftover disagreement {b3:+.3f}±{se3:.3f}")
