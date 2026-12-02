"""Plays per team-game (garbage time removed, CFBD advanced) and points by season: the 2023 clock rule. Read-only."""
import json
from engine import config
from engine.models import college_script as cs
from engine.models.script import predict, ridge
for y in range(2021, 2027):
    rows = json.loads((config.DATA / "raw" / "cfbd" / f"cfbd_adv_{y}.json").read_text())
    pl = [r["offense"]["plays"] for r in rows if (r.get("offense") or {}).get("plays")]
    print(y, f"plays/team-game {sum(pl)/len(pl):.1f}  n={len(pl)}")
rows = cs.build(); use = cs._usable(rows)
live = cs.fit_live(rows)
print("live fit (all seasons) mean residual (actual - model) per season, team-games:")
for s in sorted({r["season"] for r in use}):
    te = [r for r in use if r["season"] == s]
    print(s, f"{sum(r['points'] - predict(live, cs.vector(r)) for r in te)/len(te):+.2f}  (x2 per game)  n={len(te)}")
