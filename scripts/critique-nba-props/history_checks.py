"""Critique nba-props, part 3: box-score history (no prop lines exist for history, so these check the model, not an edge).

Usage: UV_PROJECT_ENVIRONMENT=.venv.nosync uv run python scripts/critique-nba-props/history_checks.py <copy of engine.duckdb>

Declared before running:
  H1 median calibration on 2026-27 (the season the live params never saw): share of outcomes above the model's median, by stat and role.
     A well-placed median gives 50% (count stats: compare P(over median) said vs happened instead).
  H2 minutes when a regular teammate is out: slope of (actual minutes - recent minutes) on (recent minutes x minutes-share vacated),
     fitted 2023-24 + 2024-25, checked 2025-26 + 2026-27. The live model uses 0.25 for points and pts+reb+ast, 0 for the rest.
  H3 per-minute production when shot volume is vacated: slope of (actual rate / recent rate - 1) on the usage share vacated, same split.
  H4 live: the teammates the model listed as out in prop_evals, against that game's box score (did they play?), and regulars who missed
     the game but were not listed.
"""
from __future__ import annotations

import math
import sys
from collections import defaultdict
from datetime import datetime
from zoneinfo import ZoneInfo

import duckdb

sys.path.insert(0, "src")
from engine.models import nba_data, nba_props as M  # noqa: E402
from engine.models.props import Distribution, norm_name  # noqa: E402

games = nba_data.load()
print(f"{len(games)} games, {games[0]['date']} to {games[-1]['date']}")

# ---- replicate history() keeping actual minutes, shot volume and who was out (same functions, nothing changed)
hist = defaultdict(list)
teams = M.TeamState()
recs = []
for g in games:
    for side in ("home", "away"):
        team = g[side]
        rows = [p for p in g["players"] if p["team"] == team]
        played = {p["id"] for p in rows if p["min"] > 0}
        regs = teams.regulars(team)
        bm, bu, named = M.vacated(regs, regs - played, hist, g["season"])
        has_line = g["home_spread"] is not None and g["total"] is not None
        spread_for = (-g["home_spread"] if side == "home" else g["home_spread"]) if has_line else 0.0
        implied = (g["total"] / 2 + spread_for / 2) if has_line else 112.0
        b2b = M._is_b2b(teams.last_date.get(team), g["date"])
        for p in rows:
            if p["min"] <= 0:
                continue
            h = hist[p["id"]]
            rec = {"pid": p["id"], "season": g["season"], "date": g["date"], "team": team, "has_line": has_line, "implied": implied,
                   "spread": spread_for, "b2b": b2b, "bm": bm, "bu": bu, "n_out": len(named),
                   "actual": {s: (p[s] if s != "pra" else p["pts"] + p["reb"] + p["ast"]) for s in M.STATS},
                   "act_min": p["min"], "act_use": M.usage(p),
                   "w": {d: M._weighted(h, g["season"], d) for d in M.DECAYS}}
            if any(rec["w"].values()):
                recs.append(rec)
        for p in rows:
            if p["min"] > 0:
                hist[p["id"]].append(M._entry(g["season"], p, implied))
        teams.record(team, played, g["date"])
print(f"{len(recs)} player-game records")

params = M.load_params(2027)
print("live params (fitted on seasons before 2026-27):", {s: (v["base"], v["news"]) for s, v in params.items()})

print("\n=== H1: is the model's median in the right place? (2026-27, unseen by the live params) ===")
train = [r for r in recs if r["season"] < 2027 and M.eligible(r)]
test = [r for r in recs if r["season"] == 2027 and M.eligible(r)]
for stat in M.STATS:
    base, news = tuple(params[stat]["base"]), params[stat]["news"]
    d = Distribution([(p, r["actual"][stat]) for r in train if (p := M.project(r, stat, base, news)) is not None], M.KIND[stat])
    out = defaultdict(lambda: [0, 0, 0.0, 0.0])   # n, above median, said P(over median), err
    for r in test:
        p = M.project(r, stat, base, news)
        if p is None:
            continue
        med = d.median(p)
        line = math.floor(med) + 0.5 if M.KIND[stat] == "count" else med  # count stats: the half-line just above the median
        a = r["actual"][stat]
        role = "28+ min" if r["w"][0.9]["min"] >= 28 else "15-28 min"
        for k in ("all", role):
            o = out[k]
            o[0] += 1
            o[1] += a > line
            o[2] += d.p_over(p, line) if M.KIND[stat] == "count" else 0.5
            o[3] += a - p
    for k, (n, above, said, err) in out.items():
        print(f"   {stat:5s} {k:10s} n={n:5d} went over: {100*above/n:5.1f}% vs said {100*said/n:5.1f}% (luck ±{100*0.5/n**0.5:.1f}); "
              f"mean actual - projection {err/n:+.2f}")

print("\n=== H2: minutes when a regular teammate is out ===")


def slope(pairs):
    sx = sum(x * x for x, _ in pairs)
    b = sum(x * y for x, y in pairs) / sx
    res = [y - b * x for x, y in pairs]
    se = (sum(e * e for e in res) / (len(pairs) - 1) / sx) ** 0.5
    return b, se


elig = [r for r in recs if M.eligible(r)]
for label, cond in (("all", lambda r: True), ("starters 28+", lambda r: r["w"][0.9]["min"] >= 28),
                    ("15-28 min", lambda r: r["w"][0.9]["min"] < 28), ("one out", lambda r: r["n_out"] == 1),
                    ("two or more out", lambda r: r["n_out"] >= 2)):
    for split, seasons in (("fit 2024+2025", (2024, 2025)), ("check 2026+2027", (2026, 2027))):
        # base = the model's own minutes (recency 0.8). Regress the miss on recent minutes x bm (the model's term, no intercept)
        # and report the no-teammate-out miss for reference.
        pool = [r for r in elig if r["season"] in seasons and cond(r) and r["w"].get(0.8)]
        news = [(r["w"][0.8]["min"] * r["bm"], r["act_min"] - r["w"][0.8]["min"]) for r in pool if r["bm"] > 0]
        quiet = [r["act_min"] - r["w"][0.8]["min"] for r in pool if r["bm"] == 0]
        if len(news) < 50:
            continue
        b, se = slope(news)
        qm = f"{sum(quiet)/len(quiet):+.2f} min (n={len(quiet)})" if quiet else "n/a"
        print(f"   {label:16s} {split}: r_min = {b:+.3f} ± {se:.3f} (n={len(news)}); no-one-out miss {qm}")

print("\n=== H3: per-minute production when shot volume is vacated (r_use) ===")
for stat in ("pts", "reb", "ast", "fg3m"):
    for split, seasons in (("fit 2024+2025", (2024, 2025)), ("check 2026+2027", (2026, 2027))):
        pairs = []
        for r in elig:
            if r["season"] not in seasons or r["bu"] <= 0 or r["act_min"] < 10:
                continue
            w = r["w"].get(0.95)
            if not w or w["rate"].get(stat, 0) <= 0:
                continue
            pairs.append((r["bu"], r["actual"][stat] / r["act_min"] / w["rate"][stat] - 1))
        b, se = slope(pairs)
        print(f"   {stat:5s} {split}: rate rises {b:+.3f} ± {se:.3f} per unit of vacated usage share (n={len(pairs)}; live r_use = {params[stat]['news']['r_use']})")

print("\n=== H4: live out lists against the box score ===")
con = duckdb.connect(sys.argv[1], read_only=True)
east = ZoneInfo("America/New_York")
box = {}
for g in games:
    if g["season"] == 2027:
        for p in g["players"]:
            box[(norm_name(p["name"]), g["date"])] = p["min"]
rows = con.execute("""SELECT DISTINCT team, start_utc, news FROM (
                        SELECT *, row_number() OVER (PARTITION BY player_id, stat, start_utc ORDER BY ts_utc DESC) rn FROM prop_evals
                        WHERE sport='NBA' AND outcome IS NOT NULL AND news LIKE '%out:%') WHERE rn = 1""").fetchall()
from engine.picks.news_props import out_names  # noqa: E402
seen = set()
listed = played = missing_box = 0
examples = []
for team, start, news in rows:
    day = datetime.fromisoformat(start.replace("Z", "+00:00")).astimezone(east).date().isoformat()
    for nm in out_names(news):
        k = (norm_name(nm), day)
        if (k, team) in seen:
            continue
        seen.add((k, team))
        listed += 1
        m = box.get(k)
        if m is None:
            missing_box += 1
        elif m > 0:
            played += 1
            examples.append(f"{nm} ({team}, {day}) listed out at the last read, played {m:g} min")
print(f"   teammates listed out at the last read before tip (team-games): {listed}; played anyway: {played}; "
      f"no box row (did not dress, as expected): {missing_box}")
for e in examples[:12]:
    print("     ", e)

print("\n=== H5: live prop players vs the 2026-27 pool: minutes and points against the model's recent numbers ===")
# Same season, same recent-minutes function. If players Pinnacle posts props for beat their recent minutes more than the pool does,
# Pinnacle is choosing (or pricing) on role information the model does not have.
rec_by = {(r["pid"], r["date"]): r for r in recs if r["season"] == 2027}
live = con.execute("""SELECT player_id, stat, start_utc, outcome, line, model_median, news LIKE '%out:%' FROM (
                        SELECT *, row_number() OVER (PARTITION BY player_id, stat, start_utc ORDER BY ts_utc) rn FROM prop_evals
                        WHERE sport='NBA' AND outcome IS NOT NULL) WHERE rn = 1""").fetchall()
pg = {}
for pid, stat, start, out, line, med, note in live:
    day = datetime.fromisoformat(start.replace("Z", "+00:00")).astimezone(east).date().isoformat()
    r = rec_by.get((pid, day))
    if r and r["w"].get(0.8):
        pg[(pid, day)] = (r, note)
def mins_summary(rs, label):
    if not rs:
        return
    d = [r["act_min"] - r["w"][0.8]["min"] for r in rs]
    print(f"   {label:40s} n={len(rs):5d} actual - recent minutes {sum(d)/len(d):+.2f} (sd/sqrt n {(sum(x*x for x in d)/len(d))**0.5/len(d)**0.5:.2f})")
mins_summary([r for r, _ in pg.values()], "live prop player-games")
mins_summary([r for r, n in pg.values() if n], "  of which a teammate-out note")
mins_summary([r for r, n in pg.values() if not n], "  of which no note")
pool = [r for r in recs if r["season"] == 2027 and M.eligible(r) and r["w"].get(0.8) and r["date"] >= "2026-11-22"]
mins_summary(pool, "all eligible 2026-27 player-games since Nov 22")
mins_summary([r for r in pool if r["w"][0.9]["min"] >= 28], "  of which starters 28+")
