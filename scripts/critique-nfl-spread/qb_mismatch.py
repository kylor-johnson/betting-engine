"""How the live qb_pts input differs from what the model was trained on. History (nfl_qb.game_values): qb_pts > 0 for every game where
the actual starter is not the season's established starter (60%+ of earlier starts), INCLUDING a backup's 2nd, 3rd... start. Live
(_live_nfl): qb_pts > 0 only when a typed or engine entry of 2.5+ points says the current starter (the last game's starter) is out.
Prints the qb_pts coefficient (points per point of qb_pts) and, for this week's teams starting a non-usual QB, what history would have used."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import common
common.patch_cache()
from engine.models import nfl_qb, script

rows = common.rows()
m = script.fit_live(rows)
coef, mu, sd = m
for name, c, s in zip(script.FEATURES, coef[1:], sd):
    print(f"{name:14s} per unit {c / s:+.3f}")
tab = nfl_qb.table()
print()
for team, v in sorted(tab.items()):
    if v.get("usual"):
        print(f"{team}: current {v['starter']}, usual {v['usual']['name']} ({v['usual']['starts']} starts); history-style qb_pts = {v['usual']['points']}")
# How common: share of historical qb_pts>0 team-games that were the backup's 2nd+ straight start
import collections
gv = nfl_qb.game_values()
g = common.games_csv()
prev = {}
first = later = 0
for gid in sorted(gv, key=lambda k: (g[k[0]]["gameday"], k[0])):
    pass
seq = collections.defaultdict(list)
for (gid, team), v in gv.items():
    r = g[gid]
    side = "home" if r["home_team"] == team else "away"
    seq[(r["season"], team)].append((r["gameday"], r[f"{side}_qb_id"]))
for k, lst in seq.items():
    lst.sort()
    last_qb = None
    for d, q in lst:
        if q == last_qb:
            later += 1
        else:
            first += 1
        last_qb = q
print(f"\nhistory starter-out team-games: {first + later}; of them a repeat start by the same replacement (not seen live as out): {later}")
