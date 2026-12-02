"""Critique nba-props, part 5: live out lists against what the box score says happened, both ways. For each team-game with a graded NBA prop
(2026-27), the regulars the history replay counts as out (no minutes; nba_props.vacated, the same rule the fit uses) against the names in
the live note at the last read before tip. Note: the live note lists names only when the stat's fitted r_min or r_use is not 0, so only
pts, ast and pra rows are used.

Usage: UV_PROJECT_ENVIRONMENT=.venv.nosync uv run python scripts/critique-nba-props/missed_outs.py <copy of engine.duckdb>
"""
import sys
from collections import defaultdict
from datetime import datetime
from zoneinfo import ZoneInfo

import duckdb

sys.path.insert(0, "src")
from engine.models import nba_data, nba_props as M  # noqa: E402
from engine.models.props import norm_name  # noqa: E402
from engine.picks.news_props import out_names  # noqa: E402

hist = defaultdict(list)
teams = M.TeamState()
names = {}
truth = {}
for g in nba_data.load():
    for side in ("home", "away"):
        team = g[side]
        rows = [p for p in g["players"] if p["team"] == team]
        for p in rows:
            names[p["id"]] = p["name"]
        played = {p["id"] for p in rows if p["min"] > 0}
        regs = teams.regulars(team)
        _, _, named = M.vacated(regs, regs - played, hist, g["season"])
        if g["season"] == 2027:
            truth[(team, g["date"])] = {norm_name(names[x]) for x in named}
        imp = 112.0
        for p in rows:
            if p["min"] > 0:
                hist[p["id"]].append(M._entry(g["season"], p, imp))
        teams.record(team, played, g["date"])

con = duckdb.connect(sys.argv[1], read_only=True)
east = ZoneInfo("America/New_York")
live = defaultdict(set)
for team, start, news in con.execute("""SELECT team, start_utc, news FROM (SELECT *, row_number() OVER (PARTITION BY team, start_utc ORDER BY ts_utc DESC) rn
                                         FROM prop_evals WHERE sport='NBA' AND outcome IS NOT NULL AND stat IN ('pts','ast','pra')) WHERE rn = 1""").fetchall():
    day = datetime.fromisoformat(start.replace("Z", "+00:00")).astimezone(east).date().isoformat()
    live[(team, day)] = {norm_name(n) for n in out_names(news)}
both = only_box = only_live = 0
ex = []
for k, lv in live.items():
    if k not in truth:
        continue
    tb = truth[k]
    both += len(lv & tb)
    only_box += len(tb - lv)
    only_live += len(lv - tb)
    for n in tb - lv:
        ex.append(f"{n} ({k[0]} {k[1]})")
print(f"   team-games compared: {sum(1 for k in live if k in truth)}; out in both: {both}; out by the box score but not in the live list: {only_box}; "
      f"in the live list but played or not a regular by the box: {only_live}")
print("   examples missed live:", ex[:15])
