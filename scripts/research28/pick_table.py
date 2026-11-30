"""Research 28 appendix: one row per staked pick and teaser ticket (markdown). Read-only; run on a COPY of engine.duckdb.
Kylor's action comes from the generated docs/lanes/TRACKER.md ("You" column), matched on sport + pick text.
Usage: uv run python scripts/research28/pick_table.py /path/to/copy/engine.duckdb > table.md"""
import sys
from pathlib import Path

import duckdb

c = duckdb.connect(sys.argv[1], read_only=True)
you = {}
for ln in Path("docs/lanes/TRACKER.md").read_text().splitlines():
    p = [x.strip() for x in ln.split("|")]
    if len(p) > 9 and p[2] in ("NFL", "NBA", "College"):
        you[(p[2], p[3])] = p[8]
CHECK = {"NFL": {"side": 3, "total": 4, "team_total": 4}, "NBA": {"side": 4, "total": 6, "team_total": 5}, "College": {"side": 6, "total": 7, "team_total": 6}}
NOTES = {"Tennessee Titans +15": "CHECK cleared on \"nothing else found\" (playbook: nothing found is a hold)",
         "Oklahoma City Thunder -13": "+2.5 pts of news from an adjustment the agent itself called not a reason (Pass)"}


def dec(pr):
    return 1 + (pr / 100 if pr > 0 else 100 / -pr)


print("| Day (UTC) | Sport | Pick | Price | Hrs before | Edge | Price part | Handicap part | Method | Result | Units | CLV after price | Kylor |")
print("|---|---|---|---|---|---|---|---|---|---|---|---|---|")
for r in c.execute("""select p.first_seen_utc, p.sport, p.market, p.pick, p.price, date_diff('minute', p.first_seen_utc, p.kickoff_utc)/60.0, p.edge,
                      p.price_edge, p.own_line, p.market_line, g.result, g.profit_units, g.clv_chance
                      from playbook_picks p left join playbook_grades g using (pick_key) where p.units > 0 order by p.first_seen_utc""").fetchall():
    t, sp, m, pick, pr, hrs, edge, pe, own, mkt, res, pu, cc = r
    if cc is not None and m in ("side", "total"):
        cc = 0.5 + cc - 1 / dec(pr)
    ok = "followed"
    if m != "prop" and own is not None and abs(own - mkt) > CHECK[sp][m]:
        ok = "CHECK-cleared"
    ok = NOTES.get(pick, ok)
    hp = "" if pe is None else f"{100 * (edge - pe):+.1f}%"
    print(f"| {t:%m-%d %H:%M} | {sp} | {pick} | {pr:+.0f} | {hrs:.0f} | {100*edge:.1f}% | {'' if pe is None else f'{100*pe:+.1f}%'} | {hp} | {ok} "
          f"| {res or 'open'} | {'' if pu is None else f'{pu:+.2f}'} | {'' if cc is None else f'{100*cc:+.1f}%'} | {you.get((sp, pick), '?')} |")
for t in c.execute("""select t.sent_utc, t.units, la.team||' '||la.teased_line||' / '||lb.team||' '||lb.teased_line, ga.result, gb.result
                      from teaser_tickets t join teaser_legs la on la.leg_key=t.leg_a join teaser_legs lb on lb.leg_key=t.leg_b
                      left join teaser_grades ga on ga.leg_key=t.leg_a left join teaser_grades gb on gb.leg_key=t.leg_b order by 1""").fetchall():
    st = "staked 1 unit" if t[1] else "sent as PAPER by the cap bug (teasers.py:121, cap 0 read as $0)"
    print(f"| {t[0]:%m-%d %H:%M} | NFL | Teaser {t[2]} | -110 | | | | | {st} | legs {t[3] or 'open'}/{t[4] or 'open'} | | | |")
