"""Live NFL total and team-total picks, grades and candidates, from a read-only copy of the database."""
import sys, duckdb
con = duckdb.connect(sys.argv[1], read_only=True)
def q(s):
    r = con.execute(s); cols = [d[0] for d in r.description]
    return "\n".join([" | ".join(cols)] + [" | ".join(str(x) for x in row) for row in r.fetchall()])
print(q("""SELECT p.first_seen_utc, p.game, p.market, p.pick, p.price, p.grade, round(p.edge,3) edge, round(p.price_edge,3) pe, round(p.our_line,2) ours,
           round(p.market_line,2) mkt, round(p.own_line,2) own, p.units, p.dollars, p.blend_weight bw, p.slot, p.dont_bet_past dbp,
           g.result, g.profit_units, g.nominal_profit nom, g.pinnacle_close pclose, g.clv_points, round(g.clv_chance,3) clvc, g.home_score+g.away_score tot
    FROM playbook_picks p LEFT JOIN playbook_grades g USING (pick_key)
    WHERE p.sport='NFL' AND p.market IN ('total','team_total') ORDER BY p.first_seen_utc"""))
