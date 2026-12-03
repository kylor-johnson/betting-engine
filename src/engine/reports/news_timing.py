"""The news desk's timing log (decision 0056): every fresh piece of quarterback news the engine priced, with Pinnacle, Wagerhouse and the
other books at the read that first saw it, and how Pinnacle moved afterwards. This is how "being first" is measured, not assumed.

A row is written once, the first time a read sees the news (`log`). `report` follows each one through Pinnacle's later reads: at our read,
1 hour, 6 hours and 24 hours later, and its last read before kickoff. "First" = Pinnacle had moved under half a point our way by our read
and half a point or more afterwards. Points are in the news team's own spread: + = moved against that team.
"""
from __future__ import annotations

from datetime import datetime, timedelta, timezone
from statistics import mean, median

SCHEMA = """
CREATE TABLE IF NOT EXISTS news_events (
  key VARCHAR PRIMARY KEY, sport VARCHAR, game VARCHAR, event_id VARCHAR, team VARCHAR, home VARCHAR, role VARCHAR, news_utc TIMESTAMP,
  logged_utc TIMESTAMP, points DOUBLE, reason VARCHAR, source VARCHAR, pin_home_spread DOUBLE, wh_home_spread DOUBLE, books_home_spread DOUBLE,
  pin_outlier DOUBLE, kick_utc TIMESTAMP);
"""


def _latest(con, source: str, event_id: str, at: datetime, within_hours: float = 3.0):
    r = con.execute("SELECT home_spread FROM line_snapshots WHERE source = ? AND event_id = ? AND ts_utc <= ? AND ts_utc >= ? "
                    "AND home_spread IS NOT NULL ORDER BY ts_utc DESC LIMIT 1",
                    [source, event_id, at, at - timedelta(hours=within_hours)]).fetchall()
    return r[0][0] if r else None


def log(con, games: list[dict], entries: list[dict], now: datetime) -> int:
    """Write each fresh engine spread entry once. Returns how many were new."""
    from engine.odds import books, espn
    from engine.picks import slate
    con.execute(SCHEMA)
    by = {espn.norm(f"{g['away']} at {g['home']}"): g for g in games}
    at = now.astimezone(timezone.utc).replace(tzinfo=None)
    n = 0
    for a in entries:
        if not (a.get("auto") and a.get("fresh") and a.get("market") == "spread"):
            continue
        g = by.get(espn.norm(str(a.get("game"))))
        when = slate._news_time(a)
        if g is None or when is None:
            continue
        key = f"{g['event_id']}|{a.get('team')}|{a.get('role')}|{when:%Y-%m-%d %H:%M}"
        if con.execute("SELECT 1 FROM news_events WHERE key = ?", [key]).fetchall():
            continue
        eid = g["event_id"]
        pin = _latest(con, "pinnacle", eid, at)
        others = {b: _latest(con, books.PREFIX + b, eid, at) for b in books.US_BOOKS}
        vals = [v for v in others.values() if v is not None]
        kick = g.get("kick")
        con.execute("INSERT INTO news_events VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
                    [key, "NFL", a["game"], eid, a.get("team"), g["home"], a.get("role"), when.replace(tzinfo=None), at, float(a["points"]),
                     str(a.get("reason"))[:500], a.get("source"), pin, _latest(con, "wagerhouse", eid, at), median(vals) if vals else None,
                     books.pinnacle_outlier(pin, others), kick.astimezone(timezone.utc).replace(tzinfo=None) if kick else None])
        n += 1
    return n


def follow(con) -> list[dict]:
    """Each logged event with Pinnacle's move (news team's points, + = toward the news) at our read and after it."""
    from engine.odds import espn
    if not con.execute("SELECT 1 FROM information_schema.tables WHERE table_name = 'news_events'").fetchall():
        return []
    out = []
    for key, game, eid, team, home, news, logged, pts, pin0, wh0, kick in con.execute(
            "SELECT key, game, event_id, team, home, news_utc, logged_utc, points, pin_home_spread, wh_home_spread, kick_utc FROM news_events "
            "ORDER BY news_utc").fetchall():
        sign = 1 if espn.norm(team) == espn.norm(home) else -1          # team spread = home spread * sign
        toward = 1 if pts < 0 else -1                                   # bad news (points < 0) = the team's spread rises
        rows = con.execute("SELECT ts_utc, home_spread FROM line_snapshots WHERE source = 'pinnacle' AND event_id = ? AND home_spread IS NOT NULL "
                           "ORDER BY ts_utc", [eid]).fetchall()
        before = [r for r in rows if r[0] <= news and r[0] >= news - timedelta(hours=12)] or [r for r in rows if r[0] <= news]
        if not before:
            out.append({"key": key, "game": game, "team": team, "points": pts, "news": news, "logged": logged, "known": False})
            continue
        b0 = before[-1][1]
        mv = lambda v: None if v is None else round((v - b0) * sign * toward, 1)

        def at(t):
            r = [x for x in rows if x[0] <= t and (kick is None or x[0] < kick)]
            return r[-1][1] if r else None
        end = kick if kick is not None else datetime.now(timezone.utc).replace(tzinfo=None)
        out.append({"key": key, "game": game, "team": team, "points": pts, "news": news, "logged": logged, "known": True,
                    "at_read": mv(at(logged)), "h1": mv(at(logged + timedelta(hours=1))), "h6": mv(at(logged + timedelta(hours=6))),
                    "h24": mv(at(logged + timedelta(hours=24))), "close": mv(at(end)), "final": kick is not None and kick <= datetime.now(timezone.utc).replace(tzinfo=None)})
    return out


def text(con) -> str:
    ev = follow(con)
    known = [e for e in ev if e["known"]]
    lines = [f"NFL quarterback news the engine priced: {len(ev)} logged, {len(known)} with a Pinnacle line from before the news."]
    if known:
        first = [e for e in known if (e["at_read"] or 0) < 0.5 and (e["close"] or 0) >= 0.5]
        late = [e for e in known if (e["at_read"] or 0) >= 0.5]
        after = [e["close"] - (e["at_read"] or 0) for e in known if e["close"] is not None]
        lines.append(f"First (Pinnacle moved half a point our way only after our read): {len(first)}; behind (it had moved by our read): {len(late)}; "
                     f"never moved our way: {len(known) - len(first) - len(late)}.")
        if len(after) > 1:
            m = mean(after); se = (sum((x - m) ** 2 for x in after) / (len(after) - 1) / len(after)) ** 0.5
            lines.append(f"Pinnacle's move after our read, toward the news: {m:+.2f} points (luck range ±{2 * se:.2f}, {len(after)} events).")
        for e in known[-15:]:
            lines.append(f"  {e['news']:%a %m-%d %H:%M} UTC {e['team']}: priced {e['points']:+g}; Pinnacle at our read {e['at_read']}, +1h {e['h1']}, "
                         f"+6h {e['h6']}, +24h {e['h24']}, {'close' if e['final'] else 'now'} {e['close']}")
    return "\n".join(lines)
