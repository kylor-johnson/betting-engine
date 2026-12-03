"""Direction POV: print each change in Pinnacle's and Wagerhouse's spread for one team's next game (team's own points), to see when a
news-driven move happened. Usage: uv run python scripts/direction/move_path.py <db copy> "<team full name>" <after YYYY-MM-DD>"""
import sys
import duckdb
c = duckdb.connect(sys.argv[1], read_only=True); team = sys.argv[2]
for src in ("pinnacle", "wagerhouse"):
    rows = c.execute("""SELECT ts_utc, start_utc, home, home_spread FROM line_snapshots WHERE source=? AND sport='NFL' AND (home=? OR away=?)
        AND start_utc > ?::TIMESTAMP AND home_spread IS NOT NULL ORDER BY ts_utc""", [src, team, team, sys.argv[3]]).fetchall()
    start = min(r[1] for r in rows); last = None
    print(src, "game", start)
    for ts, st, home, sp in rows:
        if st != start: continue
        v = sp if home == team else -sp
        if v != last: print(f"   {ts:%a %m-%d %H:%M} UTC  {v:+.1f}"); last = v
