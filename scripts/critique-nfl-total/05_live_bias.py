"""Why is the live own total ~4 points above the market? Compare fit_live in-sample on 2026 games, the held-out model, and live rows."""
import pickle, sys
from collections import defaultdict
from engine.models import script
S = sys.argv[1]
rows = pickle.load(open(f"{S}/rows.pkl", "rb"))
model = script.fit_live(rows)
use = [r for r in rows if r["season"] >= 2016 and r["games"] >= 2 and script.vector(r) is not None]
print("features", script.FEATURES)
print("coef (standardised):", [round(c, 3) for c in model[0]])
print("means:", dict(zip(script.FEATURES, [round(m, 3) for m in model[1]])))
for s in (2024, 2025, 2026):
    te = [r for r in use if r["season"] == s]
    own = [script.predict(model, script.vector(r)) for r in te]
    pr = script._pairs(te, own)
    print(s, "in-sample fit_live: mean own_total - close", round(sum(p["own_total"] - p["total"] for p in pr) / len(pr), 2),
          "| actual - close", round(sum(p["actual_total"] - p["total"] for p in pr) / len(pr), 2), "| n", len(pr))
# by week in 2026
te = [r for r in use if r["season"] == 2026]
own = [script.predict(model, script.vector(r)) for r in te]
byw = defaultdict(list)
for r, o in zip(te, own):
    byw[r["week"]].append((o, r["implied"], r["points"], r["qb_pts"]))
for w in sorted(byw):
    xs = byw[w]
    print("2026 wk", w, "mean own-implied per team", round(sum(o - i for o, i, _, _ in xs) / len(xs), 2), "qb_pts mean", round(sum(q for *_, q in xs) / len(xs), 2), "n", len(xs))
# qb_pts distribution in training: how often non-zero
nz = [r["qb_pts"] for r in use if r["qb_pts"]]
print("training qb_pts nonzero", len(nz), "of", len(use), "mean nonzero", round(sum(nz) / len(nz), 2))
