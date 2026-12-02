"""Critique nba-total, step 5 (variants 15-16, declared before running): is the opener signal in a3 (V5) the model, or just noisy openers?

V6: naive number = sum over both teams of each team's mean market-implied team points (from CLOSING lines) over its last 10 games
before this one, any season. No box scores, no model. Bet at the ESPN open when |naive - open| >= 3; graded on result and on the move
open -> close in our direction. Same seasons as a3 (2025, 2026, 2027 to date).
"""
from __future__ import annotations

import json
import math
import statistics as st
from collections import defaultdict, deque

from engine import config
from engine.models import nba_data

ODDS = config.DATA / "raw" / "espn_nba" / "odds"


def open_total(eid):
    p = ODDS / f"odds_NBA_{eid}.json"
    if not p.exists():
        return None
    d = json.loads(p.read_text())
    if not d.get("items"):
        return None
    t = (d["items"][0].get("open") or {}).get("total") or {}
    try:
        return float(str(t.get("american")).lstrip("ou"))
    except (TypeError, ValueError):
        return None


def pts(g):
    return {t: sum(p.get("pts", 0) for p in g["players"] if p["team"] == t) for t in (g["home"], g["away"])}


hist = defaultdict(lambda: deque(maxlen=10))
res = defaultdict(lambda: {"w": 0, "l": 0, "mv": []})
for g in nba_data.load():
    if not g.get("players") or g.get("total") is None or g.get("home_spread") is None:
        continue
    h, a = g["home"], g["away"]
    o = open_total(g["event_id"])
    if g["season"] >= 2025 and o and len(hist[h]) >= 5 and len(hist[a]) >= 5:
        naive = st.mean(hist[h]) + st.mean(hist[a])
        if abs(naive - o) >= 3:
            sgn = 1 if naive > o else -1
            p = pts(g)
            r = (p[h] + p[a] - o) * sgn
            k = res[g["season"]]
            if r > 0:
                k["w"] += 1
            elif r < 0:
                k["l"] += 1
            k["mv"].append((g["total"] - o) * sgn)
    hs, tot = g["home_spread"], g["total"]
    hist[h].append(tot / 2 - hs / 2)
    hist[a].append(tot / 2 + hs / 2)

W = L = 0
MV = []
for s in sorted(res):
    k = res[s]
    n = k["w"] + k["l"]
    p = k["w"] / n
    W += k["w"]; L += k["l"]; MV += k["mv"]
    print(f"{s}: V6 naive at open {k['w']}-{k['l']} ({p:.1%} ± {math.sqrt(p*(1-p)/n):.1%}); move our way {st.mean(k['mv']):+.2f} "
          f"(se {st.pstdev(k['mv'])/math.sqrt(len(k['mv'])):.2f}), n {len(k['mv'])}")
p = W / (W + L)
print(f"pooled: {W}-{L} ({p:.1%} ± {math.sqrt(p*(1-p)/(W+L)):.1%}) {W*100/110-L:+.1f} units at -110; move our way {st.mean(MV):+.2f}")
