"""Direction POV (Dec 2, 2026): on real NFL quarterback news since Nov 22, did our reads come before Pinnacle's move?

Events are listed by hand from player_news (Rotoworld reporter relay, source time = the X post) and injury_changes, before looking at any
line: starting quarterbacks only, availability news only (no stat lines, no emergency-third-QB inactives). dir = +1 news is bad for the
team, -1 good. For the team's next game: Pinnacle's spread (team's points; + = moved against the team) at the last read before the post,
at our first read after it, and at the last read (the close if the game is played). Wagerhouse at the same first read.
Usage: uv run python scripts/direction/qb_news_timing.py <copy of engine.duckdb>
"""
import sys
from datetime import datetime, timedelta
import duckdb

TEAMS = {"LAC": "Los Angeles Chargers", "SF": "San Francisco 49ers", "ARI": "Arizona Cardinals", "CLE": "Cleveland Browns",
         "NO": "New Orleans Saints", "CIN": "Cincinnati Bengals", "CHI": "Chicago Bears"}
EV = [  # (source time UTC, team, dir, what)
    ("2026-11-23 01:32", "LAC", +1, "Herbert in concussion protocol (ESPN tag + Athletic)"),
    ("2026-11-25 20:18", "LAC", +1, "Herbert DNP Wednesday (concussion)"),
    ("2026-11-27 22:13", "LAC", +1, "Herbert ruled out"),
    ("2026-11-25 19:23", "SF", +1, "Purdy won't practice Wednesday (ankle)"),
    ("2026-11-26 16:52", "SF", +1, "Purdy day-to-day (Rapoport)"),
    ("2026-11-27 22:21", "SF", +1, "Purdy ruled out"),
    ("2026-11-25 21:42", "ARI", +1, "Beck DNP Wednesday (back)"),
    ("2026-11-27 17:28", "ARI", +1, "Beck will not play"),
    ("2026-11-30 04:18", "CLE", +1, "Watson carted off (knee)"),
    ("2026-11-30 13:10", "CLE", +1, "Watson feared torn ACL (Rapoport)"),
    ("2026-11-30 18:55", "CLE", +1, "Watson out for the season"),
    ("2026-11-29 19:41", "NO", +1, "Shough exits with shoulder injury"),
    ("2026-12-01 18:56", "NO", +1, "Shough out indefinitely (Pelissero)"),
    ("2026-11-29 22:02", "CIN", +1, "Burrow ankle soreness, ESPN Questionable"),
    ("2026-12-01 23:08", "CIN", +1, "Burrow sprained ankle (Rapoport)"),
    ("2026-12-02 18:06", "CIN", -1, "Burrow will practice Wednesday"),
    ("2026-12-01 21:53", "SF", -1, "Purdy 'chance of being there healthy Wednesday'"),
    ("2026-12-02 19:20", "SF", -1, "Purdy limited Wednesday"),
    ("2026-12-02 19:16", "ARI", +1, "Beck DNP Wednesday, team proceeding with Slovis"),
    ("2026-12-02 19:39", "LAC", -1, "Herbert resumes practice"),
    ("2026-11-26 22:24", "CHI", 0, "Williams X-ray, says he is fine (ESPN tagged Questionable 23:02)"),
    ("2026-12-02 21:08", "CHI", 0, "Williams full practice (ESPN back to Active 21:32)"),
]
c = duckdb.connect(sys.argv[1], read_only=True)

def series(src, team, after):
    rows = c.execute("""SELECT ts_utc, start_utc, home, away, home_spread FROM line_snapshots WHERE source=? AND sport='NFL'
        AND (home=? OR away=?) AND start_utc > ? AND home_spread IS NOT NULL ORDER BY ts_utc""", [src, team, team, after]).fetchall()
    if not rows:
        return None, []
    start = min(r[1] for r in rows)
    return start, [(r[0], r[4] if r[2] == team else -r[4]) for r in rows if r[1] == start]   # team's own spread

print(f"{'event':58} {'game':>6} {'pre24':>6} {'1st read':>9} {'@1st':>5} {'after':>6} {'total':>6} {'WH-Pin@1st':>10}")
summary = []
for ts, ab, d, what in EV:
    t = datetime.strptime(ts, "%Y-%m-%d %H:%M"); team = TEAMS[ab]
    start, s = series("pinnacle", team, t)
    _, w = series("wagerhouse", team, t)
    before = [x for x in s if x[0] <= t]; after = [x for x in s if t < x[0] < start]
    if not before or not after:
        print(f"{what[:58]:58} no Pinnacle reads on both sides of the news (first read {s[0][0] if s else None})"); continue
    b = before[-1][1]; b24 = next((x[1] for x in before if x[0] >= t - timedelta(hours=24)), b)
    f_ts, f = after[0]; last = after[-1][1]
    wf = [x for x in w if x[0] <= f_ts + timedelta(minutes=5)]
    sgn = d if d else 1
    pre, at1, rest = (b - b24) * sgn, (f - b) * sgn, (last - f) * sgn
    gap = ((wf[-1][1] - f) * sgn) if wf else None    # + = Wagerhouse still better for a bet against the news-hit team than Pinnacle
    summary.append((what, at1, rest, d))
    print(f"{what[:58]:58} {start:%m-%d} {pre:+6.1f} {(f_ts - t).total_seconds()/60:7.0f}m {at1:+5.1f} {rest:+6.1f} {pre+at1+rest:+6.1f} "
          f"{gap if gap is None else round(gap,1):>10}")
real = [x for x in summary if x[3] != 0]
first = [x for x in real if abs(x[1]) < 0.5 and x[2] >= 0.5]
print(f"\nreal-direction events with reads both sides: {len(real)}; Pinnacle had moved 0.5+ our way by our first read: "
      f"{sum(x[1] >= 0.5 for x in real)}; moved 0.5+ only after our first read (we were first): {len(first)}: {[x[0] for x in first]}")
