"""Critique nba-total, step 1: where does the over lean come from? Read-only; uses the engine's own build() and ridge.

Walk-forward exactly as the live path would have run on each day? No: per season (fit on earlier seasons), plus a daily refit for the
current season so the live level is reproduced. Prints per-season level of: actual points, market implied points, model points; splits
the model's bias into possessions vs points-per-possession by fitting the same ridge on possessions and ppp separately.
"""
from __future__ import annotations

import statistics as st
import sys
from collections import defaultdict

from engine.models import nba_script, nba_data
from engine.models.script import ridge, predict

rows = nba_script.build()
use = [r for r in rows if r["games"] >= 3 and nba_script.vector(r) is not None]
seasons = sorted({r["season"] for r in use})
print("seasons", seasons, "rows", len(rows), "usable", len(use))

# per-season levels (every row with a line)
for s in seasons:
    rs = [r for r in rows if r["season"] == s]
    print(s, "n", len(rs), "actual pts %.2f" % st.mean(r["points"] for r in rs), "implied %.2f" % st.mean(r["implied"] for r in rs),
          "o_ppp %.4f" % st.mean(r["o_ppp"] for r in rs if r["o_ppp"]), "o_poss %.2f" % st.mean(r["o_poss"] for r in rs if r["o_poss"]))

# game-level: playoffs present? month counts
games = nba_data.load()
bym = defaultdict(int)
for g in games:
    bym[(g["season"], g["date"][:7])] += 1
print(sorted(bym.items()))

# walk-forward per season: fit on all earlier seasons, test on season s
for s in seasons[1:]:
    tr = [r for r in use if r["season"] < s]
    te = [r for r in use if r["season"] == s]
    m = ridge([nba_script.vector(r) for r in tr], [r["points"] for r in tr], 50.0)
    own = [predict(m, nba_script.vector(r)) for r in te]
    bias_own = st.mean(o - r["points"] for o, r in zip(own, te))
    bias_mkt = st.mean(r["implied"] - r["points"] for r in te)
    gap = st.mean(o - r["implied"] for o, r in zip(own, te))
    print(f"test {s}: n {len(te)} own-actual {bias_own:+.2f} implied-actual {bias_mkt:+.2f} own-implied {gap:+.2f} "
          f"train mean pts {st.mean(r['points'] for r in tr):.2f} test mean {st.mean(r['points'] for r in te):.2f}")
    # by month of season
    bymo = defaultdict(list)
    for o, r in zip(own, te):
        bymo[r.get("month") or 0].append(o - r["implied"])
