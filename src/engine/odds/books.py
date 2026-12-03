"""Other books' lines, free (decision 0056): FanDuel, BetMGM, bet365, BetRivers, the market consensus and the opener, from Action Network's
public scoreboard (no key, no login). Stored in `line_snapshots` with source `book:<name>`.

Why: Pinnacle is the reference, but Pinnacle can be the stale book (Miami +1, Nov 29). Several US books agreeing against Pinnacle is the check
that a "price edge" is not just Pinnacle being late (`pinnacle_outlier`). The opener is kept for the early-week lane.
"""
from __future__ import annotations

import json
import urllib.error
import urllib.request
from datetime import datetime, timezone
from statistics import median

from engine.odds.espn import SourceError
from engine.picks.sources import SharpLine

LEAGUES = {"NFL": "nfl", "College": "ncaaf", "NBA": "nba"}
BOOKS = {15: "consensus", 30: "open", 69: "fanduel", 75: "betmgm", 79: "bet365", 71: "betrivers"}
URL = "https://api.actionnetwork.com/web/v2/scoreboard/{league}?bookIds={ids}&periods=event"
UA = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36",
      "Accept": "application/json"}
PREFIX = "book:"
US_BOOKS = ("fanduel", "betmgm", "bet365", "betrivers")


def parse(data: dict) -> list[tuple[str, SharpLine]]:
    out = []
    for g in data.get("games") or []:
        teams = {t["id"]: t.get("full_name") for t in g.get("teams") or []}
        hid, aid = g.get("home_team_id"), g.get("away_team_id")
        if hid not in teams or aid not in teams or not g.get("start_time"):
            continue
        start = datetime.strptime(g["start_time"][:19], "%Y-%m-%dT%H:%M:%S").replace(tzinfo=timezone.utc)
        for bid, m in (g.get("markets") or {}).items():
            name = BOOKS.get(int(bid))
            ev = (m or {}).get("event") or {}
            if not name:
                continue
            s = SharpLine(teams[hid], teams[aid], start)
            for o in ev.get("spread") or []:
                if o.get("team_id") == hid:
                    s.home_spread, s.home_spread_price = o.get("value"), o.get("odds")
                elif o.get("team_id") == aid:
                    s.away_spread_price = o.get("odds")
            for o in ev.get("total") or []:
                if o.get("side") == "over":
                    s.total, s.over_price = o.get("value"), o.get("odds")
                elif o.get("side") == "under":
                    s.under_price = o.get("odds")
            for o in ev.get("moneyline") or []:
                if o.get("team_id") == hid:
                    s.home_ml = o.get("odds")
                elif o.get("team_id") == aid:
                    s.away_ml = o.get("odds")
            if s.home_spread is not None or s.total is not None or s.home_ml is not None:
                out.append((name, s))
    return out


def lines(sport: str) -> list[tuple[str, SharpLine]]:
    """(book name, its full-game line) for every listed game. Raises SourceError, never returns junk silently."""
    url = URL.format(league=LEAGUES[sport], ids=",".join(str(b) for b in BOOKS))
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=45) as r:
            data = json.load(r)
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as e:
        raise SourceError(f"other books' lines (Action Network) failed: {type(e).__name__}") from None
    if not isinstance(data, dict) or "games" not in data:
        raise SourceError("other books' lines (Action Network) came back in an unexpected shape")
    return parse(data)


def pinnacle_outlier(pin_spread: float | None, others: dict[str, float | None], min_books: int = 3, gap: float = 1.0) -> float | None:
    """When at least `min_books` US books agree (within a point of each other) and Pinnacle's home spread sits `gap` or more points from
    their median, how far Pinnacle is off them (Pinnacle minus the books, home points). Otherwise None: no evidence Pinnacle is stale."""
    vals = [v for k, v in others.items() if k in US_BOOKS and v is not None]
    if pin_spread is None or len(vals) < min_books or max(vals) - min(vals) > 1.0:
        return None
    d = pin_spread - median(vals)
    return round(d, 1) if abs(d) >= gap else None
