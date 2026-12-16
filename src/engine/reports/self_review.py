"""The weekly self-review (decision 0057; Kylor, Dec 8: "i want this model to learn from itself and get better without me having to do
this over and over again").

Runs every Monday right after the scorecard (and as `engine review`). Two jobs, both by rules written down before the data comes in:

1. **Weights learn.** For each sport and market, the weight on our own number (against the market's) is re-fitted on every graded
   candidate the engine priced. It moves only when the fitted weight sits outside the current weight's luck range (two standard errors),
   so a hot or cold week cannot move it. It moves by itself only on tracked ($0) markets. On a sent market the review says what it would
   do and waits for Kylor's yes.
2. **Lanes are judged on fixed dates.** Since decision 0074 a lane is looked at only on the fixed review dates (Jan 5, Feb 15, Apr 20,
   Sep 1; `gates.REVIEW_DAYS`), from its first look in `gates.FIRST_LOOK`. On it, its closing-line value after Wagerhouse's price decides,
   with no session needed:
   - beating the close beyond luck and above its bar: PASSED, Kylor is asked (money is never switched on by code, and it also needs the
     five gates of decision 0069);
   - losing beyond luck: FAILED, stays tracked, looked at again on the next fixed review date;
   - inside luck: extended once by the same span; inside luck again = FAILED (no edge shown in two windows).
   The NFL news desk (timing) and the teasers (a money lane: only ever a question to Kylor) are reviewed the same way.

Learned weights live in `data.nosync/learned_weights.json`; every look is a row in `self_reviews`; `docs/lanes/SELF-REVIEW.md` shows both.
Telegram gets one `recap` message, and only when a weight moved or a lane was judged.
"""
from __future__ import annotations

import json
import math
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

from engine import config

LEARNED = config.DATA / "learned_weights.json"
OUT = config.ROOT / "docs" / "lanes" / "SELF-REVIEW.md"
MIN_N = 40            # graded candidates before a weight may move (PLAYBOOK step 4)
WEIGHT_MARKETS = ("side", "total", "team_total", "prop")

SCHEMA = """
CREATE TABLE IF NOT EXISTS self_reviews (
  looked_utc TIMESTAMP, lane VARCHAR, n INTEGER, mean DOUBLE, luck DOUBLE, verdict VARCHAR, action VARCHAR,
  next_date DATE, next_count INTEGER, extended BOOLEAN);
CREATE TABLE IF NOT EXISTS weight_changes (
  changed_utc TIMESTAMP, sport VARCHAR, market VARCHAR, old_weight DOUBLE, new_weight DOUBLE, n INTEGER, se DOUBLE, applied BOOLEAN);
"""

# Review plan per scorecard lane (labels match scorecard.LANES): the first look, on a fixed review date (decision 0074, `gates.FIRST_LOOK`),
# and the closing-line value after the price it must clear to pass (decision 0044's paths back). After a look that is not a pass, the next
# look is the next fixed review date; there are no rolling dates or pick counts any more (they let a lane be judged on any day).
from engine.reports import gates as _gates
PLAN = {
    "NFL spreads and totals": {"date": _gates.FIRST_LOOK["NFL spreads and totals"].isoformat(), "bar": 0.0},
    "NFL team totals": {"date": _gates.FIRST_LOOK["NFL team totals"].isoformat(), "bar": 0.005},
    "College spreads and totals": {"date": _gates.FIRST_LOOK["College spreads and totals"].isoformat(), "bar": 0.0},
    "College team totals": {"date": _gates.FIRST_LOOK["College team totals"].isoformat(), "bar": 0.0},
    "NBA full-game": {"date": _gates.FIRST_LOOK["NBA full-game"].isoformat(), "bar": 0.0},
    "NFL props": {"date": _gates.FIRST_LOOK["NFL props"].isoformat(), "bar": 0.0},
    "NBA props": {"date": _gates.FIRST_LOOK["NBA props"].isoformat(), "bar": 0.0},
}
NEWS_DESK = {"label": "NFL news desk (timing)", "date": _gates.FIRST_LOOK["NFL news desk (timing)"].isoformat(), "min_events": 10}
TEASERS = {"label": "NFL underdog teasers (sent)", "date": _gates.FIRST_LOOK["NFL underdog teasers (sent)"].isoformat()}


# ---------- 1. weights ----------

def fit(rows: list[tuple[float, float, float]]) -> tuple[float, float] | None:
    """(weight, standard error) in outcome ≈ market + w (ours − market), unclipped, from (ours, market, outcome) rows."""
    xs = [o - m for o, m, _ in rows]
    zs = [y - m for _, m, y in rows]
    sxx = sum(x * x for x in xs)
    if len(rows) < 3 or not sxx:
        return None
    w = sum(x * z for x, z in zip(xs, zs)) / sxx
    rss = sum((z - w * x) ** 2 for x, z in zip(xs, zs))
    return w, math.sqrt(rss / (len(rows) - 1) / sxx)


def weight_move(current: float, w: float, se: float) -> float | None:
    """The new weight when the fit is beyond luck of the current one, else None. Clipped to [0, 1] like every playbook weight."""
    if abs(w - current) <= 2 * se:
        return None
    new = round(max(0.0, min(1.0, w)), 3)
    return None if abs(new - current) < 0.005 else new


def _load() -> dict:
    try:
        return json.loads(LEARNED.read_text())
    except (FileNotFoundError, ValueError):
        return {}


def learned_for(sport: str) -> dict[str, float]:
    """The learned weights in force for a sport: {market: weight} (read by playbook.settings when playbook.learned_weights is on)."""
    return {m: float(v["weight"]) for m, v in (_load().get(sport) or {}).items()}


def learn_weights(con, cfg: dict, now: datetime, apply: bool = True) -> list[dict]:
    from engine.picks import playbook
    con.execute(playbook.SCHEMA)
    con.execute(SCHEMA)
    store, out = _load(), []
    pairs = con.execute("SELECT DISTINCT sport, market FROM playbook_candidates WHERE outcome IS NOT NULL ORDER BY 1, 2").fetchall()
    for sport, market in pairs:
        if market not in WEIGHT_MARKETS:
            continue
        st = playbook.settings(cfg, sport)
        current = float(st["weights"].get(market, 0.0))
        rows = playbook.candidate_rows(con, sport, market)
        f = fit(rows)
        tracked = playbook.is_tracked(st, market)
        r = {"sport": sport, "market": market, "n": len(rows), "current": current, "tracked": tracked,
             "fitted": None if f is None else round(f[0], 3), "se": None if f is None else round(f[1], 3), "new": None, "applied": False}
        if f is not None and len(rows) >= MIN_N:
            r["new"] = weight_move(current, *f)
        if r["new"] is not None:
            pc = cfg.get("playbook") or {}
            # decision 0068: frozen weights are reported, never moved (a benchmark that keeps moving is not a benchmark)
            r["applied"] = bool(tracked and apply and pc.get("learned_weights") and not pc.get("freeze_weights"))
            if r["applied"]:
                store.setdefault(sport, {})[market] = {"weight": r["new"], "was": current, "n": len(rows), "se": r["se"],
                                                       "since": now.date().isoformat()}
            con.execute("INSERT INTO weight_changes VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
                        [now.replace(tzinfo=None), sport, market, current, r["new"], len(rows), r["se"], r["applied"]])
        out.append(r)
    if apply:
        LEARNED.parent.mkdir(parents=True, exist_ok=True)
        LEARNED.write_text(json.dumps(store, indent=2, sort_keys=True) + "\n")
    return out


# ---------- 2. lanes ----------

def judge(mean: float | None, n: int, luck: float | None, bar: float, extended: bool) -> tuple[str, bool]:
    """(verdict, extend) for one look. Rules are fixed here, before the data (decision 0057)."""
    if mean is None or luck is None or n < 10:
        return ("NO ANSWER: too few graded" if not extended else "FAILED: too few graded after two windows"), not extended
    if mean - luck > bar:
        return "PASSED: asking Kylor", False
    if mean + luck < 0:
        return "FAILED: losing to the close beyond luck", False
    if not extended:
        return "NO ANSWER: inside luck, extended once", True
    return "FAILED: no edge shown in two windows", False


def _last(con, lane: str):
    return con.execute("SELECT next_date, next_count, extended, verdict FROM self_reviews WHERE lane = ? ORDER BY looked_utc DESC LIMIT 1",
                       [lane]).fetchone()


def _due(con, lane: str, plan: dict, today: date, toward: int) -> tuple[bool, bool]:
    """(due now, already extended once) for a lane."""
    last = _last(con, lane)
    if last is None:
        if "date" in plan:
            return today >= date.fromisoformat(plan["date"]), False
        return toward >= plan["count"], False
    nd, nc, ext, verdict = last
    if verdict.startswith("PASSED") or nd is None and nc is None:
        return False, bool(ext)
    return (nd is not None and today >= nd) or (nc is not None and toward >= nc), bool(ext)


def _record(con, now, lane, n, mean, luck, verdict, action, extend, plan, toward, today):
    nd = nc = None
    if not verdict.startswith("PASSED"):
        nd = _gates.next_review(today)         # decision 0074: the next fixed review date, never a rolling one
    con.execute("INSERT INTO self_reviews VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                [now.replace(tzinfo=None), lane, n, mean, luck, verdict, action, nd, nc, extend])


def review_lanes(con, cfg: dict, now: datetime) -> list[dict]:
    from engine.picks import playbook
    from engine.reports import scorecard
    con.execute(SCHEMA)
    today = now.astimezone(config.display_tz(cfg)).date()
    out = []
    for label, sport, sql, day, _target, _when, _rule in scorecard.LANES:
        plan = PLAN[label]
        start, since = scorecard._since(cfg, sport, None), scorecard._since(cfg, sport, day)
        where = f"p.sport = ? AND {sql} AND p.first_seen_utc >= ?"
        try:
            mean, n, luck = playbook.clv_one_scale(con, where, [sport, start])
            _, toward, _ = playbook.clv_one_scale(con, where, [sport, since])
        except Exception:
            mean, n, luck, toward = None, 0, None, 0
        due, ext = _due(con, label, plan, today, toward)
        if not due:
            continue
        verdict, extend = judge(mean, n, luck, plan["bar"], ext)
        state = scorecard._state(cfg, sport, sql)
        if verdict.startswith("PASSED"):
            action = (f"Send {label} again with real money? Example: its next pick at half a unit ({config.units_text(0.5, 0.5 * config.unit_for(cfg, sport))}). "
                      "Money also needs all five gates on the scorecard (decision 0069). "
                      "Nothing changes until you say yes.") if state != "sent" else "Already sent; keeps going."
        elif verdict.startswith("FAILED"):
            action = ("Stays tracked at $0; its weight keeps learning; looked at again on the next fixed review date." if state != "sent"
                      else f"It is sent. Stop sending {label}? Nothing changes until you say yes.")
        else:
            action = "Looked at again on the next fixed review date."
        _record(con, now, label, n, mean, luck, verdict, action, extend, plan, toward, today)
        out.append({"lane": label, "n": n, "mean": mean, "luck": luck, "verdict": verdict, "action": action})
    out += _special(con, cfg, now, today)
    return out


def _special(con, cfg: dict, now: datetime, today: date) -> list[dict]:
    """The news desk's timing and the teaser legs: dated looks, questions only."""
    out = []
    lane = NEWS_DESK["label"]
    due, ext = _due(con, lane, {"date": NEWS_DESK["date"]}, today, 0)
    if due:
        from engine.reports import news_timing
        ev = [e for e in news_timing.follow(con) if e.get("known") and e.get("final")]
        first = sum(1 for e in ev if (e.get("at_read") or 0) < 0.5 and (e.get("close") or 0) >= 0.5)
        behind = sum(1 for e in ev if (e.get("at_read") or 0) >= 0.5)
        n = len(ev)
        if n < NEWS_DESK["min_events"]:
            verdict = "NO ANSWER: too few events, extended once" if not ext else "FAILED: too few events after two windows"
        elif first > behind:
            verdict = "PASSED: we read QB news before Pinnacle moved more often than after"
        else:
            verdict = "FAILED: Pinnacle had usually moved before our read"
        action = f"{first} first, {behind} behind, {n - first - behind} never moved, of {n}. Its money gate (30 news picks) is unchanged."
        _record(con, now, lane, n, None, None, verdict, action, verdict.startswith("NO ANSWER"), {"date": NEWS_DESK["date"]}, 0, today)
        out.append({"lane": lane, "n": n, "mean": None, "luck": None, "verdict": verdict, "action": action})
    lane = TEASERS["label"]
    due, ext = _due(con, lane, {"date": TEASERS["date"]}, today, 0)
    if due:
        from engine.picks import teasers
        st = teasers.settings(cfg)
        be = teasers.breakeven(st["price"])
        w, l = con.execute("SELECT count(*) FILTER (WHERE g.result='W'), count(*) FILTER (WHERE g.result='L') FROM teaser_legs t "
                           "JOIN teaser_grades g USING (leg_key) WHERE t.line > 0").fetchone()
        n = w + l
        rate = w / n if n else None
        luck = 2 * math.sqrt(rate * (1 - rate) / n) if n else None
        if rate is not None and n >= 30 and rate + luck < be:
            verdict, action = "FAILED: underdog legs below break-even beyond luck", "It is sent. Stop sending teasers? Nothing changes until you say yes."
        else:
            verdict, action = "KEPT: no sign it is below break-even", "Keeps going on its 8-season history."
        _record(con, now, lane, n, rate, luck, verdict, action, False, {"date": TEASERS["date"]}, 0, today)
        con.execute("UPDATE self_reviews SET next_date = ? WHERE lane = ? AND looked_utc = ?",
                    [date(today.year + (1 if today.month >= 2 else 0), 2, 15), lane, now.replace(tzinfo=None)])
        out.append({"lane": lane, "n": n, "mean": rate, "luck": luck, "verdict": verdict, "action": action})
    return out


# ---------- running it ----------

INPUT_LINES: list[str] = []     # this run's per-input Telegram lines (decision 0058), read by telegram_text


def run(con, cfg: dict, now: datetime | None = None, apply: bool = True, inputs: bool = True) -> tuple[list[dict], list[dict]]:
    now = now or datetime.now(timezone.utc)
    weights = learn_weights(con, cfg, now, apply=apply)
    lanes = review_lanes(con, cfg, now) if apply else []
    results = []
    INPUT_LINES.clear()
    if inputs and apply:
        from engine.reports import input_checks
        con.execute(input_checks.SCHEMA)
        first = not con.execute("SELECT 1 FROM input_checks LIMIT 1").fetchall()
        results, changed = input_checks.run(con, now)
        INPUT_LINES.extend(input_checks.telegram_lines(changed, first) if changed else [])
    write(con, cfg, now, weights, results)
    return weights, lanes


def _pct(x: float | None) -> str:
    return "n/a" if x is None else f"{100 * x:+.1f}%"


def telegram_text(weights: list[dict], lanes: list[dict], now_local: datetime) -> str | None:
    """One message, only when something happened; plain words, units first."""
    moved = [w for w in weights if w["new"] is not None]
    if not moved and not lanes and not INPUT_LINES:
        return None
    lines = [f"SELF-REVIEW, {now_local:%a %b %-d} (not a bet)."]
    for w in moved:
        what = "changed by itself (tracked, $0)" if w["applied"] else ("would change; it is sent, so it waits for your yes" if not w["tracked"]
                                                                       else "would change (learning is switched off)")
        lines.append(f"• {w['sport']} {w['market'].replace('_', ' ')}: weight on our own number {w['current']:g} → {w['new']:g}, "
                     f"{what}. Fitted {w['fitted']:g} ± {2 * w['se']:.2f} on {w['n']} graded.")
    for r in lanes:
        clv = "" if r["mean"] is None or r["lane"].startswith("NFL underdog") else \
            f" {_pct(r['mean'])} against the close after the price on {r['n']} (luck ±{100 * (r['luck'] or 0):.1f}%)."
        lines.append(f"• {r['lane']}: {r['verdict']}.{clv} {r['action']}")
    lines += INPUT_LINES
    lines.append("Rules were fixed before the data (decisions 0057, 0058). Full page: docs/lanes/SELF-REVIEW.md")
    return "\n".join(lines)


def write(con, cfg: dict, now: datetime, weights: list[dict], inputs: list[dict] | None = None) -> Path:
    con.execute(SCHEMA)
    tz = config.display_tz(cfg)
    out = ["# Self-review (generated weekly by the engine; do not edit)", "",
           f"Updated {now.astimezone(tz):%a %b %-d, %-I:%M %p} MT. Decision 0057: every Monday after the scorecard the engine re-fits its "
           "weights and judges each lane on its written date, by rules fixed before the data. Money is never switched on or off by code: "
           "a passed lane, or a sent lane that fails, becomes a question to Kylor.", "",
           "## Weights on our own number (learned on graded candidates)", "",
           "A weight moves only when the fit is outside the current weight's luck range (two standard errors), and by itself only on a tracked market. "
           "0 = our number adds nothing to the market's; 1 = trust ours fully.", "",
           "| Sport | Market | Graded | Weight in force | Fitted | Luck range of the fit | Tracked or sent | This week |", "|---|---|---|---|---|---|---|---|"]
    for w in weights:
        rng = "n/a" if w["se"] is None else f"{w['fitted'] - 2 * w['se']:.2f} to {w['fitted'] + 2 * w['se']:.2f}"
        week = ("too few (needs 40)" if w["n"] < MIN_N else "inside luck: kept" if w["new"] is None
                else f"moved to {w['new']:g}" if w["applied"] else f"would move to {w['new']:g} (waits)")
        out.append(f"| {w['sport']} | {w['market'].replace('_', ' ')} | {w['n']} | {w['current']:g} | "
                   f"{'n/a' if w['fitted'] is None else w['fitted']} | {rng} | {'tracked' if w['tracked'] else 'sent'} | {week} |")
    if not weights:
        out.append("| none graded yet | | | | | | | |")
    if inputs is None:     # a run without the input checks keeps the last ones on the page
        inputs = _last_inputs(con)
    from engine.reports import input_checks
    out += [""] + input_checks.page_lines(inputs)
    out += ["", "## Review plan", "", "| Lane | First look | Must clear (after the price) |", "|---|---|---|"]
    for k, p in PLAN.items():
        out.append(f"| {k} | {p['date']} | {_pct(p['bar'])} beyond luck |")
    out.append(f"| {NEWS_DESK['label']} | {NEWS_DESK['date']} | first on QB news more often than behind, {NEWS_DESK['min_events']}+ events |")
    out.append(f"| {TEASERS['label']} | {TEASERS['date']} (each season end) | asked to stop only if below break-even beyond luck |")
    out += ["", "Rules at each look: beating the close beyond luck and above the bar = PASSED (Kylor is asked; money also needs the five "
            "gates of decision 0069); losing beyond luck = FAILED (stays tracked, looked at again on the next fixed review date); inside luck = "
            "extended once; inside luck twice = FAILED. Looks happen only on the fixed review dates: Jan 5, Feb 15, Apr 20, Sep 1 (decision 0074).", "",
            "## Every look so far", "", "| When (MT) | Lane | Graded | Closing-line value | Verdict | What happens |", "|---|---|---|---|---|---|"]
    rows = con.execute("SELECT looked_utc, lane, n, mean, luck, verdict, action FROM self_reviews ORDER BY looked_utc DESC").fetchall()
    for t, lane, n, mean, luck, verdict, action in rows:
        clv = "n/a" if mean is None or lane.startswith("NFL underdog") or lane.startswith("NFL news") else \
            f"{_pct(mean)} (±{100 * (luck or 0):.1f})"
        out.append(f"| {t.replace(tzinfo=timezone.utc).astimezone(tz):%b %-d} | {lane} | {n} | {clv} | {verdict} | {action} |")
    if not rows:
        out.append("| no lane has reached its date yet | | | | | |")
    ch = con.execute("SELECT changed_utc, sport, market, old_weight, new_weight, n, applied FROM weight_changes ORDER BY changed_utc DESC").fetchall()
    out += ["", "## Weight changes so far", "", "| When (MT) | Sport | Market | From | To | Graded | Applied |", "|---|---|---|---|---|---|---|"]
    for t, s, m, a, b, n, ap in ch:
        out.append(f"| {t.replace(tzinfo=timezone.utc).astimezone(tz):%b %-d} | {s} | {m.replace('_', ' ')} | {a:g} | {b:g} | {n} | {'yes' if ap else 'no, waits'} |")
    if not ch:
        out.append("| none yet | | | | | | |")
    OUT.write_text("\n".join(out) + "\n")
    return OUT


def _last_inputs(con) -> list[dict]:
    from engine.reports import input_checks
    con.execute(input_checks.SCHEMA)
    cols = ("sport", "input", "market", "n", "weight", "weight_se", "err_gain", "err_luck", "market_verdict", "number_verdict")
    rows = con.execute(f"""SELECT {', '.join(cols)} FROM input_checks WHERE looked_utc = (SELECT max(looked_utc) FROM input_checks)
                           ORDER BY sport DESC, input, market""").fetchall()
    return [dict(zip(cols, r)) for r in rows]


def due(now_local: datetime, last_sent: str | None) -> bool:
    """Mondays from 9am Mountain, once (right after the scorecard)."""
    return now_local.weekday() == 0 and now_local.hour >= 9 and last_sent != now_local.date().isoformat()
