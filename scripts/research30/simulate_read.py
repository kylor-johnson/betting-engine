"""Research 30: run one playbook pass per sport on a COPY of the database with the live config, sending nothing.
Shows whether decision 0044's tracked ($0) picks are issued and saved. Usage: simulate_read.py <copy.duckdb> [ISO now]"""
import sys
from datetime import datetime, timezone
import duckdb
from engine import config
from engine.picks import playbook

db = sys.argv[1]
now = datetime.fromisoformat(sys.argv[2]) if len(sys.argv) > 2 else datetime.now(timezone.utc)
cfg = config.load_config()
con = duckdb.connect(db)
before = con.execute("SELECT count(*) FROM playbook_picks").fetchone()[0]
for sport in ("NFL", "College", "NBA"):
    out, card = playbook.run(cfg, {}, con, now, send=False, props_ctx=None, sport=sport)
    for line in out:
        if "failed" in line or "PROBLEM" in line:
            print(sport, "LOG:", line[:200])
rows = con.execute("""SELECT sport, market, pick, grade, round(edge,3), units, dollars, paper_reason FROM playbook_picks
                      ORDER BY first_seen_utc DESC LIMIT ?""", [con.execute("SELECT count(*) FROM playbook_picks").fetchone()[0] - before]).fetchall()
print(f"new picks written: {len(rows)}")
for r in rows:
    print(r)
print("alerts saved as paper:", con.execute("SELECT count(*) FROM alerts_sent WHERE kind='paper' AND ts_utc >= ?", [now.replace(tzinfo=None)]).fetchone())
