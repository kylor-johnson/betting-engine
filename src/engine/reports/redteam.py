"""The red-team log (decision 0063): outside picks Kylor forwards, graded against Pinnacle's close. A check on the tipster, never an input.

Nothing here reaches a pick, a weight, a lane or a stake (charter: outside picks are a red team only). It answers one question: how much of
an outside pick's edge is still there by the time Kylor can bet it? For each pick:
    his number      the line the pick quoted
    yours           Wagerhouse's line at the time Kylor received it (the last read at or before then; the first read after if none)
    close           Pinnacle's last line before kickoff
Points versus the close are from the bettor's side (an over at 53.5 that closes 55 = +1.5). Full-game NFL, college and NBA sides and totals
are graded; props are logged with their text and not graded (Pinnacle's prop close is often missing for the players these picks name).
"""
from __future__ import annotations

import math
from datetime import datetime, timedelta, timezone

SCHEMA = """CREATE TABLE IF NOT EXISTS redteam_picks (
    id VARCHAR PRIMARY KEY, source VARCHAR, received_utc TIMESTAMP, sport VARCHAR, event_id VARCHAR, game VARCHAR,
    kickoff_utc TIMESTAMP, market VARCHAR, team VARCHAR, side VARCHAR, line DOUBLE, price DOUBLE, units DOUBLE,
    text VARCHAR, logged_utc TIMESTAMP)"""


def find_event(con, sport: str, team: str, after: datetime) -> tuple[str, str, str, datetime] | None:
    """(event_id, away, home, start) of the team's next game in the line log, within 8 days."""
    return con.execute("""SELECT event_id, away, home, start_utc FROM line_snapshots WHERE sport = ? AND (away = ? OR home = ?)
                          AND start_utc > ? AND start_utc < ? ORDER BY start_utc LIMIT 1""",
                       [sport, team, team, after, after + timedelta(days=8)]).fetchone()


def add(con, *, source: str, received_utc: datetime, sport: str, team: str, market: str, side: str, line: float | None,
        price: float | None, units: float | None, text: str = "") -> str:
    """Log one forwarded pick. market: side, total or prop. side: over/under for totals, the team for sides."""
    con.execute(SCHEMA)
    ev = find_event(con, sport, team, received_utc - timedelta(hours=12)) if market in ("side", "total") else None
    eid, game, kick = (None, None, None) if ev is None else (ev[0], f"{ev[1]} at {ev[2]}", ev[3])
    if market in ("side", "total") and ev is None:
        raise ValueError(f"no {sport} game for {team} in the line log in the next 8 days")
    pid = f"{source}|{received_utc:%Y%m%d%H%M}|{team}|{market}|{side}|{line}"
    con.execute("INSERT OR REPLACE INTO redteam_picks VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
                [pid, source, received_utc, sport, eid, game, kick, market, team, side, line, price, units, text,
                 datetime.now(timezone.utc).replace(tzinfo=None)])
    return pid


def _line(con, source: str, eid: str, market: str, at: datetime, before: bool = True) -> tuple[float, datetime] | None:
    col = "home_spread" if market == "side" else "total"
    if before:
        r = con.execute(f"""SELECT {col}, ts_utc FROM line_snapshots WHERE source = ? AND event_id = ? AND ts_utc <= ? AND {col} IS NOT NULL
                            ORDER BY ts_utc DESC LIMIT 1""", [source, eid, at]).fetchone()
    else:
        r = con.execute(f"""SELECT {col}, ts_utc FROM line_snapshots WHERE source = ? AND event_id = ? AND ts_utc > ? AND {col} IS NOT NULL
                            ORDER BY ts_utc LIMIT 1""", [source, eid, at]).fetchone()
    return None if r is None or r[0] is None else (float(r[0]), r[1])


def value(market: str, side: str, team: str, home: str, line: float, close: float) -> float:
    """Points the bet beat the close by, from the bettor's side. Sides: `line` and `close` are the team's own spread (+3 = getting 3)."""
    if market == "total":
        return close - line if side == "over" else line - close
    return line - close


def grade(con, row: dict) -> dict:
    """His number, yours and the close, and the points each beat the close by (None where not known yet)."""
    out = {"his": None, "yours": None, "close": None}
    if row["market"] not in ("side", "total") or not row["event_id"]:
        return out
    home = row["game"].split(" at ", 1)[1]
    flip = -1.0 if (row["market"] == "side" and row["team"] != home) else 1.0   # line_snapshots holds the home spread

    def own(x):
        return None if x is None else (x[0] * flip if row["market"] == "side" else x[0])
    yours = _line(con, "wagerhouse", row["event_id"], row["market"], row["received_utc"]) or \
        _line(con, "wagerhouse", row["event_id"], row["market"], row["received_utc"], before=False)
    now = datetime.now(timezone.utc).replace(tzinfo=None)
    close = _line(con, "pinnacle", row["event_id"], row["market"], row["kickoff_utc"]) if row["kickoff_utc"] <= now else None
    out["yours"], out["close"] = own(yours), own(close)
    if out["close"] is not None:
        out["his"] = value(row["market"], row["side"], row["team"], home, row["line"], out["close"])
        if out["yours"] is not None:
            out["yours_pts"] = value(row["market"], row["side"], row["team"], home, out["yours"], out["close"])
    return out


def _mean_luck(xs: list[float]) -> tuple[float, float] | None:
    if not xs:
        return None
    m = sum(xs) / len(xs)
    if len(xs) < 2:
        return m, float("nan")
    sd = math.sqrt(sum((x - m) ** 2 for x in xs) / (len(xs) - 1))
    return m, 2 * sd / math.sqrt(len(xs))


def rows(con) -> list[dict]:
    try:
        cur = con.execute("SELECT * FROM redteam_picks ORDER BY received_utc")
    except Exception:        # no table yet
        return []
    cols = [d[0] for d in cur.description]
    return [dict(zip(cols, r)) for r in cur.fetchall()]


def summary(con) -> str | None:
    """One scorecard line, or None when nothing is logged."""
    rs = rows(con)
    if not rs:
        return None
    gs = [grade(con, r) for r in rs]
    his = _mean_luck([g["his"] for g in gs if g.get("his") is not None])
    yours = _mean_luck([g["yours_pts"] for g in gs if g.get("yours_pts") is not None])

    def say(x, n):
        return "none closed yet" if x is None else f"{x[0]:+.1f} points against Pinnacle's close on {n}" + \
            ("" if math.isnan(x[1]) else f" (luck ±{x[1]:.1f})")
    n_his = sum(g.get("his") is not None for g in gs)
    n_you = sum(g.get("yours_pts") is not None for g in gs)
    return (f"RED TEAM (outside picks you forwarded; a check on them, never an input): {len(rs)} logged. Their number: {say(his, n_his)}. "
            f"What you could get at Wagerhouse when it arrived: {say(yours, n_you)}.")


def text(con, cfg: dict) -> str:
    from engine import config
    tz = config.display_tz(cfg)
    out = [summary(con) or "RED TEAM: nothing logged yet.", "",
           "| Received (MT) | Source | Pick | Their number | Wagerhouse when it arrived | Pinnacle close | Their points | Yours |",
           "|---|---|---|---|---|---|---|---|"]
    for r in rows(con):
        g = grade(con, r)
        rec = r["received_utc"].replace(tzinfo=timezone.utc).astimezone(tz)

        def f(x, sign=False):
            return "-" if x is None else (f"{x:+.1f}" if sign else f"{x:g}")
        pick = r["text"] or f"{r['team']} {r['market']} {r['side']} {r['line']}"
        out.append(f"| {rec:%a %b %-d %-I:%M %p} | {r['source']} | {pick} | {f(r['line'])} | {f(g['yours'])} | {f(g['close'])} | "
                   f"{f(g['his'], True)} | {f(g.get('yours_pts'), True)} |")
    return "\n".join(out)
