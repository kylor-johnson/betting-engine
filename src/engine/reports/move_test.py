"""The move test (decision 0063, research 40): is the model right before the market is, without waiting on final scores?

For every game and market the engine priced (one row per game and market in `playbook_candidates`; props one per player, stat and game):
    disagreement d = our own number - the market's number when we first saw it
    move         m = Pinnacle's close - the market's number when we first saw it
Fitted m = b x d (least squares through 0). b is the share of our disagreement the closing line later agreed with. 0 = the model knows nothing
the market doesn't learn anyway. The yardstick is 100-500x less noisy than the final score, so it answers in weeks, not seasons.

The bar (research 40 addendum): a market's model passes when the close agrees with at least 0.2 of our disagreement, with the low end of the
luck range above 0, on 100+ games. That is about what it takes to beat Wagerhouse's -110 price. It is the first step of the path back to money
for any tracked lane: (1) passes the move test, (2) tracked picks beat the close after the price, (3) Kylor's yes. This file only reports:
it changes no pick, stake, lane state or threshold.
"""
from __future__ import annotations

import math
from collections import defaultdict
from datetime import timedelta

BAR = 0.2          # share of our disagreement the close must agree with
BAR_GAMES = 100    # games before the bar is judged
MIN_GAMES = 30     # fewer than this: too few to tell

NAMES = {"side": "spreads", "total": "totals", "team_total": "team totals", "prop": "props"}


def fit(ds: list[float], ys: list[float]) -> tuple[float | None, float | None]:
    """Slope through 0 and its standard error."""
    sxx = sum(d * d for d in ds)
    if len(ds) < 3 or sxx == 0:
        return None, None
    b = sum(d * y for d, y in zip(ds, ys)) / sxx
    res = sum((y - b * d) ** 2 for d, y in zip(ds, ys)) / (len(ds) - 1)
    return b, math.sqrt(res / sxx)


def verdict(b: float | None, se: float | None, n: int) -> str:
    if b is None or se is None or n < MIN_GAMES:
        return "too few to tell"
    lo, hi = b - 2 * se, b + 2 * se
    if hi < 0:
        return "points the wrong way, beyond luck"
    if lo <= 0:
        return "no sign it knows anything before the market"
    if b >= BAR and n >= BAR_GAMES:
        return "passes the move test"
    if b >= BAR:
        return f"sees something first; judged at {BAR_GAMES} games"
    return f"sees something first, too little to beat the price (bar {BAR})"


def full_game(con, since=None) -> dict[tuple[str, str], list[tuple[float, float]]]:
    """`since`: only games first priced on or after it (the decision 0069 gates count games after the bars were committed)."""
    rows = con.execute("""SELECT sport, market, event_id, side, own_value, market_value, kickoff_utc, game FROM playbook_candidates
                          WHERE market IN ('side','total','team_total') AND own_value IS NOT NULL AND market_value IS NOT NULL
                          AND first_seen_utc >= ? ORDER BY first_seen_utc""", [_since(since)]).fetchall()
    seen, out = set(), defaultdict(list)
    for sport, market, eid, side, own, mkt, kick, game in rows:
        ent = side.split("_")[0] if market == "team_total" else ""
        if (eid, market, ent) in seen:
            continue
        seen.add((eid, market, ent))
        if market == "team_total":
            away, home = game.split(" at ", 1)
            r = con.execute("""SELECT line FROM derivative_snapshots WHERE source='Pinnacle' AND sport=? AND home=? AND away=?
                               AND market='team_total' AND period='Game' AND description=? AND ts_utc < ? AND ts_utc > ?
                               ORDER BY ts_utc DESC LIMIT 1""", [sport, home, away, ent, kick, kick - timedelta(hours=8)]).fetchone()
            close = None if r is None else r[0]
        else:
            col = "home_spread" if market == "side" else "total"
            r = con.execute(f"""SELECT {col} FROM line_snapshots WHERE source='pinnacle' AND event_id=? AND ts_utc <= ? AND {col} IS NOT NULL
                                ORDER BY ts_utc DESC LIMIT 1""", [eid, kick]).fetchone()
            close = None if r is None else (-r[0] if market == "side" else r[0])
        if close is not None:
            out[(sport, market)].append((own - mkt, close - mkt))
    return out


def props(con, since=None) -> dict[tuple[str, str], list[tuple[float, float]]]:
    """Props: the disagreement and the move are in chance of the over, at the same line as Pinnacle's last read before the game."""
    rows = con.execute("""SELECT sport, cand_key, event_id, own_value, market_value, kickoff_utc, line FROM playbook_candidates
                          WHERE market='prop' AND own_value IS NOT NULL AND market_value IS NOT NULL AND first_seen_utc >= ?""",
                       [_since(since)]).fetchall()
    seen, out = set(), defaultdict(list)
    for sport, key, eid, own, mkt, kick, line in rows:
        parts = key.split("|")
        ent = "|".join(parts[2:5])
        if (eid, ent) in seen:
            continue
        seen.add((eid, ent))
        r = con.execute("""SELECT line, market_p_over FROM prop_evals WHERE coalesce(sport,'NFL')=? AND player_id=? AND stat=?
                           AND market_p_over IS NOT NULL AND ts_utc < ? AND ts_utc > ? ORDER BY ts_utc DESC LIMIT 1""",
                        [sport, parts[2], parts[3], kick, kick - timedelta(hours=12)]).fetchone()
        if r is not None and r[0] == line:
            out[(sport, "prop")].append((own - mkt, r[1] - mkt))
    return out


def _since(since):
    from datetime import datetime
    if since is None:
        return datetime(2000, 1, 1)
    return since.replace(tzinfo=None) if getattr(since, "tzinfo", None) else since


def results(con, since=None) -> list[tuple[str, str, int, float | None, float | None, str]]:
    """(sport, market, games, share, luck, verdict) for every sport and market with a priced game (first priced on or after `since`)."""
    groups = full_game(con, since)
    groups.update(props(con, since))
    out = []
    for (sport, market), rs in sorted(groups.items()):
        b, se = fit([r[0] for r in rs], [r[1] for r in rs])
        out.append((sport, market, len(rs), b, None if se is None else 2 * se, verdict(b, se, len(rs))))
    return out


def lines(con, res: list | None = None) -> list[str]:
    """Scorecard lines; one per sport and market. Pass `res` (from `results`) to avoid computing it twice."""
    head = (f"MOVE TEST (is the model right before the market is? the share of our disagreement with the market that Pinnacle's close "
            f"later agreed with; 0 = knows nothing new; the bar back to money is {BAR} on {BAR_GAMES}+ games):")
    out = [head]
    for sport, market, n, b, luck, word in (results(con) if res is None else res):
        share = "n/a" if b is None else f"{b:+.2f} (luck ±{luck:.2f})"
        out.append(f"• {sport} {NAMES.get(market, market)}: {share} on {n}. {word[0].upper() + word[1:]}.")
    return out
