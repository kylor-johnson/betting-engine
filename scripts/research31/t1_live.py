"""Research 31: run the College live-games pass (with T1) on a COPY of the database, read-only, and show what T1 would price.
Usage: uv run python scripts/research31/t1_live.py <copy.duckdb>"""
import sys, time
from datetime import datetime, timezone
import duckdb
from engine.picks import playbook, paper_lanes
from engine import config

con = duckdb.connect(sys.argv[1], read_only=True)
now = datetime.now(timezone.utc)
t = time.time()
games, problems = playbook._live_college(con, now)
print(f"college games priced: {len(games)} in {time.time() - t:.1f}s; problems: {len(problems)}")
g1 = [g for g in games if g.get("t1")]
print("games with t1:", len(g1), "level/n:", (g1[0]["t1"]["level"], g1[0]["t1"]["n"]) if g1 else None)
tt = sum(1 for g in games for w in ("home", "away") if g.get(f"wh_tt_{w}"))
ttp = sum(1 for g in games for w in ("home", "away") if g.get(f"mkt_tt_{w}") is not None)
print("Wagerhouse team totals posted:", tt, " with a Pinnacle team total:", ttp)
cands = paper_lanes.t1_cands(games)
print("T1 candidates (sides):", len(cands))
cfg = config.load_config()
st = playbook.settings(cfg, "College")
print("all T1 candidates at min_edge -1:", [ (c[1], c[2], c[3], round(x["edge"],3)) for c in cands for x in paper_lanes.t1_picks([c], g1[0]["t1"]["level"], st["weights"]["team_total"], st["check_points"]["team_total"], -1)])
picks = paper_lanes.t1_picks(cands, g1[0]["t1"]["level"] if g1 else 0, st["weights"]["team_total"], st["check_points"]["team_total"], st["min_edge"]["team_total"])
print("T1 picks that would freeze now:", len(picks))
for p in picks[:10]:
    print(" ", {k: p[k] for k in p if k in ("game", "side", "line", "price", "edge", "our", "market")})
