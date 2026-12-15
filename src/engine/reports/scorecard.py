"""The Monday scorecard (Kylor, Dec 1: "yes build the monday scorecard").

One Telegram line per lane, every Monday on the first read after 9am Mountain: is the lane beating the closing line, its luck range, and how
far it is from its verdict (the count and date each lane is judged on, from decisions 0044 and 0048 and the charter's yardsticks). It is a
report: it changes no pick, stake, lane state or threshold. Sent as kind `recap`; also `engine scorecard`. Below the lanes, the move test
(decision 0063, `move_test.py`): the share of the model's disagreement that Pinnacle's close later agreed with, per sport and market.

Closing-line value is "after the price" on one scale for every market (decision 0044, `playbook.clv_one_scale`): Pinnacle's closing chance
of the bet minus the chance Wagerhouse's price needed. Sent and tracked picks are counted together, because a tracked pick is the same
method at $0; the line says which the lane is now.
"""
from __future__ import annotations

from datetime import datetime, timezone

# (label, sport, SQL on playbook_picks p, counted since, picks for a verdict, when to look, what decides it).
# Since dates: the day the lane's current state began (decision 0044, Nov 30) or the sport's live_since for lanes staked throughout.
# Targets and dates are the written paths back (decision 0044's table) and the charter's yardsticks; this file only reports them.
LANES = [
    ("NFL spreads and totals", "NFL", "p.market IN ('side','total')", "2026-12-02", 25,
     "at 25 staked picks", "review line below -1.5% (charter; decision 0049)"),
    ("NFL team totals", "NFL", "p.market = 'team_total'", "2026-11-30", 40,
     "Jan 5", "back if above +0.5% (decision 0044)"),
    ("College spreads and totals", "College", "p.market IN ('side','total')", None, 60,
     "about Jan 12", "kept above 0%, tracked below -1% (research 28)"),
    ("College team totals", "College", "p.market = 'team_total'", "2026-11-30", 60,
     "about Jan 12", "back if above 0% and 53.5% at the price (decision 0044)"),
    ("NBA full-game", "NBA", "p.market IN ('side','total','team_total')", "2026-11-30", 50,
     "Jan 15", "back if above 0% and the level fix passes (decision 0044)"),
    ("NFL props", "NFL", "p.market = 'prop'", None, 300,
     "at 300 picks", "kept if above 0% (charter yardstick)"),
    ("NBA props", "NBA", "p.market = 'prop'", None, 300,
     "at 300 picks", "kept if above 0% (charter yardstick)"),
]


def verdict(mean: float | None, n: int, luck: float | None) -> str:
    """Plain words for a closing-line value and its luck range (two standard errors)."""
    if mean is None or n < 10 or luck is None:
        return "too few to tell"
    if mean - luck > 0:
        return "beating the close, beyond luck"
    if mean + luck < 0:
        return "losing to the close, beyond luck"
    return "inside luck, no answer yet"


def _since(cfg: dict, sport: str, day: str | None) -> datetime:
    from engine.picks import playbook
    if day is None:
        return playbook.live_since_utc(cfg, sport)
    return playbook.live_since_utc({**cfg, "playbook": {**(cfg.get("playbook") or {}), "live_since": day}}, sport)


def _state(cfg: dict, sport: str, market_sql: str) -> str:
    """'sent' or 'tracked, not sent', from the live switches (drift guard rule 4: generated from config)."""
    from engine.picks import playbook
    st = playbook.settings(cfg, sport)
    if "prop" in market_sql and "<>" not in market_sql:
        return "sent" if st.get("props_stake", True) else "tracked, not sent"
    if st.get("full_game") == "paper":
        return "tracked, news picks sent" if st.get("news_picks") else "tracked, not sent"
    if "team_total" in market_sql and "team_total" in (st.get("paper_markets") or []):
        return "tracked, news picks sent" if st.get("news_picks") else "tracked, not sent"
    return "sent"


def record(con, where: str, args: list) -> tuple[int, int, int, float]:
    """(won, lost, pushed, units at 1 unit a pick) over graded picks matching `where`, sent and tracked alike (nominal stake for $0 picks)."""
    rows = con.execute(f"""SELECT g.result, coalesce(g.nominal_profit, g.profit_units) FROM playbook_grades g JOIN playbook_picks p USING (pick_key)
                           WHERE g.result IN ('W','L','P') AND {where}""", args).fetchall()
    w, l, pu = (sum(r[0] == x for r in rows) for x in "WLP")
    return w, l, pu, sum(r[1] or 0 for r in rows)


def prop_gap_needed(st: dict, price: float = -110.0) -> float:
    """How far (in chance) the props model must disagree with Pinnacle for a prop at `price` both ways to clear the edge bar, at the
    model's weight in the blend: edge = weight x gap - (chance the price needs - 0.5)."""
    from engine.picks import playbook
    w = float(st["weights"]["prop"])
    return float("inf") if w <= 0 else (st["min_edge"]["prop"] + playbook.chance_needed(price) - 0.5) / w


def props_line(con, cfg: dict, label: str, sport: str, sql: str, moves: list | None) -> str:
    """Decision 0064: a props lane whose pick rule cannot issue at today's settings is judged on its paper suggestions (the model's 5%+
    disagreements with Pinnacle, every version, at Pinnacle's price) and on the move test, not on a pick count it can never reach."""
    from engine.models import props
    from engine.picks import playbook
    st = playbook.settings(cfg, sport)
    gap, check = prop_gap_needed(st), float(st["check_points"]["prop"])
    if gap >= check:
        rule = (f"The pick rule cannot issue at today's settings: the model counts {st['weights']['prop']:.0%} against Pinnacle, so a prop "
                f"at -110 needs a {100 * gap:.0f}-point disagreement to clear the {100 * st['min_edge']['prop']:.0f}% bar, and "
                f"{100 * check:.0f}+ points is held for research. Judged instead on")
    else:
        rule = "Also judged on"
    try:
        rec = props.paper_record(con, sport)
    except Exception:
        rec = {"graded": 0}
    if rec.get("graded"):
        clv = "" if rec.get("clv") is None else (f"; {100 * rec['clv']:+.1f}% against the close on {rec['n_clv']:,}"
                                                 + ("" if rec.get("clv_luck") is None else f" (luck ±{100 * rec['clv_luck']:.1f}%)")
                                                 + f". {verdict(rec['clv'], rec['n_clv'], rec.get('clv_luck')).capitalize()}")
        paper = (f"the paper suggestions (the model's 5%+ disagreements, every version, at Pinnacle's price): {rec['won']}-{rec['lost']}, "
                 f"{rec['units']:+.1f} units (luck ±{rec['luck']:.1f}){clv}.")
    else:
        paper = "the paper suggestions: none graded yet."
    mv = next((m for m in (moves or []) if m[0] == sport and m[1] == "prop"), None)
    move = "" if mv is None or mv[3] is None else f" Move test: {mv[3]:+.2f} (luck ±{mv[4]:.2f}) on {mv[2]:,}, {mv[5]}."
    return f"• {label} ({_state(cfg, sport, sql)}): {rule} {paper}{move}"


def lane_lines(con, cfg: dict, moves: list | None = None) -> list[str]:
    """Closing-line value and record over every pick since the sport went live (sent and tracked: the same method); the count toward the
    verdict starts when the lane's current state began, as its path back says. Props lanes: `props_line` (decision 0064)."""
    from engine.picks import playbook
    out = []
    for label, sport, sql, day, target, when, rule in LANES:
        if sql == "p.market = 'prop'":
            out.append(props_line(con, cfg, label, sport, sql, moves))
            continue
        start, since = _since(cfg, sport, None), _since(cfg, sport, day)
        where = f"p.sport = ? AND {sql} AND p.first_seen_utc >= ?"
        try:
            mean, n, luck = playbook.clv_one_scale(con, where, [sport, start])
            w, l, pu, units = record(con, where, [sport, start])
            _, toward, _ = playbook.clv_one_scale(con, where, [sport, since])
        except Exception:
            mean, n, luck, w, l, pu, units, toward = None, 0, None, 0, 0, 0, 0.0, 0
        rec = f"{w}-{l}" + (f"-{pu}" if pu else "") + f", {units:+.1f} units at 1 unit a pick"
        clv = "no picks with a close yet" if mean is None else \
            f"{100 * mean:+.1f}% against the close on {n}" + ("" if luck is None else f" (luck ±{100 * luck:.1f}%)")
        so_far = f"{min(toward, target)} of {target}" + (f" since {day[5:7].lstrip('0')}/{day[8:].lstrip('0')}" if day else "")
        out.append(f"• {label} ({_state(cfg, sport, sql)}): {rec}; {clv}. {verdict(mean, n, luck).capitalize()}. "
                   f"{so_far}; judged {when}, {rule}.")
    return out


def teaser_line(con, cfg: dict) -> str:
    from engine.picks import teasers
    st = teasers.settings(cfg)
    be = teasers.breakeven(st["price"])
    since = st.get("underdog_since") or "2026-12-01"
    try:
        w, l = con.execute("SELECT count(*) FILTER (WHERE g.result='W'), count(*) FILTER (WHERE g.result='L') FROM teaser_legs t "
                           "JOIN teaser_grades g USING (leg_key) WHERE t.line > 0 AND t.first_seen_utc >= ?",
                           [datetime.fromisoformat(str(since))]).fetchone()
        bw, bl = con.execute("SELECT count(*) FILTER (WHERE g.result='W'), count(*) FILTER (WHERE g.result='L') FROM teaser_legs t "
                             "JOIN teaser_grades g USING (leg_key) WHERE t.line > 0 AND t.first_seen_utc < ?",
                             [datetime.fromisoformat(str(since))]).fetchone()
    except Exception:       # no teaser tables yet
        w, l, bw, bl = 0, 0, 0, 0
    n = w + l
    rate = "no graded legs yet" if not n else f"{w}-{l} ({w / n:.1%}, luck range {teasers.luck(w, n)})"
    target = int(st.get("underdog_review_legs", 100))
    before = f" (before then: {bw}-{bl})" if bw + bl else ""
    return (f"• NFL underdog teaser legs (sent): {rate} since {since}{before}; needs {be:.1%}. {min(n, target)} of {target}; "
            f"review if below {be:.1%} at {target} (decision 0048).")


def text(con, cfg: dict, now: datetime | None = None) -> str:
    from engine import config
    now = now or datetime.now(timezone.utc)
    local = now.astimezone(config.display_tz(cfg))
    since = _since(cfg, "NFL", None).replace(tzinfo=timezone.utc).astimezone(config.display_tz(cfg))
    head = (f"SCORECARD, {local:%a %b %-d} (not a bet). Nothing to do. One line per lane since {since:%b %-d}, sent and tracked picks "
            "together: record, then closing-line value after Wagerhouse's price (above 0 = beating the market; it settles long before the record does).")
    from engine.reports import move_test, redteam
    try:
        results = move_test.results(con)      # decision 0063: the luck-free yardstick, beside the closing-line value
        moves = move_test.lines(con, results)
    except Exception as e:                    # a missing table never stops the scorecard
        results, moves = None, [f"MOVE TEST: not available ({type(e).__name__})."]
    red = redteam.summary(con)                # decision 0063: outside picks, a check on them only
    return "\n".join([head, teaser_line(con, cfg), *lane_lines(con, cfg, results), *moves, *([red] if red else [])])


def due(now_local: datetime, last_sent: str | None) -> bool:
    """Monday, from 9am Mountain, once a day."""
    return now_local.weekday() == 0 and now_local.hour >= 9 and last_sent != now_local.date().isoformat()
