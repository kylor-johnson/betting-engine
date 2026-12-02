"""V7 (declared after V1-V6, before looking): does the model beat a no-handicap baseline that only says 'every game scores the league
average of earlier seasons'? Same blend 0.35, 3% edge, CHECK 7, graded on the close at -110, 2023-2026. Also the joint regression:
(actual - close) on (own - close) and (league mean - close), to see what the model adds beyond pulling totals to the middle. Read-only."""
import math
from collections import defaultdict
from engine.models import college_script as cs
from engine.models.script import predict, ridge
from engine.picks.pricing import Landing
from engine.models import openers

cg = [g for g in openers.cfb_games(2021) if g.close_margin is not None]
lt = Landing([(g.close_total, g.points) for g in cg if g.close_total is not None], "total", window=3.0, min_n=600)
need = 110 / 210
rows = cs.build()
use = cs._usable(rows)
games = []
for s in (2023, 2024, 2025, 2026):
    tr = [r for r in use if r["season"] < s]
    model = ridge([cs.vector(r) for r in tr], [r["points"] for r in tr], 50.0)
    by = defaultdict(dict)
    for r in tr:
        by[r["event_id"]]["h" if r["_is_home"] else "a"] = r
    prior_tot = [d["h"]["points"] + d["a"]["points"] for d in by.values() if "h" in d and "a" in d]
    lg = sum(prior_tot) / len(prior_tot)
    by = defaultdict(dict)
    for r in use:
        if r["season"] == s:
            by[r["event_id"]]["h" if r["_is_home"] else "a"] = r
    for d in by.values():
        if "h" in d and "a" in d:
            h, a = d["h"], d["a"]
            games.append({"season": s, "close": h["total"], "actual": h["points"] + a["points"],
                          "own": predict(model, cs.vector(h)) + predict(model, cs.vector(a)), "naive": lg})


def run(key):
    ws = ls = ov = 0
    for g in games:
        own = g[key]
        if abs(own - g["close"]) > 7 or g["actual"] == g["close"]:
            continue
        ours = g["close"] + 0.35 * (own - g["close"])
        for side in ("over", "under"):
            w, p, l = lt.probs(ours, g["close"], side)
            if w / (w + l) - need >= 0.03:
                won = (g["actual"] > g["close"]) == (side == "over")
                ws += won; ls += not won; ov += side == "over"
    n = ws + ls
    return f"{ws}-{ls} ({ws/n:.1%} ± {2*math.sqrt(.25/n):.1%}), {ws*100/110-ls:+.1f} u, overs {ov} of {n}"

print("V1 model     ", run("own"))
print("V7 no-model  ", run("naive"))
# joint regression with two predictors, solved by hand (no numpy in the project)
X = [[1.0, g["own"] - g["close"], g["naive"] - g["close"]] for g in games]
y = [g["actual"] - g["close"] for g in games]
from engine.models.script import _solve
A = [[sum(r[i] * r[j] for r in X) for j in range(3)] for i in range(3)]
bv = [sum(r[i] * t for r, t in zip(X, y)) for i in range(3)]
b = _solve([row[:] for row in A], bv)
s2 = sum((t - sum(bi * xi for bi, xi in zip(b, r))) ** 2 for r, t in zip(X, y)) / (len(y) - 3)
inv = [_solve([row[:] for row in A], [1.0 if k == j else 0.0 for k in range(3)]) for j in range(3)]
se = [math.sqrt(s2 * inv[j][j]) for j in range(3)]
print(f"joint: actual-close = {b[0]:+.2f} + {b[1]:+.3f}(+-{2*se[1]:.3f}) x (own-close) + {b[2]:+.3f}(+-{2*se[2]:.3f}) x (league avg - close); n={len(y)}")
x1 = [r[1] for r in X]; x2 = [r[2] for r in X]
m1, m2 = sum(x1)/len(x1), sum(x2)/len(x2)
c = sum((a-m1)*(d-m2) for a, d in zip(x1, x2)) / math.sqrt(sum((a-m1)**2 for a in x1) * sum((d-m2)**2 for d in x2))
print(f"corr(own-close, league avg-close) = {c:.2f}")

all_games = games
for s in (2023, 2024, 2025, 2026):
    games = [g for g in all_games if g["season"] == s]
    print(s, "model", run("own"), "| no-model", run("naive"))
