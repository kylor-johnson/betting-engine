"""Research 29: what the live picks say about each proposal (read-only, run on a COPY of engine.duckdb).

1. Volume: staked picks per sport and market, Nov 23 to now, and what each proposal set would leave on Telegram.
2. Proposal 4: every staked pick whose number carries news (our_line minus the blend of own and market), and whether the research agent
   marked the same game and market Pass in any decisions file.
3. Proposal 6: runs of days where a staked lane issued only $0 picks (teaser tickets and playbook picks).
Usage: UV_PROJECT_ENVIRONMENT=.venv.nosync uv run python scripts/research29/live.py /path/to/copy.duckdb
"""
import glob
import sys
from collections import Counter, defaultdict

import duckdb
import yaml

c = duckdb.connect(sys.argv[1], read_only=True)
q = lambda s: [dict(zip([d[0] for d in c.execute(s).description], r)) for r in c.execute(s).fetchall()]

picks = q("""select p.*, g.result, g.profit_units, g.clv_chance from playbook_picks p left join playbook_grades g using (pick_key)""")
first = min(p["first_seen_utc"] for p in picks)
last = max(p["first_seen_utc"] for p in picks)
days = (last - first).total_seconds() / 86400
print(f"staked picks {sum(p['units'] > 0 for p in picks)} of {len(picks)}, {first:%m-%d %H:%M} to {last:%m-%d %H:%M} UTC ({days:.1f} days)")

STOP = {  # the handoff's proposals 1-3
    ("NFL", "side"), ("NFL", "total"), ("NFL", "team_total"), ("College", "team_total"),
    ("NBA", "side"), ("NBA", "total"), ("NBA", "team_total")}
by = Counter((p["sport"], p["market"]) for p in picks if p["units"] > 0)
print("\n-- staked picks by lane (per 7 days)")
for k in sorted(by):
    print(f"  {k[0]:8} {k[1]:11} {by[k]:3d}  ({7 * by[k] / days:4.1f}/wk)  {'STOPS under proposals 1-3' if k in STOP else 'kept'}")
for sport in ("NFL", "College", "NBA"):
    kept = sum(v for k, v in by.items() if k[0] == sport and k not in STOP)
    print(f"  {sport}: kept {kept} of {sum(v for k, v in by.items() if k[0] == sport)}")
print("  props by day:", sorted(Counter((p['sport'], f"{p['first_seen_utc']:%m-%d}") for p in picks if p['market'] == 'prop').items()))

tick = q("select ticket_key, sent_utc as first_seen_utc, units, dollars from teaser_tickets order by sent_utc") if c.execute(
    "select count(*) from information_schema.tables where table_name='teaser_tickets'").fetchall()[0][0] else []
print(f"\n-- teaser tickets: {len(tick)}; staked {sum((t.get('units') or 0) > 0 for t in tick)}")
for t in tick:
    print(f"  {t['first_seen_utc']:%m-%d %H:%M} units {t.get('units')}")

# 2. news inside staked picks
decisions = defaultdict(list)
for f in sorted(glob.glob("docs/cards/decisions/*.yaml")):
    if f.endswith("-checks.yaml"):
        continue
    try:
        d = yaml.safe_load(open(f)) or {}
    except Exception:
        continue
    for row in d.get("decisions") or []:
        decisions[(row.get("game"), row.get("market"))].append((f.split("/")[-1], row.get("status")))
print("\n-- staked full-game picks whose number carries news (|news| >= 0.25 pt)")
n_news = 0
for p in picks:
    if p["units"] <= 0 or p["market"] == "prop" or p["blend_weight"] is None or p["own_line"] is None:
        continue
    blend = p["market_line"] + p["blend_weight"] * (p["own_line"] - p["market_line"])
    news = p["our_line"] - blend
    if abs(news) < 0.25:
        continue
    n_news += 1
    mk = "spread" if p["market"] == "side" else p["market"]
    dec = decisions.get((p["game"], mk)) or decisions.get((p["game"], p["market"])) or []
    print(f"  {p['first_seen_utc']:%m-%d} {p['sport']:7} {p['pick'][:44]:44} news {news:+.2f}  result {p['result']}  agent: {dec or 'no decision row'}")
print(f"  {n_news} staked picks carry news")

# 3. $0-only runs per lane-day
print("\n-- lane-days where every pick issued was $0")
lane_day = defaultdict(list)
for p in picks:
    lane_day[(p["sport"], p["market"] == "prop", f"{p['first_seen_utc']:%m-%d}")].append(p["units"])
zero = [k for k, v in lane_day.items() if v and all(u == 0 for u in v)]
print("  playbook:", sorted(zero) or "none")
print("  teasers: ", [f"{t['first_seen_utc']:%m-%d}" for t in tick if not (t.get("units") or 0) > 0])
