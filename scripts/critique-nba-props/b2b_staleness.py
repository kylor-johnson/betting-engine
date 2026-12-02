"""Critique nba-props, part 4: does the model miss back-to-backs because box scores load after it is built (poll.py builds NbaModel,
then nba_props.grade downloads finished games)? For every priced NBA prop: did the player's team play the day before (box scores),
and did the model's note say 'second night of a back-to-back'? Only stats whose fitted b2b factor is not 1.0 print the note (all but reb).

Usage: UV_PROJECT_ENVIRONMENT=.venv.nosync uv run python scripts/critique-nba-props/b2b_staleness.py <copy of engine.duckdb>
"""
import sys
from datetime import date, datetime, timedelta
from zoneinfo import ZoneInfo

import duckdb

sys.path.insert(0, "src")
from engine.models import nba_data  # noqa: E402

east = ZoneInfo("America/New_York")
played = set()
for g in nba_data.load():
    if g["season"] == 2027:
        played.add((g["home"], g["date"]))
        played.add((g["away"], g["date"]))
con = duckdb.connect(sys.argv[1], read_only=True)
rows = con.execute("""SELECT ts_utc, team, start_utc, news, row_number() OVER (PARTITION BY player_id, stat, start_utc ORDER BY ts_utc) rf
                      FROM prop_evals WHERE sport='NBA' AND stat <> 'reb' AND start_utc < '2026-12-02'""").fetchall()
agg = {}
for ts, team, start, news, rf in rows:
    day = datetime.fromisoformat(start.replace("Z", "+00:00")).astimezone(east).date()
    if (team, (day - timedelta(days=1)).isoformat()) not in played:
        continue
    hour = (ts.replace(tzinfo=ZoneInfo("UTC"))).astimezone(east).hour
    k = ("first read" if rf == 1 else "later reads", "before 9am ET" if hour < 9 else "9am-noon ET" if hour < 12 else "noon+ ET")
    a = agg.setdefault(k, [0, 0])
    a[0] += 1
    a[1] += "second night" in (news or "")
for k, (n, hit) in sorted(agg.items()):
    print(f"   team played yesterday, {k[0]:11s} {k[1]:14s}: {n:6d} priced rows, 'second night' noted on {hit} ({100 * hit / n:.0f}%)")
