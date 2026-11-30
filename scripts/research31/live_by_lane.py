"""Research 31: live playbook record by sport and market from a COPY of the database (read-only), own read before the research notes.
Record at the grade's size, closing-line value after the price on one scale (playbook.clv_one_scale) with its 2-SE range, and the
share of picks with a Pinnacle close. Usage: uv run python scripts/research31/live_by_lane.py <copy.duckdb>"""
import sys
import duckdb
from engine.picks import playbook

con = duckdb.connect(sys.argv[1], read_only=True)
print("| Sport | Market | Picks | Graded W-L-P | Units at grade size | CLV after price (±2SE) on n | Staked picks |")
for sport, market in con.execute("SELECT DISTINCT sport, market FROM playbook_picks ORDER BY 1, 2").fetchall():
    n, staked = con.execute("SELECT count(*), count(*) FILTER (WHERE units > 0) FROM playbook_picks WHERE sport=? AND market=?", [sport, market]).fetchone()
    w, l, p, u = con.execute("""SELECT count(*) FILTER (WHERE result='W'), count(*) FILTER (WHERE result='L'), count(*) FILTER (WHERE result='P'),
                                coalesce(sum(nominal_profit), 0) FROM playbook_grades g JOIN playbook_picks p USING (pick_key)
                                WHERE p.sport=? AND p.market=?""", [sport, market]).fetchone()
    m, cn, rng = playbook.clv_one_scale(con, "p.sport = ? AND p.market = ?", [sport, market])
    lk = playbook.luck_units(con, "p.sport = ? AND p.market = ?", [sport, market])
    clv = "n/a" if m is None else f"{100*m:+.1f}% (±{100*(rng or 0):.1f}) on {cn}"
    print(f"| {sport} | {market} | {n} | {w}-{l}-{p} | {u:+.2f} (luck ±{lk:.2f}) | {clv} | {staked} |")
