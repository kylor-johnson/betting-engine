"""Pinnacle and Wagerhouse totals for the live candidate games vs nflverse closing totals (is the market reference right?)."""
import sys, duckdb, csv
from engine import config
con = duckdb.connect(sys.argv[1], read_only=True)
cols = [d[0] for d in con.execute("SELECT * FROM line_snapshots LIMIT 0").description]; print(cols)
rows = con.execute("""SELECT event_id, game, kickoff_utc, market_value, last_market_value FROM playbook_candidates
                      WHERE sport='NFL' AND market='total' AND side='over' ORDER BY kickoff_utc""").fetchall()
gm = {}
for r in csv.DictReader(open(config.DATA / "raw" / "nflverse_games.csv")):
    if r["season"] == "2026": gm[(r["gameday"], r["home_team"])] = r
print("nflverse 2026 max week with score:", max(int(r["week"]) for r in gm.values() if r["result"]), "max week listed", max(int(r["week"]) for r in gm.values()))
for eid, game, ko, mv, lmv in rows:
    snaps = con.execute("""SELECT source, arg_max(total, ts_utc), arg_max(over_price, ts_utc), arg_max(under_price, ts_utc), max(ts_utc)
                           FROM line_snapshots WHERE event_id=? AND total IS NOT NULL AND ts_utc < ? GROUP BY 1""", [eid, ko]).fetchall()
    print(str(ko)[:16], game[:42], "cand mkt", round(mv, 2), round(lmv or mv, 2), "|", "; ".join(f"{s} {t} ({o}/{u})" for s, t, o, u, _ in snaps))
