"""Elite plan item 6 (decision 0073): quarter-Kelly stakes with caps and a hard stop, run in SHADOW only.

Nothing here changes a live stake. Every pick and teaser ticket first seen since `SINCE` gets one frozen row in `shadow_stakes` with the stake
these rules would give it, beside the stake it actually carried (`live_units`). Money still comes only from the playbook's grade sizes and
decision 0062's teaser rule, under the NFL 10-unit stop, until Kylor decides otherwise in a review session.

The rules (plan item 6, Kylor's money answers of Dec 16: $50 a unit, no bankroll, stop at a 20% loss):
- A notional bankroll of 50 units, so 1 unit = 2% and 10 units = 20%.
- Stake = the smaller of the grade cap (A 1 unit, B half) and a quarter of Kelly at the LANE's low end of closing-line value after the price
  (two standard errors below its average, from the scorecard's lane since its start), rounded down to a half unit; under a half unit is $0.
  Teaser tickets keep decision 0062's size (`teasers.ticket_units`), the same quarter-Kelly arithmetic on the leg rate.
- Caps, all in units: 1 a game across every market and teaser leg; 3 a day and 8 a week (Mountain dates of the games); one shared cause
  (the same news event, or the same game's script) is one exposure of 1 unit, and a second bet on a cause already carrying money goes at half size.
- Hard stop: real money down 10 units since `SINCE`, across every lane, makes every shadow stake $0 until a review session.
- A lane promoted to money pauses at -5 units within its first 50 staked picks (counted here on its shadow stakes).
"""
from __future__ import annotations

import math
from datetime import datetime, timedelta, timezone

BANKROLL_UNITS = 50.0
KELLY_FRACTION = 0.25
GRADE_CAP = {"A": 1.0, "B": 0.5}
STEP = 0.5
GAME_CAP, DAY_CAP, WEEK_CAP, CAUSE_CAP = 1.0, 3.0, 8.0, 1.0
HARD_STOP = -10.0
PAUSE_UNITS, PAUSE_PICKS = -5.0, 50
SINCE = datetime(2026, 12, 17, 7, 0)            # naive UTC: midnight Dec 17 MT, the same start as the bars (decision 0069)

SCHEMA = """
CREATE TABLE IF NOT EXISTS shadow_stakes (
  key VARCHAR PRIMARY KEY, issued_utc TIMESTAMP, logged_utc TIMESTAMP, lane VARCHAR, sport VARCHAR, events VARCHAR, day DATE, week VARCHAR,
  cause VARCHAR, grade VARCHAR, price DOUBLE, edge_low DOUBLE, kelly_units DOUBLE, units DOUBLE, reason VARCHAR, live_units DOUBLE)
"""


def floor_step(u: float) -> float:
    """Down to a half unit; under a half unit is 0."""
    return math.floor(u / STEP + 1e-9) * STEP if u >= STEP - 1e-9 else 0.0


def kelly(p: float, price: float) -> float:
    """Full Kelly fraction of the bankroll for a bet that wins with chance p at an American price (pushes left out); never below 0."""
    b = (100 / -price) if price < 0 else (price / 100)
    return max(0.0, (p * b - (1 - p)) / b)


def chance_needed(price: float) -> float:
    return (-price / (-price + 100)) if price < 0 else (100 / (price + 100))


def kelly_units(edge_low: float | None, price: float, grade: str) -> float:
    """The stake before caps: a quarter of Kelly at the lane's low-end edge, at most the grade cap, rounded down to a half unit."""
    if edge_low is None or edge_low <= 0 or grade not in GRADE_CAP:
        return 0.0
    u = KELLY_FRACTION * kelly(chance_needed(price) + edge_low, price) * BANKROLL_UNITS
    return floor_step(min(u, GRADE_CAP[grade]))


def apply_caps(units: float, events: list[str], day, week: str, cause: str | None, book: list[dict]) -> tuple[float, str]:
    """(units, the cap that bound or '') against `book`: earlier shadow stakes with money, each {units, events, day, week, cause}."""
    if units <= 0:
        return 0.0, ""
    why = ""
    if cause and any(b["cause"] == cause for b in book):
        units, why = units / 2, "second bet on the same cause: half size"
    room = [(GAME_CAP - sum(b["units"] for b in book if ev in b["events"]), f"game cap {GAME_CAP:g} unit") for ev in events]
    room += [(DAY_CAP - sum(b["units"] for b in book if b["day"] == day), f"day cap {DAY_CAP:g} units"),
             (WEEK_CAP - sum(b["units"] for b in book if b["week"] == week), f"week cap {WEEK_CAP:g} units")]
    if cause:
        room.append((CAUSE_CAP - sum(b["units"] for b in book if b["cause"] == cause), f"shared-cause cap {CAUSE_CAP:g} unit"))
    left, tight = min(room, key=lambda r: r[0])
    if left < units - 1e-9:
        units, why = left, tight
    out = floor_step(units)
    return out, (why if out > 0 or why else "under a half unit after the caps")


def paused(profits: list[float]) -> bool:
    """A promoted lane pauses when its running result reaches -5 units within its first 50 staked picks."""
    run = 0.0
    for p in profits[:PAUSE_PICKS]:
        run += p
        if run <= PAUSE_UNITS + 1e-9:
            return True
    return False


def real_units(con, since: datetime | None = None) -> float:
    """Real money won or lost since `since` (default SINCE, read at call time), in units, across every lane: staked playbook picks plus
    teaser tickets."""
    from engine.picks import playbook
    since = since or SINCE
    try:
        pb = float(con.execute("SELECT coalesce(sum(g.profit_units), 0) FROM playbook_grades g JOIN playbook_picks p USING (pick_key) "
                               "WHERE p.units > 0 AND p.first_seen_utc >= ?", [since]).fetchone()[0])
    except Exception:
        pb = 0.0
    return pb + playbook.teaser_profit_units(con, since)


def lane_of(sport: str, market: str) -> str | None:
    """The scorecard lane a pick belongs to (scorecard.LANES labels)."""
    if market == "prop":
        return f"{sport} props"
    if sport == "NBA":
        return "NBA full-game"
    return f"{sport} {'team totals' if market == 'team_total' else 'spreads and totals'}"


def lane_edge_low(con, cfg: dict, lane: str) -> float | None:
    """The lane's closing-line value after the price, two standard errors below its average, since the scorecard's start for it."""
    from engine.picks import playbook
    from engine.reports import scorecard
    row = next((r for r in scorecard.LANES if r[0] == lane), None)
    if row is None:
        return None
    _, sport, sql, day, *_ = row
    mean, n, luck = playbook.clv_one_scale(con, f"p.sport = ? AND {sql} AND p.first_seen_utc >= ?", [sport, scorecard._since(cfg, sport, day)])
    return None if mean is None or luck is None else mean - luck


def _mt(cfg: dict, t: datetime):
    from engine import config
    local = t.replace(tzinfo=timezone.utc).astimezone(config.display_tz(cfg))
    y, w, _ = local.isocalendar()
    return local.date(), f"{y}-W{w:02d}"


def _cause(con, sport: str, eid: str, news_led, first_seen) -> str:
    if news_led:
        try:
            k = con.execute("SELECT key FROM news_events WHERE event_id = ? AND logged_utc <= ? ORDER BY logged_utc DESC LIMIT 1",
                            [eid, first_seen]).fetchone()
            if k:
                return f"news|{k[0]}"
        except Exception:
            pass
        return f"news|{eid}"
    return f"game|{eid}"


def _book(con) -> list[dict]:
    return [{"units": u, "events": (e or "").split(","), "day": d, "week": w, "cause": c}
            for u, e, d, w, c in con.execute("SELECT units, events, day, week, cause FROM shadow_stakes WHERE units > 0").fetchall()]


def _lane_shadow_profits(con, lane: str) -> list[float]:
    """Shadow profit of a lane's shadow-staked picks, in issue order, from their graded results."""
    from engine.picks import grade as g
    rows = con.execute("""SELECT s.units, s.price, gr.result FROM shadow_stakes s JOIN playbook_grades gr ON gr.pick_key = s.key
                          WHERE s.lane = ? AND s.units > 0 ORDER BY s.issued_utc""", [lane]).fetchall()
    return [g.profit(u, p, r) for u, p, r in rows if r in ("W", "L", "P")]


def shadow(con, cfg: dict, now: datetime | None = None) -> list[str]:
    """Log a frozen shadow stake for every pick and teaser ticket first seen since SINCE that has none, in issue order. Never touches
    playbook_picks, teaser_tickets or any live stake. Returns problem lines only."""
    con.execute(SCHEMA)
    now = (now or datetime.now(timezone.utc)).replace(tzinfo=None)
    seen = {r[0] for r in con.execute("SELECT key FROM shadow_stakes").fetchall()}
    items = []
    try:
        nl = "p.news_led" if "news_led" in {r[0] for r in con.execute("DESCRIBE playbook_picks").fetchall()} else "NULL"
        for row in con.execute(f"""SELECT p.pick_key, p.first_seen_utc, p.sport, p.event_id, p.market, p.grade, p.price, p.kickoff_utc,
                                    p.units, {nl} FROM playbook_picks p WHERE p.first_seen_utc >= ?""", [SINCE]).fetchall():
            if row[0] not in seen:
                items.append(("pick",) + tuple(row))
    except Exception:
        pass
    try:
        for key, sent, la, lb, units, price in con.execute("SELECT ticket_key, sent_utc, leg_a, leg_b, units, price FROM teaser_tickets "
                                                            "WHERE sent_utc >= ?", [SINCE]).fetchall():
            if key in seen:
                continue
            legs = con.execute("SELECT event_id, kickoff_utc FROM teaser_legs WHERE leg_key IN (?, ?)", [la, lb]).fetchall()
            items.append(("ticket", key, sent, "NFL", [e for e, _ in legs], "teaser", "A", price, min(k for _, k in legs), units, None))
    except Exception:
        pass
    items.sort(key=lambda x: x[2])
    if not items:
        return []
    from engine.picks import teasers
    stopped = real_units(con) <= HARD_STOP + 1e-9
    edges, pauses = {}, {}
    for kind, key, first, sport, eid, market, grade, price, kick, live, news_led in items:
        events = eid if kind == "ticket" else [eid]
        lane = "NFL teasers" if kind == "ticket" else lane_of(sport, market)
        day, week = _mt(cfg, kick)
        cause = None if kind == "ticket" else _cause(con, sport, eid, news_led, first)
        edge = None
        if kind == "ticket":
            base, why = floor_step(float(teasers.settings(cfg).get("ticket_units", 1.0))), "decision 0062 ticket size"
        else:
            if lane not in edges:
                edges[lane] = lane_edge_low(con, cfg, lane)
                pauses[lane] = paused(_lane_shadow_profits(con, lane))
            edge = edges[lane]
            base = kelly_units(edge, float(price), grade)
            why = "quarter Kelly at the lane's low end" if base > 0 else \
                ("lane's low end at or below 0" if edge is not None else "lane has too few closes for a low end")
            if base > 0 and pauses[lane]:
                base, why = 0.0, f"lane paused: down {-PAUSE_UNITS:g} units within its first {PAUSE_PICKS} staked picks"
        if stopped:
            units, reason = 0.0, f"hard stop: real money down {-HARD_STOP:g} units since {SINCE:%b %-d}; review session needed"
        else:
            units, cap = apply_caps(base, events, day, week, cause, _book(con))
            reason = cap or why
        con.execute("INSERT INTO shadow_stakes VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?) ON CONFLICT DO NOTHING",
                    [key, first, now, lane, sport, ",".join(events), day, week, cause, grade, price, edge, base, units, reason, live])
    return []


def summary(con) -> str:
    """One scorecard line: what the shadow rules would have staked, what held them back, and the hard stop's distance."""
    try:
        rows = con.execute("SELECT lane, units, live_units, reason FROM shadow_stakes").fetchall()
    except Exception:
        return "• Shadow stakes (not bets): none logged yet."
    money = [r for r in rows if r[1] > 0]
    held: dict[str, int] = {}
    for r in rows:
        if r[1] <= 0:
            held[r[3]] = held.get(r[3], 0) + 1
    top = "; ".join(f"{k} {v}" for k, v in sorted(held.items(), key=lambda x: -x[1])[:3]) or "nothing held back"
    ru = real_units(con)
    return (f"• Shadow stakes (not bets; decision 0073): {len(rows)} picks and tickets since {SINCE:%b %-d}, {len(money)} would carry money, "
            f"{sum(r[1] for r in money):.1f} units against {sum((r[2] or 0) for r in rows):.1f} actually staked. Held back: {top}. "
            f"Real money since {SINCE:%b %-d}: {ru:+.1f} units; the hard stop is at {HARD_STOP:+g}.")


def simulate_hard_stop(p_leg: float, tickets: int, units: float = 1.0, runs: int = 20000, seed: int = 6, price: float = -110.0) -> float:
    """The chance a run of 2-team teaser tickets reaches the hard stop, each ticket winning p_leg squared (pushes left out)."""
    import random
    rnd = random.Random(seed)
    b = (100 / -price) if price < 0 else price / 100
    p = p_leg * p_leg
    trips = 0
    for _ in range(runs):
        run = 0.0
        for _ in range(tickets):
            run += units * b if rnd.random() < p else -units
            if run <= HARD_STOP + 1e-9:
                trips += 1
                break
    return trips / runs
