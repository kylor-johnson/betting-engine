"""Read-only query helper on a scratch copy of the engine database (critique cfb-total, Dec 2 2026)."""
import sys, duckdb
db = sys.argv[1]
con = duckdb.connect(db, read_only=True)
for q in sys.argv[2:]:
    r = con.execute(q)
    cols = [d[0] for d in r.description]
    print(" | ".join(cols))
    for row in r.fetchall():
        print(" | ".join(str(x) for x in row))
    print()
