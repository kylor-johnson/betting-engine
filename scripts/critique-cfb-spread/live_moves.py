"""Critique of cfb-spread: does Pinnacle move toward the college script's own side number after we first see a game? (live, Nov 23 on)
Every college side candidate (one per game) and every staked side pick. usage: live_moves.py <copy of engine.duckdb>"""
import math
import sys

import duckdb

con = duckdb.connect(sys.argv[1], read_only=True)


def stats(xs):
    n = len(xs)
    m = sum(xs) / n
    sd = math.sqrt(sum((x - m) ** 2 for x in xs) / (n - 1))
    return f"n={n} mean={m:+.2f} se={sd / math.sqrt(n):.2f}"


rows = con.execute("""SELECT own_value, market_value, last_market_value, outcome FROM playbook_candidates
                      WHERE sport='College' AND market='side' AND last_market_value IS NOT NULL""").fetchall()
for thr in (0, 3, 5):
    mv = [(lm - m) * (1 if o > m else -1) for o, m, lm, _ in rows if abs(o - m) >= thr]
    print(f"candidates gap {thr}+: Pinnacle move toward own (home margin pts): {stats(mv)}")
# result vs the last market number seen, in the model's direction
res = [(y - lm) * (1 if o > lm else -1) for o, m, lm, y in rows if y is not None and abs(o - lm) >= 3]
print("candidates gap 3+ at last market: W-L", sum(r > 0 for r in res), "-", sum(r < 0 for r in res))
# staked side picks: Pinnacle fair line at issue vs Pinnacle close, toward the pick
pk = con.execute("""SELECT p.pick, p.side, p.market_line, g.pinnacle_close, p.line, g.result, p.price_edge, p.edge
                    FROM playbook_picks p JOIN playbook_grades g USING (pick_key)
                    WHERE p.sport='College' AND p.market='side' AND g.pinnacle_close IS NOT NULL""").fetchall()
mv = [(ml - c) * (1 if s == "home" else -1) for _, s, ml, c, *_ in pk]
print("staked side picks: Pinnacle (fair, at issue) to Pinnacle close, toward the pick (pts):", stats(mv))
print("staked side picks: average edge claimed", round(sum(r[7] for r in pk) / len(pk), 3), "of which price", round(sum(r[6] for r in pk) / len(pk), 3))
all_p = con.execute("""SELECT avg(edge), avg(price_edge), count(*) FROM playbook_picks WHERE sport='College' AND market='side'""").fetchone()
print("all 20 side picks: avg edge, avg price edge, n", all_p)
