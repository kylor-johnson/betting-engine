"""All NFL total candidates (both sides), one value per game: is there an over lean once selection by side is removed?"""
import sys, math, duckdb
con = duckdb.connect(sys.argv[1], read_only=True)
for mk in ("total", "team_total"):
    rows = con.execute(f"""SELECT event_id, any_value(game), min(kickoff_utc), string_agg(side, ','), any_value(coalesce(last_own_value, own_value)),
                                  any_value(coalesce(last_market_value, market_value)), any_value(outcome), count(*)
                           FROM playbook_candidates WHERE sport='NFL' AND market='{mk}' GROUP BY event_id {"" if mk=="total" else ", split_part(side,'_',1)"} ORDER BY 3""").fetchall()
    d = [r[4] - r[5] for r in rows]
    print(f"{mk}: {len(rows)} games/teams; own>market {sum(x>0 for x in d)}/{len(d)}; mean own-market {sum(d)/len(d):+.2f}; sides logged: {sorted(set(r[3] for r in rows))}")
    g = [r for r in rows if r[6] is not None]
    if g:
        ys = [r[6] - r[5] for r in g]
        print(f"  graded {len(g)}: mean outcome-market {sum(ys)/len(g):+.2f}, own-market {sum(r[4]-r[5] for r in g)/len(g):+.2f}")
    for r in rows:
        print(f"   {str(r[2])[:16]} {r[1][:44]:44s} sides {r[3]:22s} own {r[4]:.1f} mkt {r[5]:.1f} d {r[4]-r[5]:+.1f} out {r[6]}")
# how many NFL games had a total posted vs logged as candidates: the log is only the graded (shown) candidates?
print(con.execute("SELECT grade, count(*) FROM playbook_candidates WHERE sport='NFL' AND market='total' GROUP BY 1").fetchall())
