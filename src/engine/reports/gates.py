"""The pre-registered go/no-go bars for every lane that is not real money today (decision 0069; elite plan §2,
`docs/handoffs/2026-12-16-elite-plan/PLAN.md`). Kylor signed them on Dec 16, 2026, before any of the picks they count were issued.

A lane goes to real money only when ALL five gates pass on picks first issued on or after BARS_FROM, and then only with a decision note
and Kylor's yes on a fixed review date. This file only reports: it changes no pick, stake, lane state or threshold.

  1. scoring   every graded pick's closing-line value uses Pinnacle's closing price as well as its line (`clv_priced`)
  2. move test the close agrees with >= 0.20 of the model's disagreement, the low end of its luck range >= 0.05, on 100+ games
  3. money     closing-line value after Wagerhouse's price: mean at or above the lane's floor and its low end above 0, on its sample
  4. results   wins and units not below what the close expected by more than luck (a veto, never a pass on its own)
  5. drawdown  simulated at the proposed stake when a lane is put forward (10-unit hard stop); not judged before that

Sample sizes and floors (plan §2, corrected for Kylor's note 3): full-game lanes 100 picks at a +1.0% floor (a true +1.0% passes about
half the time, +1.5% about 92%); props 300 at 0. The news desk and the steam test have their own bars in their own notes.
"""
from __future__ import annotations

from datetime import date, datetime, timezone

# Elite plan item 7 (decision 0074): the only days a lane's state may change, every year: Jan 5, Feb 15 (football season end), Apr 20 (NBA
# season end), Sep 1 (football preseason). A stop tripping or a bug fix is the only other way (charter drift guard 7).
REVIEW_DAYS = ((1, 5), (2, 15), (4, 20), (9, 1))
# Each lane's first look; after that, every fixed date until it passes or is cut. Labels match scorecard.LANES and the self-review.
FIRST_LOOK = {
    "NFL spreads and totals": date(2027, 2, 15),
    "NFL team totals": date(2027, 1, 5),
    "College spreads and totals": date(2027, 2, 15),
    "College team totals": date(2027, 2, 15),
    "NBA full-game": date(2027, 2, 15),
    "NFL props": date(2027, 2, 15),
    "NBA props": date(2027, 4, 20),
    "NFL news desk (timing)": date(2027, 1, 5),
    "NFL underdog teasers (sent)": date(2027, 2, 15),
}


def is_review_day(d: date) -> bool:
    return (d.month, d.day) in REVIEW_DAYS


def next_review(after: date) -> date:
    """The first fixed review date strictly after `after`."""
    return min(date(y, m, dd) for y in (after.year, after.year + 1) for m, dd in REVIEW_DAYS if date(y, m, dd) > after)


def review_text(label: str) -> str:
    """'Feb 15, then each fixed review date' for a lane's line on the scorecard."""
    d = FIRST_LOOK.get(label)
    return "on the fixed review dates" if d is None else f"{d:%b %-d}, then each fixed review date (Jan 5, Feb 15, Apr 20, Sep 1)"


BARS_FROM = datetime(2026, 12, 17, 7, 0, tzinfo=timezone.utc)      # midnight Mountain after the bars were committed
MOVE_BAR, MOVE_LOW, MOVE_GAMES = 0.20, 0.05, 100
PRICED_SHARE = 0.95       # gate 1: at least this share of the lane's graded picks graded on the priced close

# label -> (minimum picks, CLV floor after the price, markets whose move test must pass)
LANE_BARS = {
    "NFL spreads and totals": (100, 0.01, ("side", "total")),
    "NFL team totals": (100, 0.01, ("team_total",)),
    "College spreads and totals": (100, 0.01, ("side", "total")),
    "College team totals": (100, 0.01, ("team_total",)),
    "NBA full-game": (100, 0.01, ("side", "total", "team_total")),
    "NFL props": (300, 0.0, ("prop",)),
    "NBA props": (300, 0.0, ("prop",)),
}


def move_gate(moves: list | None, sport: str, markets: tuple) -> tuple[str, str]:
    """('pass' | 'fail' | 'open', text) for the move test on games first priced since BARS_FROM. Every market in the lane must pass."""
    if moves is None:
        return "open", "move test unavailable"
    parts, states = [], []
    for m in markets:
        row = next((r for r in moves if r[0] == sport and r[1] == m), None)
        n, b, luck = (0, None, None) if row is None else (row[2], row[3], row[4])
        if b is None or luck is None or n < MOVE_GAMES:
            states.append("open")
            parts.append(f"{m.replace('_', ' ')} {'' if b is None else f'{b:+.2f} '}on {n} of {MOVE_GAMES}")
            continue
        ok = b >= MOVE_BAR and b - luck >= MOVE_LOW
        states.append("pass" if ok else "fail")
        parts.append(f"{m.replace('_', ' ')} {b:+.2f} (±{luck:.2f}) on {n}")
    state = "fail" if "fail" in states else "open" if "open" in states else "pass"
    return state, ", ".join(parts)


def money_gate(mean: float | None, n: int, luck: float | None, need: int, floor: float) -> tuple[str, str]:
    if mean is None or n < need:
        return "open", f"{n} of {need} picks" + ("" if mean is None else f", {100 * mean:+.1f}% so far")
    ok = mean >= floor and luck is not None and mean - luck > 0
    return ("pass" if ok else "fail"), f"{100 * mean:+.1f}% (±{100 * (luck or 0):.1f}) on {n}, needs {100 * floor:+.1f}% and a low end above 0"


def scoring_gate(priced: int, graded: int) -> tuple[str, str]:
    if not graded:
        return "open", "nothing graded yet"
    share = priced / graded
    return ("pass" if share >= PRICED_SHARE else "fail"), f"{priced} of {graded} on the priced close"


def results_gate(ok: bool | None) -> tuple[str, str]:
    if ok is None:
        return "open", "nothing graded yet"
    return ("pass", "not below the close's expectation") if ok else ("fail", "below what the close expected, beyond luck")


def summary(gates: list[tuple[str, tuple[str, str]]]) -> str:
    """'Gates since Dec 17 (decision 0069): scoring pass (...); move test open (...); ...; drawdown at promotion.'"""
    if all(state == "open" for _, (state, _) in gates):
        body = "none judged yet (" + "; ".join(f"{name}: {text}" for name, (_, text) in gates) + ")"
    else:
        body = "; ".join(f"{name} {state} ({text})" for name, (state, text) in gates)
    return f"Gates since {BARS_FROM:%b %-d} (decision 0069): {body}; drawdown checked when put forward."
