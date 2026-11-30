"""Research 30: what the playbook grades right now, per sport, without issuing anything (read-only on a copy).
Usage: grades_now.py <copy.duckdb> [ISO now]"""
import sys
from datetime import datetime, timezone
import duckdb
from engine import config, stale
from engine.picks import playbook as pb

con = duckdb.connect(sys.argv[1], read_only=True)
now = datetime.fromisoformat(sys.argv[2]) if len(sys.argv) > 2 else datetime.now(timezone.utc)
cfg = config.load_config()
for sport in ("NFL", "College", "NBA"):
    st = pb.settings(cfg, sport)
    games, probs = pb.live_games(con, now, sport)
    pb.apply_news(con, games, sport, now)
    checks = pb.load_checks(now, cfg, sport)
    g = pb.grade_all(pb.candidates(games, st, stale.landings(sport, cfg)), st, checks=checks,
                     mover=lambda c: pb.moved_against(con, c, sport, st))
    ab = [c for c in g if c["grade"] in ("A", "B")]
    print(f"{sport}: {len(games)} games, {len(ab)} A/B after one-per-game; tracked market? news pick?")
    for c in ab:
        print("   ", c["market"], c["pick"], round(c["edge"], 3), "tracked" if pb.tracked_market(st, c["market"]) else "staked",
              "NEWS" if c.get("news_pick") else "", (c.get("note") or "")[:90])
