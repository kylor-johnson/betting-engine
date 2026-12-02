"""Stage 1 context: record and closing-line value after the price, per sport, market and slot (sent or tracked), from a read-only DB copy.
Usage: uv run python scripts/critique-review/lane_record.py <path to engine.duckdb copy>"""
import math, sys
import duckdb
from engine.picks.playbook import clv_after_price

con = duckdb.connect(sys.argv[1], read_only=True)
rows = con.execute("""SELECT p.sport, p.market, coalesce(p.slot,'?') slot, coalesce(p.units,0) u, coalesce(p.nominal_units, p.units, 0) nu,
                             g.result, g.profit_units, g.nominal_profit, g.clv_chance, p.price, p.first_seen_utc
                      FROM playbook_picks p LEFT JOIN playbook_grades g USING (pick_key)""").fetchall()
from collections import defaultdict
agg = defaultdict(lambda: {"n": 0, "w": 0, "l": 0, "p": 0, "v": 0, "open": 0, "units": 0.0, "nom": 0.0, "clv": [], "staked": 0})
for sp, mk, slot, u, nu, res, prof, nprof, cc, price, ts in rows:
    k = (sp, mk, "sent" if u and u > 0 else "tracked($0)")
    a = agg[k]; a["n"] += 1
    if res is None: a["open"] += 1; continue
    a[{"W": "w", "L": "l", "P": "p", "V": "v"}[res]] += 1
    a["units"] += prof or 0; a["nom"] += nprof or 0
    c = clv_after_price(mk, cc, price)
    if c is not None: a["clv"].append(c)
print(f"{'sport':8}{'market':11}{'slot':12}{'n':>4}{'open':>5}  record    units  nominal  CLV after price")
for k in sorted(agg):
    a = agg[k]; xs = a["clv"]
    if xs:
        m = sum(xs) / len(xs); sd = math.sqrt(sum((x - m) ** 2 for x in xs) / (len(xs) - 1)) if len(xs) > 1 else float("nan")
        cl = f"{100*m:+.1f}% on {len(xs)} (±{200*sd/math.sqrt(len(xs)):.1f})"
    else:
        cl = "-"
    print(f"{k[0]:8}{k[1]:11}{k[2]:12}{a['n']:>4}{a['open']:>5}  {a['w']}-{a['l']}-{a['p']}{'' if not a['v'] else f' v{a['v']}':4} {a['units']:+6.2f}  {a['nom']:+6.2f}   {cl}")
# teasers: teaser_legs carries no result column; teasers are outside the eight models, so only the leg count is printed
try:
    print("teaser legs stored:", con.execute("SELECT count(*) FROM teaser_legs").fetchone()[0])
except Exception as e:
    print("teaser legs:", type(e).__name__, e)
print("last pick per sport/market:", con.execute("SELECT sport, market, max(first_seen_utc) FROM playbook_picks GROUP BY 1,2 ORDER BY 1,2").fetchall())
