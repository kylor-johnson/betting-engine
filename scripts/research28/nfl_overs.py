"""Research 28: did NFL game totals close too low after the 2024 kickoff rule? Over/under record at the closing total, by season
(nflverse games file; regular season and playoffs; pushes dropped). Descriptive only: a hindsight slice, not a tested rule."""
import csv
from collections import defaultdict
from engine import config

by = defaultdict(lambda: [0, 0])
for g in csv.DictReader(open(config.DATA / "raw" / "nflverse_games.csv")):
    try:
        tot, a, h = float(g["total_line"]), int(g["away_score"]), int(g["home_score"])
    except (ValueError, KeyError):
        continue
    s = int(g["season"])
    if s < 2015 or a + h == tot:
        continue
    by[s][0 if a + h > tot else 1] += 1
for s in sorted(by):
    o, u = by[s]
    print(f"{s}: overs {o}-{u} ({100*o/(o+u):.1f}%)")
