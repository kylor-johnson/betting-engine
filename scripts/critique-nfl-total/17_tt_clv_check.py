"""Hand check of team-total closing grades: Colts over 17.5 (-115, close 16.5) and Bengals under 30 (+100, close 30.5) show positive CLV chance."""
import sys, duckdb
con = duckdb.connect(sys.argv[1], read_only=True)
cols = [d[0] for d in con.execute("SELECT * FROM derivative_snapshots LIMIT 0").description]; print(cols)
for home, who, kick in (("Indianapolis Colts", "home", "2026-11-29 18:00"), ("Cincinnati Bengals", "home", "2026-11-29 18:00")):
    rows = con.execute("""SELECT ts_utc, source, line, price_a, price_b FROM derivative_snapshots WHERE home = ? AND market='team_total'
                          AND period='Game' AND description = ? AND ts_utc BETWEEN TIMESTAMP '2026-11-26' AND CAST(? AS TIMESTAMP) ORDER BY ts_utc""",
                       [home, who, kick]).fetchall()
    print(home, who)
    for r in rows[-8:]: print("  ", r)
