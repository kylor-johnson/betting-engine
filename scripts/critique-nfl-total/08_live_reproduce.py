"""Reproduce the live NFL game dicts on the database copy and decompose own_total (form part, wind part)."""
import sys
from datetime import datetime, timezone
import duckdb
from engine.picks import playbook
from engine.models import script
con = duckdb.connect(sys.argv[1], read_only=True)
now = datetime(2026, 12, 2, 21, 0, tzinfo=timezone.utc)
games, problems = playbook._live_nfl(con, now)
print("problems", problems[:5])
for g in sorted(games, key=lambda g: g["kick"]):
    print(f"{g['kick']:%m-%d %H:%M} {g['away'][:14]:14s} at {g['home'][:14]:14s} own {g['own_away']:.1f}+{g['own_home']:.1f}={g['own_total']:.1f}  mkt {g['mkt_total']:.2f}  d {g['own_total']-g['mkt_total']:+.1f}  WH {g['wh_total']}")
