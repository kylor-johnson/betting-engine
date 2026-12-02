"""Does our QB news reach us before Pinnacle moves? For every ESPN status change (injury_changes) and reporter post (player_news) on a
team's current or usual starter since logging began, take Pinnacle's home spread for that team's next game and report:
  before12 -> at: Pinnacle's move in the 12 hours before our timestamp (it moved before we knew = we were late)
  at -> after6: its move in the 6 hours after (it moved after we knew = we were first, if the move is in the news direction)
Pinnacle is read about hourly, so "at" is the last read at or before our timestamp. Read-only on the scratch copy."""
from __future__ import annotations

import sys
from datetime import timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import common  # noqa: E402

common.patch_cache()
import duckdb  # noqa: E402

from engine.models import nfl_qb  # noqa: E402
from engine.models.props import TEAM_NAMES, norm_name  # noqa: E402

con = duckdb.connect(str(common.DB_COPY), read_only=True)
tab = nfl_qb.table()
key = {}
for abbr, v in tab.items():
    key[norm_name(v["starter"])] = (abbr, "starter", v["points"])
    if v.get("usual"):
        key[norm_name(v["usual"]["name"])] = (abbr, "usual", v["usual"]["points"])
full = {v: k for k, v in TEAM_NAMES.items()}

events = []
for ts, team, name, old, new in con.execute("SELECT ts_utc, team, name, old_status, new_status FROM injury_changes WHERE pos='QB'").fetchall():
    k = key.get(norm_name(name))
    if k and full.get(k[0]) == team:
        events.append((ts, team, name, k[1], k[2], f"ESPN {old or 'unlisted'} -> {new}"))
for ts, player, head, sig in con.execute("SELECT coalesce(source_utc, posted_utc), player, headline, signal FROM player_news WHERE sport='NFL'").fetchall():
    k = key.get(norm_name(str(player)))
    if k and sig in ("playing", "not playing", "uncertain"):
        events.append((ts, full.get(k[0]), player, k[1], k[2], f"reporter [{sig}] {' '.join(str(head).split())[:90]}"))
events.sort(key=lambda e: e[0])

snaps = con.execute("SELECT event_id, home, away, start_utc, ts_utc, home_spread FROM line_snapshots "
                    "WHERE source='pinnacle' AND sport='NFL' AND home_spread IS NOT NULL ORDER BY ts_utc").fetchall()


def series(team, ts):
    """Pinnacle home-spread reads for the team's next game after ts, and whether the team is home."""
    games = {}
    for eid, h, a, start, t, sp in snaps:
        if team in (h, a) and start > ts:
            games.setdefault((start, eid, h == team), []).append((t, sp))
    if not games:
        return None, None
    (start, eid, home), rows = min(games.items(), key=lambda kv: kv[0][0])
    return rows, home


def at(rows, t):
    prev = [sp for tt, sp in rows if tt <= t]
    return prev[-1] if prev else None


print("ts (UTC) | team | QB (role, value) | event | Pinnacle team spread 12h before / at / 6h after | moved before / after")
for ts, team, name, role, val, what in events:
    rows, home = series(team, ts)
    if not rows:
        continue
    s = 1 if home else -1      # convert home spread to the team's own spread (negative = favored)
    b12, a0, a6 = at(rows, ts - timedelta(hours=12)), at(rows, ts), at(rows, ts + timedelta(hours=6))
    if a0 is None:
        continue
    f = lambda x: None if x is None else round(s * x, 2)
    before = None if b12 is None else round(s * (a0 - b12), 2)
    after = None if a6 is None else round(s * (a6 - a0), 2)
    print(f"{ts:%m-%d %H:%M} | {team} | {name} ({role}, {val}) | {what} | {f(b12)} / {f(a0)} / {f(a6)} | {before} / {after}")
