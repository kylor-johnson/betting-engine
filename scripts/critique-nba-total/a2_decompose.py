"""Critique nba-total, step 2: which features carry the over lean, and does it come from the season-start prior?

For each test season (model fitted on earlier seasons only), the gap own - implied is split into intercept shift (train mean pts vs ...)
and each feature's contribution coef_j * (mean x_j in test - train mean) / sd_j. Also: gap by month, and a daily refit for 2027 that
reproduces the live path (fit_live on everything before the day).
"""
from __future__ import annotations

import statistics as st
from collections import defaultdict
from datetime import date

from engine.models import nba_script
from engine.models.script import ridge, predict

rows = nba_script.build()
use = [r for r in rows if r["games"] >= 3 and nba_script.vector(r) is not None]
F = nba_script.FEATURES

# event date lookup
from engine.models import nba_data
day_of = {g["event_id"]: g["date"] for g in nba_data.load()}
for r in rows:
    r["date"] = day_of[r["event_id"]]

for s in (2025, 2026, 2027):
    tr = [r for r in use if r["season"] < s]
    te = [r for r in use if r["season"] == s]
    coef, mu, sd = ridge([nba_script.vector(r) for r in tr], [r["points"] for r in tr], 50.0)
    print(f"\n== test {s}: intercept {coef[0]:.2f} (train mean pts {st.mean(r['points'] for r in tr):.2f}); "
          f"test mean actual {st.mean(r['points'] for r in te):.2f} implied {st.mean(r['implied'] for r in te):.2f}")
    tot = 0.0
    for j, f in enumerate(F):
        xm = st.mean(nba_script.vector(r)[j] for r in te)
        c = coef[j + 1] * (xm - mu[j]) / sd[j]
        tot += c
        print(f"  {f:11s} coef/sd {coef[j+1]/sd[j]:+9.3f}  train {mu[j]:8.4f} test {xm:8.4f}  contribution {c:+.2f}")
    print(f"  sum of contributions {tot:+.2f} -> mean own {coef[0]+tot:.2f}")
    m = (coef, mu, sd)
    bymo = defaultdict(list)
    for r in te:
        o = predict(m, nba_script.vector(r))
        bymo[r["date"][:7]].append((o - r["implied"], o - r["points"], r["implied"] - r["points"]))
    for k in sorted(bymo):
        v = bymo[k]
        print(f"  {k}: n {len(v):4d} own-implied {st.mean(a for a,_,_ in v):+.2f} own-actual {st.mean(b for _,b,_ in v):+.2f} implied-actual {st.mean(c for _,_,c in v):+.2f}")

# live reproduction for 2027: refit each week on everything before that day (fit_live uses games >= 3, lam 50)
print("\n== 2027 refit weekly on all earlier rows (as fit_live does live)")
te = sorted([r for r in use if r["season"] == 2027], key=lambda r: r["date"])
weeks = sorted({r["date"] for r in te})
gaps = []
cut_prev = None
model = None
for r in te:
    wk = r["date"][:8] + ("0" if int(r["date"][8:]) < 10 else ("1" if int(r["date"][8:]) < 20 else "2"))
    if wk != cut_prev:
        tr = [x for x in use if x["date"] < r["date"]]
        model = ridge([nba_script.vector(x) for x in tr], [x["points"] for x in tr], 50.0)
        cut_prev = wk
    o = predict(model, nba_script.vector(r))
    gaps.append((r["date"], o - r["implied"], o - r["points"], r["implied"] - r["points"]))
by = defaultdict(list)
for d, a, b, c in gaps:
    by[d[:7]].append((a, b, c))
for k in sorted(by):
    v = by[k]
    print(f"  {k}: n {len(v)} own-implied {st.mean(a for a,_,_ in v):+.2f} own-actual {st.mean(b for _,b,_ in v):+.2f} implied-actual {st.mean(c for _,_,c in v):+.2f}")
nov = [g for g in gaps if g[0] >= "2026-11-20"]
print(f"  since Nov 20: n {len(nov)} own-implied {st.mean(g[1] for g in nov):+.2f}")
