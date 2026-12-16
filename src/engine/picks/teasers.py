"""NFL Wong teasers, paper first (review 14 section 2f and 3; Kylor approved 2026-11-23; decision 0014).

Why: Wagerhouse pays -110 on a 2-team, 6-point teaser (his own tickets: to-win / risk = 0.909), so each leg must win 72.4%. NFL favorites of
-7.5 to -8.5 and underdogs of +1.5 to +2.5, teased through both 3 and 7, won 75.8% on 264 legs in 2023-2026 with the total at 49 or lower, and
75 to 79% in every era since 2010 (nflverse closes; `scripts/research14/teaser.py`). The edge comes from how NFL games land on 3 and 7, not from a
price gap or a forecast. It is the opposite of the 13-point teasers the audit graded as a leak.

What this does:
  * On every read, each NFL game side at Wagerhouse whose spread is in a Wong range and whose total is at or under `teasers.max_total` is frozen
    the first time it is seen (`teaser_legs`): the Wagerhouse number, the teased number, the total, the kickoff, the rule version. Never updated.
  * Each leg is graded after the game at its teased number (W, L, P), with Pinnacle's last spread before kickoff stored for reference.
  * Legs are paired in the order they were first seen, within the same NFL week (Tuesday to Monday) and from different games, into 2-team tickets
    for the record. A ticket wins only if both legs win; a push leg makes the ticket a one-leg bet, graded as void here (house rules vary).
  * Real money since 2026-11-23 (Kylor: "yes", decision 0019): whenever two open legs from different games are not yet in a ticket, a 2-team
    ticket is formed and sent to Telegram as an A pick (`ticket_units` NFL units, decision 0062; the NFL stop counts teaser tickets, and the weekly cap applies; decision 0027).
    `teasers.real_money: false` turns it back to paper. The kill rule: fewer than 72.4% of legs win after 150 graded, or Wagerhouse's 2-team 6-point
    price is no longer -110 (recorded in config as `teasers.price`; since decision 0071 also checked on every graded ticket of Kylor's).
  * All kill rules run on one path, `review_events` (decision 0071): price, history plus live legs, the 100-leg rule, the bet-time check.
  * Decision 0048 (research 33, Kylor Dec 1): `teasers.ticket_legs: underdog` pairs only underdog legs (+1.5 to +2.5) into tickets. Favorite
    legs are still frozen and graded, tracked, not sent. Kill rule: at `underdog_review_legs` graded underdog legs first seen on or after
    `underdog_since`, below break-even, one Telegram review line (`review_events`, through `playbook.lane_events`).
"""
from __future__ import annotations

from datetime import datetime, timedelta, timezone

from engine.odds import snapshots as snap

SCHEMA = """
CREATE TABLE IF NOT EXISTS teaser_legs (
  leg_key VARCHAR PRIMARY KEY, first_seen_utc TIMESTAMP, event_id VARCHAR, game VARCHAR, side VARCHAR, team VARCHAR,
  line DOUBLE, teased_line DOUBLE, total DOUBLE, kickoff_utc TIMESTAMP, nfl_week VARCHAR, rule_version VARCHAR);
CREATE TABLE IF NOT EXISTS teaser_tickets (
  ticket_key VARCHAR PRIMARY KEY, sent_utc TIMESTAMP, leg_a VARCHAR, leg_b VARCHAR, units DOUBLE, dollars DOUBLE, price DOUBLE, text VARCHAR);
CREATE TABLE IF NOT EXISTS teaser_grades (
  leg_key VARCHAR PRIMARY KEY, team_margin INTEGER, result VARCHAR, pinnacle_close DOUBLE, graded_utc TIMESTAMP);
ALTER TABLE teaser_grades ADD COLUMN IF NOT EXISTS close_nv_home DOUBLE;
ALTER TABLE teaser_grades ADD COLUMN IF NOT EXISTS e_bet DOUBLE;
ALTER TABLE teaser_grades ADD COLUMN IF NOT EXISTS e_close DOUBLE;
"""
DEFAULTS = {"enabled": True, "real_money": True, "points": 6.0, "price": -110, "max_total": 49.0,
            "favorite": [-8.5, -7.5], "underdog": [1.5, 2.5], "kill_after_legs": 300,
            "ticket_legs": "both", "underdog_since": None, "underdog_review_legs": 100}

# The history each ticket's "Why" line quotes, by `ticket_legs` (closing lines, nflverse). Research, not config: it is what was measured.
WHY = {
    "both": ("these legs cross 3 and 7; they won 75.8% in 2023-2026", "decision 0014"),
    "underdog": ("underdog legs teased through 3 and 7 won 266-70 (79.2%) since 2018", "research 33, decision 0048"),
}


def underdog_only(st: dict) -> bool:
    mode = st.get("ticket_legs", "both")
    if mode not in WHY:
        raise ValueError(f"teasers.ticket_legs must be one of {sorted(WHY)}, not {mode!r}")
    return mode == "underdog"


def leg_rule_text(st: dict) -> str:
    """The 'Only if each leg is still...' range, from config (drift guard rule 4)."""
    fav, dog = st["favorite"], st["underdog"]
    if underdog_only(st):
        return f"an underdog of {dog[0]:+g} to {dog[1]:+g}"
    return f"an underdog of {dog[0]:+g} to {dog[1]:+g} or a favorite of {fav[0]:g} to {fav[1]:g}"


def ticket_text(st: dict, head: str, lines: list[str], stake: str) -> str:
    why, src = WHY["underdog" if underdog_only(st) else "both"]
    return (f"NFL · {head}\n2-team {st['points']:g}-point teaser at {st['price']:+d}:\n" + "\n".join(lines) +
            f"\nStake: {stake}\nOnly if each leg is still {leg_rule_text(st)} "
            f"at Wagerhouse before teasing, and the 2-team {st['points']:g}-point price is still {st['price']:+d}.\n"
            f"Why: {why} against {breakeven(st['price']):.1%} needed ({src}).")


def settings(cfg: dict) -> dict:
    return {**DEFAULTS, **(cfg.get("teasers") or {})}


def breakeven(price: float) -> float:
    """Per-leg win rate a 2-team teaser at this American price needs."""
    dec = 1 + (100 / abs(price) if price < 0 else price / 100)
    return (1 / dec) ** 0.5


def nfl_week(kick: datetime) -> str:
    """NFL weeks run Tuesday to Monday; label a week by its Tuesday (UTC date, shifted 10 hours so Monday night stays in its week)."""
    d = (kick - timedelta(hours=10)).date()
    return (d - timedelta(days=(d.weekday() - 1) % 7)).isoformat()


def eligible(spread: float | None, total: float | None, st: dict) -> bool:
    """`spread` is this side's own spread (negative = favorite)."""
    if spread is None or total is None or total > st["max_total"]:
        return False
    lo, hi = st["favorite"]
    ulo, uhi = st["underdog"]
    return lo <= spread <= hi or ulo <= spread <= uhi


def legs_from(snaps: list, now: datetime, st: dict) -> list[dict]:
    """Eligible legs in one read's Wagerhouse NFL snapshots. Pure."""
    out = []
    for s in snaps:
        if s.source != snap.WH or s.sport != "NFL" or s.start is None or s.start <= now or s.home_spread is None:
            continue
        for side, team, spread in (("home", s.home, s.home_spread), ("away", s.away, -s.home_spread)):
            if eligible(spread, s.total, st):
                out.append({"key": f"{s.event_id}|{side}", "event_id": s.event_id, "game": f"{s.away} at {s.home}", "side": side, "team": team,
                            "line": spread, "teased": spread + st["points"], "total": s.total, "kick": s.start})
    return out


def scan(cfg: dict, con, snaps: list, now: datetime, send: bool = True, tickets: bool = True) -> list[str]:
    """Freeze new eligible legs from this read. Never raises into the read. send=False (poll --no-send) never reaches Telegram.
    tickets=False (the fast reads) freezes legs only; tickets form and are sent on the next full read (tuning check, research 25)."""
    st = settings(cfg)
    if not st["enabled"]:
        return []
    out = []
    try:
        con.execute(SCHEMA)
        from engine import version
        rv = version.stamp(cfg, con)
        for leg in legs_from(snaps, now, st):
            if con.execute("SELECT 1 FROM teaser_legs WHERE leg_key=?", [leg["key"]]).fetchone():
                continue
            con.execute("INSERT INTO teaser_legs VALUES (?,?,?,?,?,?,?,?,?,?,?,?)",
                        [leg["key"], now.replace(tzinfo=None), leg["event_id"], leg["game"], leg["side"], leg["team"], leg["line"], leg["teased"],
                         leg["total"], leg["kick"].astimezone(timezone.utc).replace(tzinfo=None), nfl_week(leg["kick"]), rv])
            out.append(f"teaser leg (paper): {leg['team']} {leg['line']:+g} -> {leg['teased']:+g}, total {leg['total']:g}, {leg['game']}")
        if tickets:
            out += tickets_to_send(cfg, con, now, send=send)
    except Exception as e:
        out.append(f"teaser scan failed: {type(e).__name__}: {e}")
    return out


def tickets_to_send(cfg: dict, con, now: datetime, send: bool = True, sender=None) -> list[str]:
    """Pair open legs (not yet in a ticket, different games, first seen first) into 2-team tickets and alert. Real money only if enabled."""
    st = settings(cfg)
    if not st.get("real_money"):
        return []
    from engine import config
    from engine.picks import playbook
    used = {r[0] for r in con.execute("SELECT leg_a FROM teaser_tickets UNION SELECT leg_b FROM teaser_tickets").fetchall()}
    dogs_only = underdog_only(st)     # decision 0048: favorite legs stay frozen and graded, tracked, not sent
    legs = [r for r in con.execute("SELECT leg_key, event_id, game, team, line, teased_line, total, kickoff_utc FROM teaser_legs "
                                   "WHERE kickoff_utc > ? ORDER BY first_seen_utc", [now.replace(tzinfo=None)]).fetchall()
            if r[0] not in used and (not dogs_only or (r[4] is not None and r[4] > 0))]
    out, tz = [], config.display_tz(cfg)
    down = playbook.down_units(con, "NFL", cfg)      # NFL picks plus teaser tickets, in NFL units (decision 0027)
    while len(legs) >= 2:
        a = legs.pop(0)
        j = next((i for i, b in enumerate(legs) if b[1] != a[1]), None)
        if j is None:
            break
        b = legs.pop(j)
        unit = config.unit_for(cfg, "NFL")
        units, dollars, note = playbook.stake(playbook.settings(cfg), "A", now, down, unit)
        if dollars > 0:     # decision 0062 (research 40): a ticket is `ticket_units` NFL units, sized by quarter Kelly at the low end of the leg rate
            size = float(st.get("ticket_units", 1.0))
            units, dollars = round(units * size, 2), round(dollars * size, 2)
        cap = playbook.settings(cfg)["game_cap_units"] * unit
        # 0 = no per-game cap (decision 0041), as in playbook.py; reading 0 as a $0 cap made every ticket paper from Nov 25 (research 28)
        if dollars > 0 and cap > 0 and any(playbook.game_exposure(con, ev) + dollars > cap + 1e-9 for ev in (a[1], b[1])):
            units, dollars, note = 0.0, 0.0, f"paper: a game in this ticket already carries money; the cap is one unit (${cap:g}) a game (decision 0025)"
        elif dollars > 0:
            weekly = playbook.over_weekly_cap(con, cfg, dollars, now)
            if weekly:
                units, dollars, note = 0.0, 0.0, weekly
        lines = []
        for leg in (a, b):
            k = leg[7].replace(tzinfo=timezone.utc).astimezone(tz)
            lines.append(f"{leg[3]} {leg[5]:+g} (from {leg[4]:+g}), {leg[2]}, {k:%a %-I:%M %p} MT")
        head = "TEASER BET (A)" if dollars > 0 else "PAPER TEASER (A), DO NOT BET"
        text = ticket_text(st, head, lines, f"{config.units_text(units, dollars)} ({note})")
        con.execute("INSERT INTO teaser_tickets VALUES (?,?,?,?,?,?,?,?)", [f"{a[0]}+{b[0]}", now.replace(tzinfo=None), a[0], b[0], units, dollars, st["price"], text])
        out.append(text)
        delivered = False
        if send and units > 0:
            from engine.alerts import telegram
            try:        # a failed send is saved as not delivered and sent again on the next read (research 22, finding 1)
                delivered = (sender or telegram.send)(config.load_env(), text, "nfl_teasers", kind="bet")
            except Exception as e:
                out.append(f"NOT SENT ({type(e).__name__}: {e}); the next read sends it again: teaser {a[0]}+{b[0]}")
        try:        # keep every ticket's text (research 18: sent picks were not saved anywhere)
            con.execute("CREATE TABLE IF NOT EXISTS alerts_sent (key VARCHAR PRIMARY KEY, ts_utc TIMESTAMP, kind VARCHAR, text VARCHAR, delivered BOOLEAN)")
            con.execute("INSERT INTO alerts_sent VALUES (?,?,?,?,?) ON CONFLICT DO NOTHING",
                        [f"teaser|{a[0]}+{b[0]}", now.replace(tzinfo=None), "bet" if units > 0 else "paper", text, bool(delivered)])
        except Exception:
            pass
    return out


def grade(con, scorer=None) -> list[str]:
    from engine.picks import grade as g
    scorer = scorer or g.final_score
    con.execute(SCHEMA)
    now = datetime.now(timezone.utc).replace(tzinfo=None)
    todo = con.execute("SELECT leg_key, event_id, side, teased_line, kickoff_utc FROM teaser_legs WHERE kickoff_utc <= ? "
                       "AND leg_key NOT IN (SELECT leg_key FROM teaser_grades)", [now]).fetchall()
    out = []
    for key, eid, side, teased, kick in todo:
        score = scorer("NFL", eid)
        if score is None:
            continue
        home, away = score
        margin = (home - away) if side == "home" else (away - home)
        v = margin + teased
        res = "W" if v > 0 else "L" if v < 0 else "P"
        close, nv = _close(con, eid, kick)
        con.execute("INSERT INTO teaser_grades (leg_key, team_margin, result, pinnacle_close, graded_utc, close_nv_home) VALUES (?,?,?,?,?,?)",
                    [key, margin, res, close, now, nv])
        out.append(f"TEASER LEG GRADED {key}: {res}")
    try:
        k = expect_legs(con)
        if k:
            out.append(f"TEASER LEGS: {k} given their close-expected rate (decision 0069)")
    except Exception as e:
        out.append(f"TEASER LEG EXPECTATION FAILED ({type(e).__name__}: {e}); legs are graded, the bet-time check waits")
    return out


def _close(con, eid: str, kick) -> tuple[float | None, float | None]:
    """(Pinnacle's last home spread before the start, its no-vig chance of the home side) or Nones."""
    from engine.picks import closing
    try:
        row = con.execute("SELECT home_spread, home_spread_price, away_spread_price FROM line_snapshots WHERE event_id=? AND source=? "
                          "AND ts_utc<=? AND home_spread IS NOT NULL ORDER BY ts_utc DESC LIMIT 1", [eid, snap.SHARP, kick]).fetchone()
    except Exception:       # a table with no price columns (older test databases): the line alone
        row = con.execute("SELECT home_spread, NULL, NULL FROM line_snapshots WHERE event_id=? AND source=? AND ts_utc<=? "
                          "AND home_spread IS NOT NULL ORDER BY ts_utc DESC LIMIT 1", [eid, snap.SHARP, kick]).fetchone()
    if row is None:
        return None, None
    return row[0], closing.no_vig_first(row[1], row[2])


def expect_legs(con, cfg: dict | None = None) -> int:
    """Kylor's note 4 (decision 0069): each graded leg's E_bet (Pinnacle's priced closing chance that the teased line he held covers) and
    E_close (the same for the closing line teased, which is what the 2015-2026 history's legs held). Fills only empty values; a close
    with no stored price is read as a coin flip at its line. Returns how many legs changed."""
    from engine import stale
    from engine.picks import closing
    con.execute(SCHEMA)
    st = settings(cfg or {})
    rows = con.execute("""SELECT g.leg_key, l.event_id, l.side, l.line, l.kickoff_utc, g.pinnacle_close, g.close_nv_home
                          FROM teaser_grades g JOIN teaser_legs l USING (leg_key)
                          WHERE g.e_bet IS NULL AND g.result IN ('W', 'L', 'P') AND l.line IS NOT NULL""").fetchall()
    if not rows:
        return 0
    ls, _ = stale.landings("NFL", cfg or {})
    n = 0
    for key, eid, side, line, kick, close, nv in rows:
        if close is None:
            continue
        if nv is None:
            _, nv = _close(con, eid, kick)
        e_bet, e_close = closing.teaser_leg_expectations(ls, close, nv if nv is not None else 0.5, side, line, float(st["points"]))
        con.execute("UPDATE teaser_grades SET e_bet=?, e_close=?, close_nv_home=coalesce(close_nv_home, ?) WHERE leg_key=?",
                    [round(e_bet, 4), round(e_close, 4), nv, key])
        n += 1
    return n


def leg_check(con, cfg: dict, since: datetime | None = None) -> dict:
    """The bet-time check on graded underdog legs (decision 0069, Kylor's note 4): live legs won, the average E_bet (what the close
    expected of the line he held), the average E_close (what it expected of the closing line, the history's kind of leg), the leg CLV
    (E_bet - E_close) with its luck range, and how many legs' closing spread had left the underdog range (in the live set, never in the
    history). Each rate with two standard errors."""
    st = settings(cfg)
    q = ("SELECT g.result, g.e_bet, g.e_close, g.pinnacle_close, l.side, l.line FROM teaser_legs l JOIN teaser_grades g USING (leg_key) "
         "WHERE l.line > 0 AND g.result IN ('W', 'L')")
    args = []
    if since is not None:
        q += " AND l.first_seen_utc >= ?"
        args.append(since.replace(tzinfo=None))
    try:
        rows = con.execute(q, args).fetchall()
    except Exception:
        rows = []
    w = sum(r[0] == "W" for r in rows)
    ex = [r for r in rows if r[1] is not None and r[2] is not None]

    def mean_se(xs):
        if not xs:
            return None, None
        m = sum(xs) / len(xs)
        sd = (sum((x - m) ** 2 for x in xs) / (len(xs) - 1)) ** 0.5 if len(xs) > 1 else None
        return m, None if sd is None else 2 * sd / len(xs) ** 0.5

    lo, hi = st["underdog"]
    left = sum(1 for r in ex if r[3] is not None and not (lo <= (r[3] if r[4] == "home" else -r[3]) <= hi))
    eb, eb_l = mean_se([r[1] for r in ex])
    ec, ec_l = mean_se([r[2] for r in ex])
    clv, clv_l = mean_se([r[1] - r[2] for r in ex])
    return {"n": len(rows), "w": w, "n_exp": len(ex), "e_bet": eb, "e_bet_luck": eb_l, "e_close": ec, "e_close_luck": ec_l,
            "leg_clv": clv, "leg_clv_luck": clv_l, "left_range": left}


HISTORY_FROM = 2015
_HISTORY: dict = {}


def history_rate(cfg: dict) -> tuple[int, int] | None:
    """(won, legs) for underdog legs at nflverse CLOSING spreads, seasons 2015 to the last finished one, total at or under
    `max_total`, teased by `points` (research 40: 352-95 since 2015 with this season in). Read from the stored file only, never fetched."""
    from engine import config
    st = settings(cfg)
    key = (tuple(st["underdog"]), st["max_total"], st["points"])
    if key in _HISTORY:
        return _HISTORY[key]
    import csv
    p = config.DATA / "raw" / "nflverse_games.csv"
    if not p.exists():
        return None
    rows = [r for r in csv.DictReader(p.open()) if r.get("result") not in ("", None) and r.get("spread_line") not in ("", None)
            and r.get("total_line") not in ("", None)]
    if not rows:
        return None
    last = max(int(r["season"]) for r in rows)
    lo, hi = st["underdog"]
    w = n = 0
    for r in rows:
        s, sl, res, tot = int(r["season"]), float(r["spread_line"]), float(r["result"]), float(r["total_line"])
        if not (HISTORY_FROM <= s < last) or tot > st["max_total"]:
            continue
        for margin_plus in ((-res + sl) if lo <= sl <= hi else None, (res - sl) if lo <= -sl <= hi else None):
            if margin_plus is None:
                continue
            n += 1
            w += margin_plus + st["points"] > 0
    _HISTORY[key] = (w, n) if n else None
    return _HISTORY[key]


def tickets(rows: list[tuple]) -> list[tuple[str, str]]:
    """rows: (leg_key, event_id, nfl_week, result or None), in first-seen order. Pairs legs within a week from different games.
    Returns [(week, 'W'|'L'|'void'|'open')]. Pure."""
    out, waiting = [], {}
    for key, eid, week, res in rows:
        w = waiting.get(week)
        if w is None or w[1] == eid:
            if w is None:
                waiting[week] = (key, eid, res)
            continue
        a, b = w[2], res
        del waiting[week]
        if a is None or b is None:
            out.append((week, "open"))
        elif "L" in (a, b):
            out.append((week, "L"))
        elif "P" in (a, b):
            out.append((week, "void"))
        else:
            out.append((week, "W"))
    return out


def luck(w: int, n: int) -> str:
    """Two-standard-error range of a win rate, as text."""
    if n < 10:
        return "too few to tell"
    r = w / n
    se = (r * (1 - r) / n) ** 0.5
    return f"{max(0.0, r - 2 * se):.0%}-{min(1.0, r + 2 * se):.0%}"


def by_kind(con, st: dict) -> dict:
    """Decision 0047 (research 32 §2): the same frozen legs split into underdogs (+1.5 to +2.5) and favorites (-7.5 to -8.5), and the
    tickets an underdog-only rule would have made (the same pairing, underdog legs only). A $0 comparison beside the live tickets: it
    changes nothing that is sent. Since 2018, underdog legs won 78.6% and favorite legs 68.9% (break-even 72.4%)."""
    rows = con.execute("SELECT l.leg_key, l.event_id, l.nfl_week, g.result, l.line FROM teaser_legs l LEFT JOIN teaser_grades g USING (leg_key) "
                       "ORDER BY l.first_seen_utc").fetchall()
    out = {}
    for kind, keep in (("underdog", lambda x: x > 0), ("favorite", lambda x: x < 0)):
        sub = [r for r in rows if r[4] is not None and keep(r[4])]
        w, l = sum(r[3] == "W" for r in sub), sum(r[3] == "L" for r in sub)
        out[kind] = {"legs": len(sub), "w": w, "l": l, "rate": w / (w + l) if w + l else None, "luck": luck(w, w + l)}
    dec = 1 + 100 / abs(st["price"]) if st["price"] < 0 else 1 + st["price"] / 100
    t = tickets([r[:4] for r in rows if r[4] is not None and r[4] > 0])
    tw, tl = sum(x[1] == "W" for x in t), sum(x[1] == "L" for x in t)
    out["underdog_tickets"] = {"w": tw, "l": tl, "units": round(tw * (dec - 1) - tl, 2)}
    return out


def by_kind_text(k: dict, be: float, dogs_only: bool = False) -> str:
    def leg(x):
        return f"{x['w']}-{x['l']}" + ("" if x["rate"] is None else f" ({x['rate']:.1%}, luck range {x['luck']})")
    t = k["underdog_tickets"]
    if dogs_only:      # decision 0048: underdog-only tickets are the live ones; the favorite legs are the $0 comparison
        return (f"Underdog legs {leg(k['underdog'])}, the only legs sent in tickets (decision 0048); "
                f"favorite legs {leg(k['favorite'])}, tracked, not sent ($0 comparison); needs {be:.1%}. "
                f"Underdog-only pairing of every leg seen: {t['w']}-{t['l']}, {t['units']:+.2f} units.")
    return (f"Underdog legs {leg(k['underdog'])}; favorite legs {leg(k['favorite'])}; needs {be:.1%}. "
            f"Underdog-only tickets ($0 comparison, decision 0047): {t['w']}-{t['l']}, {t['units']:+.2f} units.")


def review_events(con, cfg: dict, wagers: list | None = None) -> list[tuple[str, str]]:
    """Every teaser kill rule on one path (elite plan §2 and item 3), each a Telegram line with a stable key, sent once. None switches
    the lane: it stays staked until Kylor decides (money is never switched by code, decision 0057).

    (a) price: a graded 2-team 6-point ticket of Kylor's that paid other than `price` (`price_events`), STOP wording;
    (b) history plus live underdog legs, pooled, with the low end of the luck range below break-even (`pooled_review`);
    (c) decision 0048: at `underdog_review_legs` graded underdog legs since `underdog_since`, below break-even;
    (d) decision 0069: the lines held at bet time worse than the closing lines beyond luck, on 30+ legs (`bet_time_review`).
    Not here: (e) Wagerhouse limiting the account (nothing read-only shows it; Kylor sees it first) and (f) the 10-unit hard stop
    (the NFL stop already counts tickets, `playbook.lane_events`; the cross-lane stop is elite plan item 6)."""
    st = settings(cfg)
    out = []
    if st["enabled"] and st.get("real_money"):
        try:
            out += price_events(st, _kylor_wagers() if wagers is None else wagers)
        except Exception:
            pass
    if not st["enabled"] or not underdog_only(st) or not st.get("underdog_since"):
        return out
    con.execute(SCHEMA)
    since = datetime.fromisoformat(str(st["underdog_since"]))
    w, l = con.execute("SELECT count(*) FILTER (WHERE g.result='W'), count(*) FILTER (WHERE g.result='L') FROM teaser_legs t "
                       "JOIN teaser_grades g USING (leg_key) WHERE t.line > 0 AND t.first_seen_utc >= ?", [since]).fetchone()
    n, be = w + l, breakeven(st["price"])
    try:
        out += pooled_review(w, l, history_rate(cfg), st)
    except Exception:
        pass
    if n >= int(st["underdog_review_legs"]) and w / n < be:
        out.append((f"review|NFL|teaser-underdog|{st['underdog_since']}",
                    f"REVIEW (not a bet): NFL underdog teaser legs are {w}-{l} ({w / n:.1%}) on {n} graded since {st['underdog_since']}, below the "
                    f"{be:.1%} break-even (decision 0048's kill rule). Still staked; a session should look at this lane."))
    out += bet_time_review(leg_check(con, cfg, since), st)
    return out


PRICE_TOLERANCE = 1.5      # American-price points either side of `price`: to-win amounts are rounded to the cent


def ticket_price(risk: float, to_win: float) -> float:
    """The American price a ticket paid: 25 to win 22.73 is -110."""
    return -100 * risk / to_win if to_win < risk else 100 * to_win / risk


def price_events(st: dict, wagers: list) -> list[tuple[str, str]]:
    """Kill rule (a): Kylor's own graded 2-team teasers at `points` (Wagerhouse's "6/4 MIX"), placed since teasers went real money, that
    paid a price other than `price`. One STOP line per ticket. Graded tickets only: the history report does not return open ones, so this
    catches a price change the day after the first ticket at the new price is graded."""
    out = []
    exp = float(st["price"])
    for w in wagers:
        legs = getattr(w, "legs", None) or []
        if getattr(w, "type_code", "") != "T" or len(legs) != 2 or not all(abs((l.teaser_points or 0) - st["points"]) < 1e-9 for l in legs):
            continue
        if not w.risk or not w.to_win or not w.accepted or w.accepted < REAL_MONEY_SINCE:
            continue
        paid = ticket_price(w.risk, w.to_win)
        if abs(paid - exp) <= PRICE_TOLERANCE:
            continue
        out.append((f"stop|NFL|teaser-price|{w.key}",
                    f"STOP TEASER TICKETS (not a bet): your 2-team {st['points']:g}-point teaser placed {w.accepted:%b %-d} paid "
                    f"${w.to_win:,.2f} to win on ${w.risk:,.2f}, a price of {paid:+.0f}, not {exp:+.0f}. At {paid:+.0f} each leg must win "
                    f"{breakeven(paid):.1%} instead of {breakeven(exp):.1%}, which the edge may not cover. Don't place another teaser ticket "
                    f"until a session looks at it; tickets keep arriving until teasers.price or teasers.real_money is changed (elite plan, kill rule a)."))
    return out


def _kylor_wagers() -> list:
    from engine.bets import tracker
    return tracker.wagers(REAL_MONEY_SINCE)


REAL_MONEY_SINCE = datetime(2026, 11, 23, 7, 0, tzinfo=timezone.utc)      # Mountain midnight, Nov 23 (decision 0019, tracker.START)


def pooled_review(w: int, l: int, hist: tuple[int, int] | None, st: dict) -> list[tuple[str, str]]:
    """Kill rule (b): the 2015-2025 history at closing lines plus the live underdog legs, pooled; review once when the low end of the luck
    range (two standard errors) falls below break-even. The history is about 413 legs, so it takes a long losing run to move it."""
    import math
    if hist is None:
        return []
    hw, hn = hist
    W, N = hw + w, hn + w + l
    if not N:
        return []
    p, be = W / N, breakeven(st["price"])
    lo = p - 2 * math.sqrt(p * (1 - p) / N)
    if lo >= be:
        return []
    return [(f"review|NFL|teaser-pooled|{st.get('underdog_since')}",
             f"REVIEW (not a bet): NFL underdog teaser legs, history at closing lines plus live legs, are {W}-{N - W} ({p:.1%}); the low end "
             f"of the luck range is {lo:.1%}, below the {be:.1%} break-even (elite plan, kill rule b). Still staked; a session should look at this lane.")]


def price_status(st: dict, wagers: list) -> str:
    """For the scorecard: 'Price on your 2-team 6-point tickets: -110 on all 9 graded since Nov 23.'"""
    tix = [w for w in wagers if getattr(w, "type_code", "") == "T" and len(w.legs) == 2 and w.risk and w.to_win and w.accepted
           and w.accepted >= REAL_MONEY_SINCE and all(abs((l.teaser_points or 0) - st["points"]) < 1e-9 for l in w.legs)]
    if not tix:
        return f"Price on your 2-team {st['points']:g}-point tickets: none graded yet."
    off = [w for w in tix if abs(ticket_price(w.risk, w.to_win) - float(st["price"])) > PRICE_TOLERANCE]
    if not off:
        return f"Price on your 2-team {st['points']:g}-point tickets: {float(st['price']):+.0f} on all {len(tix)} graded since Nov 23."
    return (f"Price on your 2-team {st['points']:g}-point tickets: {len(off)} of {len(tix)} paid other than {float(st['price']):+.0f} "
            f"(latest {ticket_price(off[-1].risk, off[-1].to_win):+.0f}); STOP until a session looks.")


BET_TIME_MIN_LEGS = 30
BET_TIME_MIN_GAP = 0.01     # a leg CLV below zero beyond luck must also be worse than 1 point of cover chance to count as "meaningfully"


def bet_time_review(chk: dict, st: dict) -> list[tuple[str, str]]:
    """Kylor's note 4 (decision 0069): review when the legs he holds at bet time are meaningfully worse than the closing-line legs the
    history was measured on. On 30+ graded underdog legs with a close: the average leg CLV (E_bet - E_close) is below 0 beyond luck AND
    worse than -1 point of cover chance. One Telegram line (stable key per 10 legs); the lane stays staked until a session looks.

    Only the difference is tested, never E_bet alone: the landing table under both runs low for these legs (fitted on 2015-2022 it
    expects 75.5% of 2023+ closing-line underdog legs to cover; 79.8% did), so an absolute E_bet bar would fire on the table's bias.
    The same bias sits on both sides of the difference."""
    if chk["n_exp"] < BET_TIME_MIN_LEGS or chk["leg_clv"] is None or chk["leg_clv_luck"] is None:
        return []
    if not (chk["leg_clv"] + chk["leg_clv_luck"] < 0 and chk["leg_clv"] < -BET_TIME_MIN_GAP):
        return []
    return [(f"review|NFL|teaser-bet-time|{chk['n_exp'] // 10 * 10}",
             f"REVIEW (not a bet): on {chk['n_exp']} graded underdog teaser legs, the lines held were worth {100 * chk['leg_clv']:+.1f} points "
             f"of cover chance against the closing lines (luck ±{100 * chk['leg_clv_luck']:.1f}): worse beyond luck, so the history's rate "
             "at closing lines overstates what is being bet (decision 0069, bet-time check). Still staked; a session should look at this lane.")]


def record(con, cfg: dict) -> dict:
    st = settings(cfg)
    con.execute(SCHEMA)
    rows = con.execute("SELECT l.leg_key, l.event_id, l.nfl_week, g.result FROM teaser_legs l LEFT JOIN teaser_grades g USING (leg_key) "
                       "ORDER BY l.first_seen_utc").fetchall()
    w = sum(r[3] == "W" for r in rows)
    l = sum(r[3] == "L" for r in rows)
    p = sum(r[3] == "P" for r in rows)
    t = tickets(rows)
    tw, tl = sum(x[1] == "W" for x in t), sum(x[1] == "L" for x in t)
    be = breakeven(st["price"])
    dec = 1 + 100 / abs(st["price"]) if st["price"] < 0 else 1 + st["price"] / 100
    units = tw * (dec - 1) - tl
    rate = w / (w + l) if w + l else None
    real = con.execute("""SELECT t.ticket_key, t.units, t.price, ga.result, gb.result FROM teaser_tickets t
                          LEFT JOIN teaser_grades ga ON ga.leg_key=t.leg_a LEFT JOIN teaser_grades gb ON gb.leg_key=t.leg_b""").fetchall()
    rw = rl = 0
    real_units = 0.0
    for _, u, pr, a, b in real:
        if a is None or b is None:
            continue
        if "L" in (a, b):
            rl += 1
            real_units -= u
        elif "P" not in (a, b):
            rw += 1
            real_units += u * (100 / abs(pr) if pr < 0 else pr / 100)
    status = "testing"
    if w + l >= st["kill_after_legs"]:
        status = "passed" if rate >= be else "failed"
    return {"legs": len(rows), "graded": w + l + p, "w": w, "l": l, "p": p, "rate": rate, "breakeven": be, "tickets_w": tw, "tickets_l": tl,
            "units": round(units, 2), "status": status, "tickets_sent": len(real), "real_w": rw, "real_l": rl, "real_units": round(real_units, 2),
            "by_kind": by_kind(con, st)}


def record_text(rec: dict, cfg: dict) -> str:
    st = settings(cfg)
    head = "Real money" if st.get("real_money") else "Paper only"
    if not rec["legs"]:
        return f"{head}. No eligible legs seen yet. Needs {rec['breakeven']:.1%} of legs to win at {st['price']:+d}."
    rate = "n/a" if rec["rate"] is None else f"{rec['rate']:.1%}"
    sent = f" Tickets sent: {rec['tickets_sent']} ({rec['real_w']}-{rec['real_l']}, {rec['real_units']:+.2f} units)." if rec.get("tickets_sent") else ""
    paired = "Both-kind pairing ($0 comparison)" if underdog_only(st) else "Paired tickets"
    return (f"{head}.{sent} {rec['legs']} legs seen, {rec['graded']} graded: {rec['w']}-{rec['l']}-{rec['p']} ({rate}; needs {rec['breakeven']:.1%} at "
            f"{st['price']:+d}). {paired} {rec['tickets_w']}-{rec['tickets_l']}, {rec['units']:+.2f} units. Judged at {st['kill_after_legs']} graded legs."
            + (" " + by_kind_text(rec["by_kind"], rec["breakeven"], underdog_only(st)) if rec.get("by_kind") else ""))


def card(con, cfg: dict, now: datetime) -> str:
    """docs/cards/<date>-nfl-teasers.md: this week's open legs and the record."""
    from engine import config
    st = settings(cfg)
    con.execute(SCHEMA)
    tz = config.display_tz(cfg)
    rec = record(con, cfg)
    open_legs = con.execute("SELECT game, team, line, teased_line, total, kickoff_utc, first_seen_utc FROM teaser_legs WHERE kickoff_utc > ? "
                            "ORDER BY kickoff_utc", [now.replace(tzinfo=None)]).fetchall()
    out = ["# NFL Wong teasers", "",
           f"Rule: a 2-team, {st['points']:g}-point NFL teaser at Wagerhouse's {st['price']:+d}. Each leg is a favorite of {st['favorite'][0]:g} to "
           f"{st['favorite'][1]:g} or an underdog of {st['underdog'][0]:+g} to {st['underdog'][1]:+g}, teased through 3 and 7, total at or under {st['max_total']:g}. "
           "Legs are frozen at the first Wagerhouse number seen. Why: docs/research/14-deep-review.md (2f) and decision 0014."
           + (" Tickets pair underdog legs only; favorite legs are tracked, not sent (decision 0048, research 33)." if underdog_only(st) else ""), "",
           f"**Record:** {record_text(rec, cfg)}", "", "## Open legs", ""]
    if not open_legs:
        out.append("None right now.")
    else:
        out += ["| Game | Leg | Teased to | Total | Kickoff (MT) | First seen (MT) |", "|---|---|---|---|---|---|"]
        for game, team, line, teased, total, kick, seen in open_legs:
            k = kick.replace(tzinfo=timezone.utc).astimezone(tz)
            f = seen.replace(tzinfo=timezone.utc).astimezone(tz)
            out.append(f"| {game} | {team} {line:+g} | {team} {teased:+g} | {total:g} | {k:%a %-I:%M %p} | {f:%a %-I:%M %p} |")
        out += ["", "Tickets are formed from these legs in the order they were first seen and sent to Telegram (real money, decision 0019)."]
    return "\n".join(out) + "\n"
