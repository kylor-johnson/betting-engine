"""Rebuild this week's NFL side numbers from the scratch database copy (read-only) and print, per game: own margin, Pinnacle fair margin,
gap, the QB inputs (qb_pts used for each team, the engine's QB table and its news entries). Nothing is written or sent."""
from __future__ import annotations

import sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import common  # noqa: E402

common.patch_cache()
import duckdb  # noqa: E402

from engine.models import nfl_qb, script  # noqa: E402
from engine.models.props import TEAM_NAMES  # noqa: E402
from engine.picks import playbook  # noqa: E402

now = datetime.now(timezone.utc) if len(sys.argv) < 2 else datetime.fromisoformat(sys.argv[1]).replace(tzinfo=timezone.utc)
con = duckdb.connect(str(common.DB_COPY), read_only=True)
games, problems = playbook._live_nfl(con, now)
print("problems:", problems)
tab = nfl_qb.table()
typed = playbook.slate_adjustments()
auto, notes = nfl_qb.auto_entries(con, [(g["home"], g["away"], g["kick"]) for g in games], now, typed=typed)
print("typed entries:", [(a.get("game"), a.get("team"), a.get("market"), a.get("points")) for a in typed])
for g in sorted(games, key=lambda g: g["kick"]):
    gap = g["own_margin"] - g["mkt_margin"]
    print(f"\n{g['away']} at {g['home']} {g['kick']:%a %m-%d %H:%M}Z  WH home {g['wh_spread']:+g}  own margin {g['own_margin']:+.2f}  mkt {g['mkt_margin']:+.2f}  gap {gap:+.2f}"
          f"{'  CHECK' if abs(gap) > 3 else ''}")
    for t in (g["home"], g["away"]):
        v = tab.get(TEAM_NAMES.get(t)) or {}
        print(f"   {t}: starter {v.get('starter')} worth {v.get('points')} over {v.get('backup')}; usual {(v.get('usual') or {}).get('name')}")
    for a in auto:
        if a["game"] == f"{g['away']} at {g['home']}":
            print(f"   auto {a['team']} {a['market']} {a['points']:+g} fresh={a['fresh']} first={a['first_news']} :: {a['reason'][:140]}")
    msgs = []
    gg = [dict(g)]
    msgs = playbook.apply_news(con, gg, "NFL", now)
    for n in gg[0].get("news", []):
        print("   news:", n[:200])
    print(f"   adj_margin {gg[0].get('adj_margin', 0):+.2f}")
