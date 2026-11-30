"""Research 30: live picks per lane, one-scale closing-line value after the price (playbook.clv_after_price), record and units.
Read-only. Usage: live_clv.py <copy.duckdb>"""
import math
import sys
import duckdb
from engine.picks import playbook as pb

con = duckdb.connect(sys.argv[1], read_only=True)
rows = con.execute("""SELECT p.sport, p.market, p.price, p.units, g.result, g.profit_units, g.clv_chance, p.price_edge, p.edge
                      FROM playbook_picks p JOIN playbook_grades g USING (pick_key) WHERE g.result IS NOT NULL""").fetchall()
groups = {}
for sp, m, price, u, res, pu, cc, pe, e in rows:
    lane = (sp, "props" if m == "prop" else ("team totals" if m == "team_total" else "sides+totals"))
    groups.setdefault(lane, []).append((price, res, pu, pb.clv_after_price(m, cc, price), pe, e))
print("| Sport | Market | Graded | W-L | Units | CLV after price (±2se), n | beat close | avg price part |")
for k in sorted(groups):
    g = groups[k]
    w = sum(r == "W" for _, r, *_ in g); l = sum(r == "L" for _, r, *_ in g)
    xs = [x for *_, x, pe, e in [(a, b, c, d, pe, e) for a, b, c, d, pe, e in g] if x is not None]
    xs = [t[3] for t in g if t[3] is not None]
    pes = [t[4] for t in g if t[4] is not None]
    m = sum(xs) / len(xs) if xs else None
    se = 2 * math.sqrt(sum((x - m) ** 2 for x in xs) / (len(xs) - 1) / len(xs)) if len(xs) > 1 else None
    print(f"| {k[0]} | {k[1]} | {len(g)} | {w}-{l} | {sum(t[2] or 0 for t in g):+.2f} | "
          f"{'n/a' if m is None else f'{100*m:+.1f}% (±{100*se:.1f}), {len(xs)}'} | {sum(x > 0 for x in xs)}/{len(xs)} | "
          f"{'n/a' if not pes else f'{100*sum(pes)/len(pes):+.1f}%'} |")
