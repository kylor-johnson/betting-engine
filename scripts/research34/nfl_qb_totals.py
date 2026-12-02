"""Research 34b: does a starter's absence move the closing TOTAL, and by how much per quarterback?
Per season, ridge total = mu + scoring(home) + allowing(away) + scoring(away) + allowing(home) on clean games (both established starters);
in a starter-out game the residual is what the market took off the total. Fit residual = a + b*V on 2016-2022, judge on 2023-2026."""
import sys
from pathlib import Path
from statistics import mean
sys.path.insert(0, "src"); sys.path.insert(0, str(Path(__file__).parent))
import nfl_qb_research as R
from engine.models.script import _solve

_, tagged, _, _ = R.build()

def ratings(games, lam=3.0):
    teams = sorted({t for g in games for t in g[:2]}); ix = {t: i for i, t in enumerate(teams)}; n = len(teams)
    k = 2 * n + 1; A = [[0.0] * k for _ in range(k)]; b = [0.0] * k
    for h, a, tot in games:
        cols = [(ix[h], 1.0), (n + ix[a], 1.0), (ix[a], 1.0), (n + ix[h], 1.0), (k - 1, 1.0)]
        for i, x in cols:
            b[i] += x * tot
            for j, y in cols: A[i][j] += x * y
    for i in range(k - 1): A[i][i] += lam
    beta = _solve(A, b)
    return lambda h, a: beta[ix[h]] + beta[n + ix[a]] + beta[ix[a]] + beta[n + ix[h]] + beta[-1] if h in ix and a in ix else None

rows = []
for s in range(2016, 2027):
    sg = [(r, i) for r, i in tagged if int(r["season"]) == s and r["total_line"]]
    clean = [(r["home_team"], r["away_team"], float(r["total_line"])) for r, i in sg
             if i["home"]["clear"] and i["away"]["clear"] and not i["home"]["out"] and not i["away"]["out"]]
    f = ratings(clean)
    for r, i in sg:
        if i["home"]["out"] and i["away"]["out"]: continue
        for side in ("home", "away"):
            if i[side]["out"]:
                e = f(r["home_team"], r["away_team"])
                if e is not None:
                    rows.append({"season": s, "drop": e - float(r["total_line"]), "V": i[side]["V"]})
tr = [x for x in rows if x["season"] < 2023]; te = [x for x in rows if x["season"] >= 2023]
def se(v): m = mean(v); return (sum((x - m) ** 2 for x in v) / (len(v) - 1) / len(v)) ** 0.5
mx, my = mean(x["V"] for x in tr), mean(x["drop"] for x in tr)
b = sum((x["V"] - mx) * (x["drop"] - my) for x in tr) / sum((x["V"] - mx) ** 2 for x in tr); a = my - b * mx
d = [abs(my - x["drop"]) - abs(a + b * x["V"] - x["drop"]) for x in te]
print({"n": len(rows), "mean_drop": round(mean(x["drop"] for x in rows), 2), "se": round(se([x["drop"] for x in rows]), 2),
       "a": round(a, 2), "b": round(b, 3), "test_n": len(te), "test_mean_drop": round(mean(x["drop"] for x in te), 2),
       "gain": round(mean(d), 2), "gain_se": round(se(d), 2)})
te.sort(key=lambda x: x["V"]); q = len(te) // 4
print([(round(mean(x["V"] for x in c), 1), round(mean(x["drop"] for x in c), 2), round(se([x["drop"] for x in c]), 2), len(c)) for c in (te[:q], te[q:2*q], te[2*q:3*q], te[3*q:])])
