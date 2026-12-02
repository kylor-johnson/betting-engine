"""Sanity of the script features: home scoring, raw coefficients, and per-feature held-out correlation with (points - implied)."""
import math, pickle, sys
from engine.models import script
S = sys.argv[1]
rows = pickle.load(open(f"{S}/rows.pkl", "rb"))
use = [r for r in rows if r["season"] >= 2016 and r["games"] >= 2 and script.vector(r) is not None]
for s0, s1 in ((2016, 2019), (2020, 2022), (2023, 2026)):
    h = [r["points"] for r in use if s0 <= r["season"] <= s1 and r["home"] == 1 and not r["neutral"]]
    a = [r["points"] for r in use if s0 <= r["season"] <= s1 and r["home"] == 0 and not r["neutral"]]
    print(f"{s0}-{s1}: home {sum(h)/len(h):.2f} away {sum(a)/len(a):.2f}")
coef, mu, sd = script.fit_live(rows)
print("raw coef per unit:", {f: round(c / s, 3) for f, c, s in zip(script.FEATURES, coef[1:], sd)})
def corr(xs, ys):
    n = len(xs); mx, my = sum(xs)/n, sum(ys)/n
    return sum((x-mx)*(y-my) for x, y in zip(xs, ys))/math.sqrt(sum((x-mx)**2 for x in xs)*sum((y-my)**2 for y in ys))
for s0, s1 in ((2016, 2022), (2023, 2026)):
    sub = [r for r in use if s0 <= r["season"] <= s1]
    resid = [r["points"] - r["implied"] for r in sub]
    print(f"{s0}-{s1} corr with points: ", {f: round(corr([r[f] for r in sub], [r['points'] for r in sub]), 3) for f in script.FEATURES})
    print(f"{s0}-{s1} corr with implied:", {f: round(corr([r[f] for r in sub], [r['implied'] for r in sub]), 3) for f in script.FEATURES})
    print(f"{s0}-{s1} corr with points-implied:", {f: round(corr([r[f] for r in sub], resid), 3) for f in script.FEATURES})
