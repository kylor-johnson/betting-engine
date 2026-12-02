"""Research 35, live timing (Nov 21 to Dec 2, 2026): when a reporter says a regular (25+ minutes a game this season) is not playing,
where was Pinnacle's spread before the post, at the first read after it, and at the close? Reads are hourly plus the NBA watcher, so the
resolution is coarse. Reads a copy of the engine database (path as argv[1])."""
import sys
from collections import defaultdict
from datetime import timedelta
from statistics import mean
import duckdb
sys.path.insert(0, "src")
from engine.models import nba_data
from engine.models.props import norm_name

FULL = {"ATL": "Atlanta Hawks", "BOS": "Boston Celtics", "BKN": "Brooklyn Nets", "CHA": "Charlotte Hornets", "CHI": "Chicago Bulls",
        "CLE": "Cleveland Cavaliers", "DAL": "Dallas Mavericks", "DEN": "Denver Nuggets", "DET": "Detroit Pistons", "GS": "Golden State Warriors",
        "HOU": "Houston Rockets", "IND": "Indiana Pacers", "LAC": "Los Angeles Clippers", "LAL": "Los Angeles Lakers", "MEM": "Memphis Grizzlies",
        "MIA": "Miami Heat", "MIL": "Milwaukee Bucks", "MIN": "Minnesota Timberwolves", "NO": "New Orleans Pelicans", "NY": "New York Knicks",
        "OKC": "Oklahoma City Thunder", "ORL": "Orlando Magic", "PHI": "Philadelphia 76ers", "PHX": "Phoenix Suns", "POR": "Portland Trail Blazers",
        "SAC": "Sacramento Kings", "SA": "San Antonio Spurs", "TOR": "Toronto Raptors", "UTAH": "Utah Jazz", "WSH": "Washington Wizards"}

mins = defaultdict(lambda: [0, 0.0]); team_of = {}
for g in nba_data.load():
    if g["season"] != 2027:
        continue
    for p in g["players"]:
        if p.get("min", 0) > 0:
            m = mins[norm_name(p["name"])]; m[0] += 1; m[1] += p["min"]; team_of[norm_name(p["name"])] = p["team"]
regular = {n for n, (gp, m) in mins.items() if gp >= 5 and m / gp >= 25}

c = duckdb.connect(sys.argv[1], read_only=True)
snaps = defaultdict(list)
for ts, home, away, sp, start in c.execute("SELECT ts_utc, home, away, home_spread, start_utc FROM line_snapshots WHERE source='pinnacle' AND sport='NBA' "
                                           "AND home_spread IS NOT NULL ORDER BY ts_utc").fetchall():
    snaps[(home, away, start)].append((ts, sp))
rows = []
for player, sig, posted, src_ts in c.execute("SELECT player, signal, posted_utc, coalesce(source_utc, posted_utc) FROM player_news WHERE sport='NBA' "
                                             "AND signal='not playing' ORDER BY posted_utc").fetchall():
    n = norm_name(player)
    if n not in regular:
        continue
    full = FULL.get(team_of[n])
    for (home, away, start), ss in snaps.items():
        if full not in (home, away) or start is None or not (src_ts < start <= src_ts + timedelta(hours=36)):
            continue
        sgn = 1 if full == home else -1            # home spread rising = home worse
        before = [s for s in ss if s[0] <= src_ts]
        after = [s for s in ss if s[0] > src_ts and s[0] < start]
        if not before or not after:
            continue
        early = [s for s in before if s[0] >= src_ts - timedelta(hours=12)]
        b0 = (early or before)[0][1]
        rows.append({"player": player, "pre": (before[-1][1] - b0) * sgn, "first_after": (after[0][1] - before[-1][1]) * sgn,
                     "lag_min": (after[0][0] - src_ts).total_seconds() / 60, "to_close": (after[-1][1] - before[-1][1]) * sgn})
        break

def se(v):
    m = mean(v); return (sum((x - m) ** 2 for x in v) / (len(v) - 1) / len(v)) ** 0.5 if len(v) > 1 else None
print(f"regular-player 'not playing' posts matched to a Pinnacle-read game: {len(rows)}")
if rows:
    for k in ("pre", "first_after", "to_close"):
        v = [r[k] for r in rows]
        print(k, round(mean(v), 2), "se", round(se(v), 2) if se(v) else None)
    print("median minutes to the first Pinnacle read after the post:", sorted(r["lag_min"] for r in rows)[len(rows) // 2])
    print("share where the first read after the post had moved 0.5+ against the team:", round(mean(r["first_after"] >= 0.5 for r in rows), 2))
    print("share already moved 0.5+ before the post (in the 12 hours before):", round(mean(r["pre"] >= 0.5 for r in rows), 2))
