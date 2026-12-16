"""Grading against Pinnacle's close with its PRICE as well as its line (elite plan item 1, decision 0069).

Before this, a side or total was credited as if Pinnacle's close were a coin flip at its line: a bet into a -125 close counted the same as
one into -110 (`playbook.clv_after_price`, the Dec 2 review's proposal 3b). Props whose closing line differed from ours had no closing
chance at all, so the losers whose line moved dropped out (proposal 3). Teaser legs had no expected rate, so a live leg rate could only
be read against the 2015-2026 history, which was taken at closing spreads, not at the earlier number Kylor bets (his note 4).

One method for all three, the one team totals already used (`playbook.team_total_close`): take Pinnacle's no-vig chance at its closing
line, move its fair number along the landing table until that chance sits at the line, then read our own line off the same table.

    fair = close + (no-vig chance of home/over - 0.5) / slope      for totals and props (more over chance = a higher fair total)
    fair = close - (no-vig chance of home - 0.5) / slope           for spreads (home spread: more home chance = a more negative line)

A bet's closing chance is win / (win + lose) at our line (a push refunds, so the price's break-even is also on that basis).
"""
from __future__ import annotations

from engine.odds.math import american_to_decimal
from engine.picks.pricing import Landing


def no_vig_first(price_first: float | None, price_second: float | None) -> float | None:
    """Pinnacle's no-vig chance of the first side (home or over) from both prices; None if either price is missing."""
    if price_first is None or price_second is None:
        return None
    a, b = 1 / american_to_decimal(price_first), 1 / american_to_decimal(price_second)
    return a / (a + b)


def fair_line(land: Landing, kind: str, close: float, nv_first: float) -> float:
    """Pinnacle's fair number given its closing line and the no-vig chance of the home side (spreads) or the over (totals, props)."""
    shift = (nv_first - 0.5) / land.slope(close)
    return close - shift if kind == "spread" else close + shift


def chance_at(land: Landing, kind: str, close: float, nv_first: float, line: float, side: str) -> float:
    """Pinnacle's no-vig closing chance that a bet at `line` on `side` wins, pushes left out. `side`: home/away or over/under."""
    win, _, lose = land.probs(fair_line(land, kind, close, nv_first), line, side)
    return win / (win + lose) if win + lose else 0.5


def clv_priced(land: Landing, kind: str, close: float, nv_first: float, line: float, side: str, price: float) -> float:
    """Closing-line value after the price on one scale: Pinnacle's priced closing chance of the bet minus the chance `price` needs."""
    return round(chance_at(land, kind, close, nv_first, line, side) - 1 / american_to_decimal(price), 4)


# ----------------------------------------------------------------------------------------------------------------- props

# Window around a line for each stat's landing table: yardage lines sit on a wide scale; counts land on whole numbers.
PROP_WINDOW = {"receiving_yards": 2.5, "rushing_yards": 2.5, "passing_yards": 5.0, "pts": 0.5, "pra": 1.0}
PROP_MIN_N = 100
PROP_MIN_SCALED = 60        # the pooled, scaled table spans many lines, so fewer games still give a usable shape (81 NFL passing-yards games)
_PROP_ROWS: dict = {}
_PROP_LANDS: dict = {}


def prop_rows(con, sport: str, stat: str) -> list[tuple[float, float]]:
    """(last line before the start, what the player did) for every graded player-game of one prop stat in `prop_evals`. Built once per
    process. Results of games already played only: it grades, it never picks."""
    key = (sport, stat)
    if key not in _PROP_ROWS:
        rows = con.execute("""SELECT line, outcome FROM (
                                SELECT line, outcome, row_number() OVER (PARTITION BY player_id, stat, start_utc ORDER BY ts_utc DESC) AS rn
                                FROM prop_evals WHERE coalesce(sport, 'NFL') = ? AND stat = ? AND outcome IS NOT NULL AND line IS NOT NULL)
                              WHERE rn = 1""", [sport, stat]).fetchall()
        _PROP_ROWS[key] = [(float(a), float(b)) for a, b in rows]
    return _PROP_ROWS[key]


def prop_landing(con, sport: str, stat: str, close: float) -> Landing | None:
    """A landing table for one prop stat around `close`, like the NFL spread table built from real finals.

    1. Player-games whose own line sat near `close`, when there are at least PROP_MIN_N of them (counts such as receptions, threes).
    2. Otherwise every player-game whose line was within half to one and a half times `close`, its result moved to `close` in
       proportion (a 50-yard line that went 10 over becomes 10 x close / 50 over). Yardage is the case: few games sit near any one line.
    None when even that has fewer than PROP_MIN_SCALED: the pick then has no closing chance and says so (never a guess)."""
    key = (sport, stat, close)
    if key in _PROP_LANDS:
        return _PROP_LANDS[key]
    rows = prop_rows(con, sport, stat)
    w = PROP_WINDOW.get(stat, 0.5)
    land = None
    if sum(1 for l, _ in rows if abs(l - close) <= w) >= PROP_MIN_N:
        land = _PROP_LANDS.get((sport, stat)) or Landing(rows, "total", window=w, min_n=PROP_MIN_N)
        _PROP_LANDS[(sport, stat)] = land           # one near-line table per stat; it caches its own lines
    elif close > 0:
        scaled = [(close, close + (o - l) * close / l) for l, o in rows if l > 0 and 0.5 <= l / close <= 1.5]
        if len(scaled) >= PROP_MIN_SCALED:
            land = Landing(scaled, "total", window=0.0, min_n=PROP_MIN_SCALED)
    _PROP_LANDS[key] = land
    return land


def prop_moved_chance(con, sport: str, stat: str, close: float, nv_over: float, line: float, side: str) -> float | None:
    """Pinnacle's no-vig closing chance of a prop bet at `line` when its closing line was `close` (different). `side`: over/under."""
    land = prop_landing(con, sport, stat, close)
    if land is None:
        return None
    try:
        return chance_at(land, "total", close, nv_over, line, side)
    except ValueError:      # too few past player-games near that line
        return None


# ----------------------------------------------------------------------------------------------------------------- teaser legs

def teaser_leg_expectations(land: Landing, home_close: float, nv_home: float, side: str, bet_line: float, points: float = 6.0
                            ) -> tuple[float, float]:
    """(E_bet, E_close) for one teaser leg (Kylor's note 4).

    E_bet: Pinnacle's priced closing chance that the teased line Kylor held covers (the team's spread when the ticket was sent, plus the
    teaser points). E_close: the same chance for the closing line teased, which is what the 2015-2026 history's legs held.
    `bet_line` is the team's own spread at send (+2.5 for an underdog); `side` home or away; `home_close` Pinnacle's closing home spread."""
    team_close = home_close if side == "home" else -home_close
    out = []
    for team_line in (bet_line + points, team_close + points):
        home_line = team_line if side == "home" else -team_line
        out.append(chance_at(land, "spread", home_close, nv_home, home_line, side))
    return out[0], out[1]
