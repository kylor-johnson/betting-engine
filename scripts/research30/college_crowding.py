"""Research 30: on the current college slate, would a tracked ($0) team total win the one-per-game slot over a staked side or total?
Grades every candidate on its own (no one-per-game), then compares with grade_all's choice. Read-only. Usage: college_crowding.py <copy>"""
import sys
from datetime import datetime, timezone
import duckdb
from engine import config, stale
from engine.picks import playbook as pb

con = duckdb.connect(sys.argv[1], read_only=True)
now = datetime.fromisoformat(sys.argv[2]) if len(sys.argv) > 2 else datetime.now(timezone.utc)
cfg = config.load_config()
st = pb.settings(cfg, "College")
games, _ = pb.live_games(con, now, "College")
pb.apply_news(con, games, "College", now)
checks = pb.load_checks(now, cfg, "College")
cands = pb.candidates(games, st, stale.landings("College", cfg))
single = [g for c in cands for g in pb.grade_all([c], st, checks=checks) if g["grade"] in ("A", "B")]
chosen = {c["event_id"]: c for c in pb.grade_all(cands, st, checks=checks) if c["grade"] in ("A", "B")}
by = {}
for c in single:
    by.setdefault(c["event_id"], []).append(c)
for eid, cs in by.items():
    kinds = sorted({c["market"] for c in cs})
    ch = chosen.get(eid)
    print(cs[0]["game"], "| B candidates:", kinds, "| chosen:", ch and ch["market"], ch and round(ch["edge"], 3),
          "| tracked chosen over staked" if ch and pb.tracked_market(st, ch["market"]) and any(not pb.tracked_market(st, c["market"]) for c in cs) else "")
