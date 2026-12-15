"""College basketball (CBB) line log (decision 0067, research 42). Data only: no picks, no alerts, no lane.

Every scheduled read also logs Wagerhouse's and Pinnacle's full-game CBB lines, and the 10-minute job adds one closing read 8 to 25
minutes before each CBB tip time and fetches yesterday's ESPN results once a day. Everything lives in its own tables (`cbb_lines`,
`cbb_reads`, `cbb_results`), so no NFL, college football or NBA code ever sees a CBB row (decision 0066's freeze). The two books are
matched by rotation number, not by name: 360 teams make name matching the weak spot. A failure here is a line in the log, never a
failed read and never a Telegram message.
"""
from __future__ import annotations

import json
from datetime import date, datetime, timedelta, timezone

from engine.odds import espn
from engine.odds.wagerhouse import Wagerhouse, normalize_line

SPORT = "CBB"                         # never "College": that key means college football everywhere in this codebase
PINNACLE_LEAGUE = 493                 # Pinnacle guest API "NCAA" basketball
ESPN_LEAGUE = ("basketball", "mens-college-basketball", "&groups=50&limit=400")
WH, PIN = "wagerhouse", "pinnacle"

SCHEMA = """
CREATE TABLE IF NOT EXISTS cbb_lines (
  ts_utc TIMESTAMP, source VARCHAR, rot INTEGER, away VARCHAR, home VARCHAR, start_utc TIMESTAMP,
  home_spread DOUBLE, home_spread_price DOUBLE, away_spread_price DOUBLE, home_ml DOUBLE, away_ml DOUBLE,
  total DOUBLE, over_price DOUBLE, under_price DOUBLE, spread_limit DOUBLE, total_limit DOUBLE, copy_utc TIMESTAMP);
CREATE TABLE IF NOT EXISTS cbb_reads (ts_utc TIMESTAMP, kind VARCHAR, ok BOOLEAN, wh_games INTEGER, pin_games INTEGER, note VARCHAR);
CREATE TABLE IF NOT EXISTS cbb_results (
  game_date DATE, event_id VARCHAR, start_utc TIMESTAMP, away VARCHAR, home VARCHAR, away_id VARCHAR, home_id VARCHAR,
  away_score INTEGER, home_score INTEGER, completed BOOLEAN, neutral BOOLEAN, conference_game BOOLEAN, fetched_utc TIMESTAMP);
"""
COLS = 17


def _n(d: datetime | None):
    return d.astimezone(timezone.utc).replace(tzinfo=None) if d and d.tzinfo else d


def wh_rows(raw: list[dict], now: datetime) -> list[tuple]:
    """Wagerhouse full-game rows (Team1 is the away team) as cbb_lines rows. Games already started are left out."""
    out = []
    for r in raw:
        if (r.get("PeriodDescription") or "Game").strip() != "Game":
            continue
        l = normalize_line(SPORT, r)
        if not l.start or l.start <= now:
            continue
        lim = r.get("CircledMaxWagerSpread")       # set only when Wagerhouse circles a game (a lowered limit); kept as found
        tlim = r.get("CircledMaxWagerTotal")
        out.append((_n(now), WH, int(r.get("Team1RotNum") or 0) or None, l.away, l.home, _n(l.start),
                    l.home_spread, l.home_spread_price, l.away_spread_price, l.home_ml, l.away_ml,
                    l.total, l.over_price, l.under_price,
                    float(lim) if lim is not None else None, float(tlim) if tlim is not None else None, None))
    return out


def pin_rows(matchups: list, markets: list, now: datetime, copy_utc: datetime | None) -> list[tuple]:
    """Pinnacle's main full-game spread, total and moneyline per game, with its rotation number and its maximum stake (the limit
    rises as a game nears and the line firms up)."""
    games: dict[int, dict] = {}
    for m in matchups:
        if m.get("type") != "matchup" or m.get("parent") or m.get("isLive"):
            continue
        parts = {p.get("alignment"): p.get("name") for p in m.get("participants", [])}
        if "home" not in parts or "away" not in parts:
            continue
        start = datetime.strptime(m["startTime"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
        if start <= now:
            continue
        games[m["id"]] = {"rot": m.get("rotation"), "away": parts["away"], "home": parts["home"], "start": start}
    for k in markets:
        g = games.get(k.get("matchupId"))
        if g is None or k.get("period") != 0 or k.get("isAlternate") or k.get("status") != "open":
            continue
        pr = {p.get("designation"): p for p in k.get("prices", [])}
        lim = next((x.get("amount") for x in k.get("limits") or [] if x.get("type") == "maxRiskStake"), None)
        if k.get("type") == "spread" and "home" in pr and "away" in pr:
            g.update(hs=pr["home"]["points"], hsp=pr["home"]["price"], asp=pr["away"]["price"], slim=lim)
        elif k.get("type") == "total" and "over" in pr and "under" in pr:
            g.update(tot=pr["over"]["points"], op=pr["over"]["price"], up=pr["under"]["price"], tlim=lim)
        elif k.get("type") == "moneyline" and "home" in pr and "away" in pr:
            g.update(hml=pr["home"]["price"], aml=pr["away"]["price"])
    out = []
    for g in games.values():
        if g.get("hs") is None and g.get("tot") is None and g.get("hml") is None:
            continue
        out.append((_n(now), PIN, g["rot"], g["away"], g["home"], _n(g["start"]), g.get("hs"), g.get("hsp"), g.get("asp"),
                    g.get("hml"), g.get("aml"), g.get("tot"), g.get("op"), g.get("up"), g.get("slim"), g.get("tlim"), _n(copy_utc)))
    return out


def collect(wh: Wagerhouse, now: datetime) -> tuple[list[tuple], list[str]]:
    """One read of both books: 1 Wagerhouse call and 2 Pinnacle calls. Returns rows and problems; one book failing keeps the other."""
    from engine.picks import sources
    rows, problems = [], []
    try:
        rows += wh_rows(wh.raw_lines(SPORT), now)
    except Exception as e:
        problems.append(f"CBB Wagerhouse: {type(e).__name__}: {e}")
    try:
        base = f"https://guest.api.arcadia.pinnacle.com/0.1/leagues/{PINNACLE_LEAGUE}"
        matchups = json.loads(sources._fetch(base + "/matchups", "Pinnacle"))
        text, made = sources._fetch_timed(base + "/markets/straight", "Pinnacle")
        rows += pin_rows(matchups, json.loads(text), now, made)
    except Exception as e:
        problems.append(f"CBB Pinnacle: {type(e).__name__}: {e}")
    return rows, problems


def store(con, rows: list[tuple], problems: list[str], now: datetime, kind: str) -> str:
    con.execute(SCHEMA)
    if rows:
        con.executemany(f"INSERT INTO cbb_lines VALUES ({','.join('?' * COLS)})", rows)
    wh_n, pin_n = sum(r[1] == WH for r in rows), sum(r[1] == PIN for r in rows)
    ok = not any("Wagerhouse" in p for p in problems) and not any("Pinnacle" in p for p in problems)
    con.execute("INSERT INTO cbb_reads VALUES (?,?,?,?,?,?)", [_n(now), kind, ok, wh_n, pin_n, "; ".join(problems)[:300]])
    return f"CBB log ({kind}): {wh_n} Wagerhouse and {pin_n} Pinnacle lines" + (f"; {'; '.join(problems)}" if problems else "")


def closing_due(con, now: datetime, minutes_before: tuple[int, int] = (25, 8)) -> datetime | None:
    """The CBB tip time a closing read is due for: a logged game starts 8 to 25 minutes from now and no CBB read has run since 25
    minutes before it. Tips cluster on the hour and half hour, so this is one read per tip time, not per game."""
    early, late = minutes_before
    try:
        row = con.execute("SELECT min(start_utc) FROM cbb_lines WHERE start_utc > ? AND start_utc <= ?",
                          [_n(now + timedelta(minutes=late)), _n(now + timedelta(minutes=early))]).fetchone()
        if not row or row[0] is None:
            return None
        start = row[0].replace(tzinfo=timezone.utc)
        last = con.execute("SELECT max(ts_utc) FROM cbb_reads WHERE ok").fetchone()[0]
    except Exception:           # no CBB tables yet
        return None
    if last is not None and last.replace(tzinfo=timezone.utc) >= start - timedelta(minutes=early):
        return None
    return start


def results_rows(data: dict, day: date, now: datetime) -> list[tuple]:
    """ESPN scoreboard events as cbb_results rows. Kept whole (non-Division I opponents included) and filtered in research."""
    out = []
    for ev in data.get("events", []):
        comp = (ev.get("competitions") or [{}])[0]
        sides = {c.get("homeAway"): c for c in comp.get("competitors", [])}
        if "home" not in sides or "away" not in sides:
            continue
        h, a = sides["home"], sides["away"]
        score = lambda c: int(c["score"]) if str(c.get("score", "")).strip().lstrip("-").isdigit() else None
        start = datetime.fromisoformat(ev["date"].replace("Z", "+00:00"))
        out.append((day, str(ev["id"]), _n(start), a["team"].get("displayName"), h["team"].get("displayName"),
                    str(a["team"].get("id")), str(h["team"].get("id")), score(a), score(h),
                    bool(((comp.get("status") or ev.get("status") or {}).get("type") or {}).get("completed")),
                    bool(comp.get("neutralSite")), bool(comp.get("conferenceCompetition")), _n(now)))
    return out


def results_due(con, now: datetime, tz) -> date | None:
    """Yesterday (Mountain) once a day after 7am, until a results fetch for it has run (a day with no games is marked too)."""
    local = now.astimezone(tz)
    if local.hour < 7:
        return None
    day = local.date() - timedelta(days=1)
    try:
        have = con.execute("SELECT count(*) FROM cbb_reads WHERE kind = ? AND ok", [f"results {day}"]).fetchone()[0]
    except Exception:           # no CBB tables yet
        have = 0
    return None if have else day


def tick(cfg: dict, env: dict, now: datetime | None = None) -> list[str]:
    """The 10-minute job's CBB part: a closing read when one is due, and yesterday's results once a day."""
    from engine import config
    from engine.odds import snapshots as snap
    c = cfg.get("cbb_log") or {}
    if not c.get("enabled"):
        return []
    now = now or datetime.now(timezone.utc)
    out = []
    con = snap.connect(config.DB)
    try:
        con.execute(SCHEMA)
        due = closing_due(con, now, tuple(c.get("closing_minutes_before", [25, 8])))
    finally:
        con.close()
    rows = problems = None
    if due is not None:
        wh = Wagerhouse(env.get("WAGERHOUSE_USER", ""), env.get("WAGERHOUSE_PASSWORD", ""))
        rows, problems = collect(wh, now)
    con = snap.connect(config.DB)
    try:
        if rows is not None:
            out.append(store(con, rows, problems, now, "closing")
                       + f" (closing read for the {due.astimezone(config.display_tz(cfg)):%-I:%M %p} MT tip)")
        day = results_due(con, now, config.display_tz(cfg))
    finally:
        con.close()
    if day is not None:
        sport, slug, extra = ESPN_LEAGUE
        data = espn._get(f"https://site.api.espn.com/apis/site/v2/sports/{sport}/{slug}/scoreboard?dates={day:%Y%m%d}{extra}")
        res = results_rows(data, day, now)
        con = snap.connect(config.DB)
        try:
            con.execute(SCHEMA)
            if res:
                con.executemany(f"INSERT INTO cbb_results VALUES ({','.join('?' * 13)})", res)
            con.execute("INSERT INTO cbb_reads VALUES (?,?,?,?,?,?)", [_n(now), f"results {day}", True, 0, 0, f"{len(res)} games"])
        finally:
            con.close()
        out.append(f"CBB results for {day}: {len(res)} games stored ({sum(r[9] for r in res)} final).")
    return out
