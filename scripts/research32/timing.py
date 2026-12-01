"""Research 32: closing-line value after the price by how early the pick was first issued (all playbook picks, staked and tracked), and the
paper lanes the same way. Read-only on a COPY. Usage: ... python scripts/research32/timing.py /path/to/copy.duckdb"""
import sys
import duckdb
sys.path.insert(0, "src")
from engine.picks import playbook as pb
c = duckdb.connect(sys.argv[1], read_only=True)
rows = c.execute("""select p.sport, p.market, p.price, g.clv_chance, date_diff('minute', p.first_seen_utc, p.kickoff_utc)/60.0 h
                    from playbook_picks p join playbook_grades g using (pick_key) where g.clv_chance is not null and p.market <> 'prop'""").fetchall()
B = [(0, 6), (6, 24), (24, 72), (72, 999)]
for sport in ("NFL", "College", "NBA", "all"):
    out = []
    for lo, hi in B:
        v = [pb.clv_after_price(m, cc, pr) for s, m, pr, cc, h in rows if (sport == "all" or s == sport) and lo <= h < hi]
        v = [x for x in v if x is not None]
        if v:
            mu = sum(v) / len(v); sd = (sum((x - mu) ** 2 for x in v) / max(1, len(v) - 1)) ** .5
            out.append(f"{lo}-{hi}h: {mu:+.3f} ±{2*sd/len(v)**.5:.3f} (n {len(v)})")
    print(f"{sport:8s}", " | ".join(out))
