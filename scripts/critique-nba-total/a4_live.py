"""Critique nba-total, step 4: the live record and hand checks. Reads a COPY of engine.duckdb (path in argv[1]), read-only.

1. Re-derive own_line for live NBA total / team-total picks from the box scores on disk before the pick's day (same as _live_nba).
2. Live analogue of V5: Pinnacle's first stored total vs its last stored total before tip, and whether our own number pointed that way.
3. Over share of all logged NBA total and team-total candidates, and the mean own - market gap.
"""
from __future__ import annotations

import statistics as st
import sys
from datetime import date, datetime, timezone
from zoneinfo import ZoneInfo

import duckdb

from engine.models import nba_script, nba_data
from engine.models.script import predict
from engine.models.nba_props import NAME_TO_ABBR

con = duckdb.connect(sys.argv[1], read_only=True)
east = ZoneInfo("America/New_York")
games = nba_data.load()
print("latest box score on disk:", max(g["date"] for g in games))

picks = con.execute("""SELECT p.first_seen_utc, p.game, p.market, p.side, p.own_line, p.market_line, p.our_line, p.line, p.kickoff_utc
                       FROM playbook_picks p WHERE sport='NBA' AND market IN ('total','team_total') ORDER BY 1""").fetchall()
cache = {}
for ts, game, market, side, own, mkt, ours, line, kick in picks:
    d = kick.replace(tzinfo=timezone.utc).astimezone(east).date()
    if d not in cache:
        # rebuild using only games before day d (the live path at that time would have had these, at best)
        import engine.models.nba_data as nd
        keep = [g for g in games if g["date"] < d.isoformat()]
        orig = nd.load
        nd.load = lambda keep=keep: keep
        state = {}
        rows = nba_script.build(state=state)
        nd.load = orig
        cache[d] = (state, nba_script.fit_live(rows), max(r["season"] for r in rows))
    state, model, season = cache[d]
    away, home = game.split(" at ")
    ha, aa = NAME_TO_ABBR.get(home), NAME_TO_ABBR.get(away)
    # market implied team points from the stored market_line can't be split without the spread; implied is not a model feature
    oh = predict(model, nba_script.vector(nba_script.live_row(state, season, ha, aa, 1, 0.0, d)))
    oa = predict(model, nba_script.vector(nba_script.live_row(state, season, aa, ha, 0, 0.0, d)))
    ld = state["last_day"]
    b2b = {t: int(ld.get(t) is not None and (d - ld[t]).days == 1) for t in (ha, aa)}
    mine = oh + oa if market == "total" else (oh if side.startswith("home") else oa)
    print(f"{d} {game[:40]:40s} {market:10s} {side:10s} stored own {own:6.1f} re-derived {mine:6.1f}  market {mkt:6.1f} ours {ours:6.1f} WH {line:g} b2b {b2b}")

# live analogue of V5 (Pinnacle first vs last stored total before tip)
rows = con.execute("""SELECT event_id, ts_utc, total, start_utc FROM line_snapshots WHERE source='pinnacle' AND sport='NBA' AND total IS NOT NULL
                      AND ts_utc < start_utc ORDER BY ts_utc""").fetchall()
first, last = {}, {}
for eid, ts, tot, start in rows:
    first.setdefault(eid, (ts, tot))
    last[eid] = (ts, tot)
own = dict(con.execute("""SELECT event_id, arg_min(own_value, first_seen_utc) FROM playbook_candidates WHERE sport='NBA' AND market='total'
                          GROUP BY 1""").fetchall())
mv = []
for eid, (ts0, t0) in first.items():
    if eid in own and eid in last and last[eid][0] > ts0:
        o = own[eid]
        if abs(o - t0) >= 3:
            mv.append((last[eid][1] - t0) * (1 if o > t0 else -1))
if mv:
    print(f"\nlive: games with own vs Pinnacle first total >= 3 apart: {len(mv)}; mean Pinnacle move our way {st.mean(mv):+.2f} "
          f"(se {st.pstdev(mv)/len(mv)**0.5:.2f}); our way {sum(m>0 for m in mv)}, against {sum(m<0 for m in mv)}, none {sum(m==0 for m in mv)}")

for m in ("total", "team_total"):
    r = con.execute("""SELECT count(*), avg(CASE WHEN side LIKE '%over' THEN 1 ELSE 0 END), avg(own_value - market_value),
                       count(DISTINCT event_id) FROM playbook_candidates WHERE sport='NBA' AND market=?""", [m]).fetchone()
    print(f"candidates {m}: n {r[0]} over share {r[1]:.0%} mean own-market {r[2]:+.2f} games {r[3]}")
g = con.execute("""SELECT count(*), sum(CASE WHEN result='W' THEN 1 ELSE 0 END), sum(CASE WHEN result='L' THEN 1 ELSE 0 END), sum(profit_units),
                   sum(nominal_profit), avg(clv_chance), count(clv_chance) FROM playbook_picks p JOIN playbook_grades g USING(pick_key)
                   WHERE sport='NBA' AND market IN ('total','team_total')""").fetchone()
print("live graded:", g)
