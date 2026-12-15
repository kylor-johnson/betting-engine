"""Research 42: one live CBB collect into a throwaway database, to check rotation matching between Wagerhouse and Pinnacle."""
from datetime import datetime, timezone
import duckdb
from engine import config
from engine.odds import cbb_log
from engine.odds.wagerhouse import Wagerhouse

env = config.load_env()
now = datetime.now(timezone.utc)
rows, problems = cbb_log.collect(Wagerhouse(env["WAGERHOUSE_USER"], env["WAGERHOUSE_PASSWORD"]), now)
con = duckdb.connect()
print(cbb_log.store(con, rows, problems, now, "read"))
for r in con.execute("""SELECT w.rot, w.away, w.home, p.away, p.home, w.home_spread, p.home_spread, w.total, p.total, p.spread_limit
  FROM cbb_lines w JOIN cbb_lines p ON w.rot = p.rot AND w.source='wagerhouse' AND p.source='pinnacle'
  AND abs(epoch(w.start_utc) - epoch(p.start_utc)) < 3600*3 ORDER BY w.rot""").fetchall(): print(r)
print(con.execute("SELECT source, count(*), count(rot) FROM cbb_lines GROUP BY 1").fetchall())
