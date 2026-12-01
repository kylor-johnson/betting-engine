"""Research 32: NBA by season and month: closing total against points scored (does the market lag scoring early in a season?), home edge
against the close, back-to-backs, and late star absences (load management) against the close. Read-only, stored ESPN games
(engine.models.nba_data; season 2027 = 2026-27). Usage: UV_PROJECT_ENVIRONMENT=.venv.nosync uv run python scripts/research32/nba_eras.py"""
import sys, math
from collections import defaultdict, deque
from datetime import date
sys.path.insert(0, "src")
from engine.models import nba_data

G = sorted([g for g in nba_data.load() if g.get("players") and g.get("total") is not None and g.get("home_spread") is not None],
           key=lambda g: g["start_utc"])
def team_pts(g, t): return sum(p.get("pts") or 0 for p in g["players"] if p["team"] == t)
def rate(xs):
    n = len(xs); p = sum(xs) / n if n else float("nan"); return f"{p:.3f} (n {n}, ±{2*math.sqrt(p*(1-p)/n):.3f})" if n else "n/a"

print("season  month  games  avg pts  avg close total  pts-total  over%")
by = defaultdict(list)
for g in G:
    tot = team_pts(g, g["home"]) + team_pts(g, g["away"])
    if tot < 150: continue
    g["_pts"] = tot; g["_h"] = team_pts(g, g["home"]) - team_pts(g, g["away"])
    by[(g["season"], g["date"][5:7])].append(g)
for (s, m), gs in sorted(by.items()):
    d = [g["_pts"] - g["total"] for g in gs if g["_pts"] != g["total"]]
    print(f"{s}  {m}  {len(gs):4d}  {sum(g['_pts'] for g in gs)/len(gs):6.1f}  {sum(g['total'] for g in gs)/len(gs):6.1f}  {sum(d)/len(d):+5.1f}  {sum(x>0 for x in d)/len(d):.3f}")

print("\nOvers in the first 6 weeks of a season (Oct-Nov) vs after:")
for s in sorted({g["season"] for g in G if "_pts" in g}):
    e = [g["_pts"] > g["total"] for g in G if g.get("_pts") and g["season"] == s and g["date"][5:7] in ("10", "11") and g["_pts"] != g["total"]]
    l = [g["_pts"] > g["total"] for g in G if g.get("_pts") and g["season"] == s and g["date"][5:7] not in ("10", "11") and g["_pts"] != g["total"]]
    print(f"  {s}: Oct-Nov {rate(e)}   later {rate(l)}")

print("\nHome against the close (home margin + home spread > 0), by season:")
for s in sorted({g["season"] for g in G if "_pts" in g}):
    x = [g["_h"] + g["home_spread"] for g in G if g.get("_pts") and g["season"] == s]
    print(f"  {s}: home covers {rate([v > 0 for v in x if v != 0])}, mean {sum(x)/len(x):+.2f}")

# rest and stars: regulars (28+ min over last 10 played) who did not play, decided from the box score
last_day, recent = {}, defaultdict(lambda: deque(maxlen=10))
rows = []
for g in G:
    d = date.fromisoformat(g["date"])
    played = {(p["team"], p["name"]) for p in g["players"] if (p.get("min") or 0) > 0}
    feat = {}
    for t in (g["home"], g["away"]):
        avg = defaultdict(list)
        for gm in recent[t]:
            for nm, mn in gm.items(): avg[nm].append(mn)
        stars = [nm for nm, v in avg.items() if len(v) >= 5 and sum(v) / len(v) >= 28 and nm in recent[t][-1]]
        out = [nm for nm in stars if (t, nm) not in played]
        feat[t] = (int(last_day.get(t) is not None and (d - last_day[t]).days == 1), len(out), len(recent[t]))
    if g.get("_pts"):
        rows.append((g, feat))
    for t in (g["home"], g["away"]):
        recent[t].append({p["name"]: p["min"] or 0 for p in g["players"] if p["team"] == t and (p.get("min") or 0) > 0})
        last_day[t] = d
print("\nHome ATS by situation (box-score absences include late scratches, so a real effect could be untradeable news):")
cases = defaultdict(list)
for g, f in rows:
    h, a = f[g["home"]], f[g["away"]]
    if h[2] < 5 or a[2] < 5: continue
    v = g["_h"] + g["home_spread"]
    if v == 0: continue
    cases[("home b2b, away rested", g["season"] >= 2025)].append(v > 0) if h[0] and not a[0] else None
    cases[("away b2b, home rested", g["season"] >= 2025)].append(v > 0) if a[0] and not h[0] else None
    cases[("home star out, away none", g["season"] >= 2025)].append(v > 0) if h[1] and not a[1] else None
    cases[("away star out, home none", g["season"] >= 2025)].append(v > 0) if a[1] and not h[1] else None
    if h[1] or a[1]:
        tv = g["_pts"] - g["total"]
        if tv: cases[("any star out: over", g["season"] >= 2025)].append(tv > 0)
for k in sorted(cases): print(f"  {k[0]:28s} {'2025-27' if k[1] else '2024'}: {rate(cases[k])}")
