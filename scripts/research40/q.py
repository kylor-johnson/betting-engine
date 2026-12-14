"""Tiny read-only query helper for research 40: prints a query as a table. Reads a COPY of the database (path in R40_DB)."""
import os, sys, duckdb
DB = os.environ.get("R40_DB", "/private/tmp/claude-501/s/100019774370/scratchpad/engine.duckdb")
def con():
    return duckdb.connect(DB, read_only=True)
def show(sql, args=None, c=None):
    c = c or con()
    cur = c.execute(sql, args or [])
    cols = [d[0] for d in cur.description]
    rows = cur.fetchall()
    w = [max(len(str(x)) for x in [h] + [r[i] for r in rows]) for i, h in enumerate(cols)]
    w = [min(x, 60) for x in w]
    print(" | ".join(h.ljust(w[i]) for i, h in enumerate(cols)))
    for r in rows:
        print(" | ".join(str(v)[:60].ljust(w[i]) for i, v in enumerate(r)))
    print(f"({len(rows)} rows)")
if __name__ == "__main__":
    show(sys.argv[1])
