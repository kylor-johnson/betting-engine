"""Research 30: live graded picks by edge bucket, one-scale CLV after the price. Read-only. Usage: edge_buckets.py <copy>"""
import math, sys
import duckdb
from engine.picks import playbook as pb
con = duckdb.connect(sys.argv[1], read_only=True)
rows = con.execute("""SELECT p.sport, p.market, p.edge, p.price, g.clv_chance, g.result, g.profit_units FROM playbook_picks p
                      JOIN playbook_grades g USING (pick_key) WHERE g.result IS NOT NULL AND p.market <> 'prop'""").fetchall()
for label, lo, hi in (("edge 3-5%", 0, 0.05), ("edge 5%+", 0.05, 1)):
    sel = [r for r in rows if lo <= r[2] < hi]
    xs = [pb.clv_after_price(m, c, pr) for _, m, _, pr, c, _, _ in sel if c is not None]
    m = sum(xs) / len(xs); se = 2 * math.sqrt(sum((x - m) ** 2 for x in xs) / (len(xs) - 1) / len(xs))
    w = sum(r[5] == "W" for r in sel); l = sum(r[5] == "L" for r in sel)
    print(f"{label}: {len(sel)} picks, {w}-{l}, units {sum(r[6] for r in sel):+.2f}, CLV after price {100*m:+.1f}% (±{100*se:.1f}) on {len(xs)}, beat close {sum(x>0 for x in xs)}/{len(xs)}")
