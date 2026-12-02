"""Which games get a forecast wind in the live wind_forecasts table (domes and retractable roofs should get none or be ignored)."""
import sys, duckdb
con = duckdb.connect(sys.argv[1], read_only=True)
print([d[0] for d in con.execute("SELECT * FROM wind_forecasts LIMIT 0").description])
for r in con.execute("""SELECT w.event_id, any_value(l.home), arg_max(w.wind_mph, w.ts_utc), max(w.ts_utc) FROM wind_forecasts w
                        LEFT JOIN (SELECT DISTINCT event_id, home FROM line_snapshots WHERE sport='NFL') l USING (event_id)
                        GROUP BY 1 ORDER BY 4 DESC LIMIT 40""").fetchall():
    print(r)
