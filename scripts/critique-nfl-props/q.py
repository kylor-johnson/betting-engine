import sys, duckdb
con = duckdb.connect(sys.argv[1], read_only=True)
for q in sys.argv[2:]:
    r = con.execute(q); print([d[0] for d in r.description])
    for row in r.fetchall(): print(row)
    print('---')
