"""NFL total candidates: schema, over/under lean of own vs market, and outcomes (one row per game, last read before kickoff)."""
import sys, math, duckdb
con = duckdb.connect(sys.argv[1], read_only=True)
def q(s, p=None):
    r = con.execute(s, p or []); cols = [d[0] for d in r.description]
    return cols, r.fetchall()
cols, _ = q("SELECT * FROM playbook_candidates LIMIT 0"); print(cols)
cols, rows = q("SELECT market, count(*), count(DISTINCT event_id), min(first_seen_utc), max(last_seen_utc), count(outcome) FROM playbook_candidates WHERE sport='NFL' GROUP BY 1")
print(rows)
# game totals: one row per game (the over row), own - market at first and last read, outcome - market
for mk in ("total", "team_total"):
    cols, rows = q(f"""SELECT event_id, game, side, kickoff_utc, own_value, market_value, last_own_value, last_market_value, outcome
                      FROM playbook_candidates WHERE sport='NFL' AND market='{mk}' AND side LIKE '%over' ORDER BY kickoff_utc""")
    rows = [r[:6] + ((r[6] if r[6] is not None else r[4]), (r[7] if r[7] is not None else r[5])) + r[8:] for r in rows]
    n = len(rows); g = [r for r in rows if r[8] is not None]
    d_first = [r[4] - r[5] for r in rows]; d_last = [r[6] - r[7] for r in rows]
    print(f"\n{mk}: {n} rows, {len(g)} graded; mean own-market first {sum(d_first)/n:+.2f}, last {sum(d_last)/n:+.2f}; own>market at last read {sum(d>0 for d in d_last)}/{n}")
    if g:
        mo = [r[8] - r[7] for r in g]
        print(f"  graded: mean outcome-market(last) {sum(mo)/len(g):+.2f} (sd {math.sqrt(sum(x*x for x in mo)/len(g)):.1f}); mean own-market(last) {sum(r[6]-r[7] for r in g)/len(g):+.2f}")
        xs = [r[6] - r[7] for r in g]; ys = mo
        mx, my = sum(xs)/len(xs), sum(ys)/len(ys)
        sxx = sum((x-mx)**2 for x in xs); b = sum((x-mx)*(y-my) for x, y in zip(xs, ys))/sxx
        se = math.sqrt(sum((y-my-b*(x-mx))**2 for x, y in zip(xs, ys))/(len(xs)-2)/sxx)
        print(f"  slope (outcome-market) on (own-market): {b:+.2f} ± {se:.2f}")
        for thr in (2, 3, 4):
            w = sum(1 for x, y in zip(xs, ys) if abs(x) >= thr and y != 0 and (x > 0) == (y > 0)); l = sum(1 for x, y in zip(xs, ys) if abs(x) >= thr and y != 0 and (x > 0) != (y > 0))
            ov = sum(1 for x in xs if x >= thr); un = sum(1 for x in xs if x <= -thr)
            print(f"  |own-market| >= {thr}: {w}-{l} vs Pinnacle's number (over side {ov}, under side {un})")
    if mk == "total":
        for r in rows: print("   ", str(r[3])[:16], r[1][:40], f"own {r[6]:.1f} mkt {r[7]:.1f} d {r[6]-r[7]:+.1f} out {r[8]}")
