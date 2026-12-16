"""Elite plan item 3: every teaser kill rule on one review path. Each fires on its case; none switches the lane."""
from __future__ import annotations

from datetime import datetime, timedelta, timezone
from types import SimpleNamespace as NS

import duckdb

from engine.picks import teasers

CFG = {"teasers": {"ticket_legs": "underdog", "underdog_since": "2026-12-01", "underdog_review_legs": 100}}
ST = teasers.settings(CFG)


def _ticket(risk, to_win, pts=6.0, legs=2, when=datetime(2026, 12, 20, 18, tzinfo=timezone.utc), key="w1"):
    return NS(key=key, type_code="T", legs=[NS(teaser_points=pts) for _ in range(legs)], risk=risk, to_win=to_win, accepted=when)


def test_ticket_price():
    assert round(teasers.ticket_price(25, 22.73)) == -110
    assert round(teasers.ticket_price(60, 50)) == -120
    assert round(teasers.ticket_price(20, 24)) == 120


def test_a_minus_120_ticket_is_a_stop_line():
    out = teasers.price_events(ST, [_ticket(60, 50)])
    assert len(out) == 1 and out[0][0] == "stop|NFL|teaser-price|w1"
    assert "STOP TEASER TICKETS (not a bet)" in out[0][1] and "-120" in out[0][1] and "73.9%" in out[0][1]   # break-even at -120


def test_price_rule_ignores_what_it_should():
    assert teasers.price_events(ST, [_ticket(25, 22.73), _ticket(20, 18.18), _ticket(50, 45.45)]) == []     # -110, cent rounding
    assert teasers.price_events(ST, [_ticket(50, 41.67, pts=6.5)]) == []                                     # a 6.5-point ticket
    assert teasers.price_events(ST, [_ticket(70, 50, pts=13.0, legs=4)]) == []                               # his 13-point 4-teamers
    assert teasers.price_events(ST, [_ticket(60, 50, when=datetime(2026, 11, 10, tzinfo=timezone.utc))]) == []   # before real money
    assert "-110 on all 1 graded" in teasers.price_status(ST, [_ticket(25, 22.73)])
    assert "STOP" in teasers.price_status(ST, [_ticket(25, 22.73), _ticket(60, 50)])


def test_pooled_history_fires_only_on_a_long_losing_run():
    hist = (324, 413)                                                 # underdog legs at closing lines, 2015-2025
    assert teasers.pooled_review(10, 2, hist, ST) == []               # today
    assert teasers.pooled_review(70, 30, hist, ST) == []              # 70% live does not drag 413 history legs under on its own
    out = teasers.pooled_review(40, 60, hist, ST)                     # a 40-60 live run does
    assert len(out) == 1 and "kill rule b" in out[0][1] and "REVIEW (not a bet)" in out[0][1]
    assert teasers.pooled_review(0, 0, None, ST) == []                # no history file: nothing claimed


def test_one_path_fires_price_and_the_100_leg_rule_together():
    """The plan's done-when: a -120 ticket and fewer than 72.4% of 100 legs; each rule fires, and the lane is left as it was."""
    con = duckdb.connect()
    con.execute(teasers.SCHEMA)
    t0 = datetime(2026, 12, 2)
    for i in range(100):                                              # 70-30 underdog legs since Dec 1: 70% < 72.4%
        con.execute("INSERT INTO teaser_legs (leg_key, first_seen_utc, line) VALUES (?, ?, 2.5)", [f"k{i}", t0 + timedelta(hours=i)])
        con.execute("INSERT INTO teaser_grades (leg_key, result) VALUES (?, ?)", [f"k{i}", "W" if i < 70 else "L"])
    out = dict(teasers.review_events(con, CFG, wagers=[_ticket(60, 50)]))
    assert "stop|NFL|teaser-price|w1" in out
    assert "review|NFL|teaser-underdog|2026-12-01" in out and "70-30" in out["review|NFL|teaser-underdog|2026-12-01"]
    assert teasers.settings(CFG)["real_money"] is True                # nothing switched


def test_a_broken_wager_read_never_stops_the_other_rules(monkeypatch):
    con = duckdb.connect()
    con.execute(teasers.SCHEMA)
    for i in range(100):
        con.execute("INSERT INTO teaser_legs (leg_key, first_seen_utc, line) VALUES (?, ?, 2.5)", [f"k{i}", datetime(2026, 12, 2)])
        con.execute("INSERT INTO teaser_grades (leg_key, result) VALUES (?, ?)", [f"k{i}", "W" if i < 60 else "L"])
    monkeypatch.setattr(teasers, "_kylor_wagers", lambda: (_ for _ in ()).throw(OSError("history file locked")))
    keys = [k for k, _ in teasers.review_events(con, CFG)]
    assert "review|NFL|teaser-underdog|2026-12-01" in keys
