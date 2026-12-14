"""Decision 0048 (research 33, Kylor Dec 1: "that is fine as long as these updates are made for the macbook to run automated as it has been
doing"): teaser tickets pair underdog legs only; favorite legs are frozen and graded, tracked, not sent; the ticket text is generated from
config; the kill rule is one review line at 100 graded underdog legs below break-even."""
from __future__ import annotations

from datetime import datetime, timedelta, timezone
from pathlib import Path

import duckdb
import pytest
import yaml

from engine.picks import teasers
from test_review14 import S

UTC = timezone.utc
ROOT = Path(__file__).resolve().parents[1]
NOW = datetime(2029, 12, 31, tzinfo=UTC)


def _legs(monkeypatch, mode, snaps):
    con = duckdb.connect()
    con.execute(teasers.SCHEMA)
    import engine.version as v
    monkeypatch.setattr(v, "stamp", lambda cfg, con: "test")
    cfg = {"teasers": {"ticket_legs": mode}, "timezone_display": "America/Denver", "unit": 25, "playbook": {"live_since": "2029-12-30"}}
    teasers.scan({**cfg, "teasers": {"real_money": False}}, con, snaps, NOW)
    return con, cfg


def _games():
    """Two favorites (-7.5, the other side +7.5 is not a leg) and three underdogs (+2.5, +1.5, +2.0) in five games."""
    return [S(event_id="f1", home="KC", away="LV", home_spread=-7.5, total=44.0),
            S(event_id="d1", home="PIT", away="DEN", home_spread=2.5, total=38.0),
            S(event_id="f2", home="BUF", away="NYJ", home_spread=-8.0, total=41.0),
            S(event_id="d2", home="CHI", away="GB", home_spread=1.5, total=40.0),
            S(event_id="d3", home="TEN", away="JAX", home_spread=2.0, total=42.0)]


def _send(con, cfg):
    sent = []
    out = teasers.tickets_to_send(cfg, con, NOW, sender=lambda env, text, lane, kind: sent.append((lane, kind)))
    legs = con.execute("SELECT t.leg_a, t.leg_b, a.line, b.line FROM teaser_tickets t JOIN teaser_legs a ON a.leg_key=t.leg_a "
                       "JOIN teaser_legs b ON b.leg_key=t.leg_b").fetchall()
    return out, sent, legs


def test_underdog_only_pairs_underdog_legs(monkeypatch):
    con, cfg = _legs(monkeypatch, "underdog", _games())
    out, sent, legs = _send(con, cfg)
    assert len(out) == 1 and sent == [("nfl_teasers", "bet")] and "TEASER BET (A)" in out[0]
    assert {legs[0][0], legs[0][1]} == {"d1|home", "d2|home"}        # first seen first, different games; d3 waits for a partner
    assert all(x > 0 for x in legs[0][2:])


def test_favorite_legs_never_in_a_ticket_under_underdog(monkeypatch):
    con, cfg = _legs(monkeypatch, "underdog", _games())
    _send(con, cfg)
    # favorite legs are still frozen (tracked, graded) but never paired, even with an underdog waiting alone
    assert con.execute("SELECT count(*) FROM teaser_legs WHERE line < 0").fetchone()[0] == 2
    _, _, legs = _send(con, cfg)
    assert all(a > 0 and b > 0 for _, _, a, b in legs)
    con2, cfg2 = _legs(monkeypatch, "underdog", [S(event_id="f1", home="KC", away="LV", home_spread=-7.5, total=44.0),
                                                 S(event_id="f2", home="BUF", away="NYJ", home_spread=-8.0, total=41.0)])
    out, sent, _ = _send(con2, cfg2)
    assert out == [] and sent == []


def test_both_still_pairs_every_leg_in_first_seen_order(monkeypatch):
    con, cfg = _legs(monkeypatch, "both", _games())
    out, sent, legs = _send(con, cfg)
    assert len(out) == 2 and len(sent) == 2
    assert [(a, b) for a, b, _, _ in legs] == [("f1|home", "d1|home"), ("f2|home", "d2|home")]
    assert "or a favorite of -8.5 to -7.5" in out[0] and "75.8%" in out[0] and "decision 0014" in out[0]


def test_ticket_text_is_generated_from_config(monkeypatch):
    con, cfg = _legs(monkeypatch, "underdog", _games())
    out, _, _ = _send(con, cfg)
    t = out[0]
    assert "Only if each leg is still an underdog of +1.5 to +2.5 at Wagerhouse before teasing" in t
    assert "favorite" not in t and "75.8%" not in t
    assert "266-70 (79.2%) since 2018 against 72.4% needed (research 33, decision 0048)" in t
    st = teasers.settings({"teasers": {"ticket_legs": "underdog", "underdog": [1.0, 3.0]}})
    assert "an underdog of +1 to +3" == teasers.leg_rule_text(st)
    with pytest.raises(ValueError):
        teasers.underdog_only(teasers.settings({"teasers": {"ticket_legs": "favorite"}}))


def test_by_kind_text_names_favorites_as_the_comparison():
    k = {"underdog": {"w": 3, "l": 1, "rate": 0.75, "luck": "too few to tell"}, "favorite": {"w": 1, "l": 1, "rate": 0.5, "luck": "too few to tell"},
         "underdog_tickets": {"w": 1, "l": 0, "units": 0.91}}
    text = teasers.by_kind_text(k, 0.724, dogs_only=True)
    assert "only legs sent in tickets (decision 0048)" in text and "favorite legs 1-1 (50.0%, luck range too few to tell), tracked, not sent ($0 comparison)" in text
    assert "$0 comparison, decision 0047" in teasers.by_kind_text(k, 0.724)


def _graded(n_w, n_l, line=2.5, since=datetime(2026, 12, 2)):
    con = duckdb.connect()
    con.execute(teasers.SCHEMA)
    for i in range(n_w + n_l):
        con.execute("INSERT INTO teaser_legs (leg_key, first_seen_utc, event_id, line) VALUES (?, ?, ?, ?)", [f"k{i}", since + timedelta(hours=i), f"e{i}", line])
        con.execute("INSERT INTO teaser_grades (leg_key, result) VALUES (?, ?)", [f"k{i}", "W" if i < n_w else "L"])
    return con


def test_kill_rule_review_line_at_100_underdog_legs_below_breakeven():
    cfg = {"teasers": {"ticket_legs": "underdog", "underdog_since": "2026-12-01"}}
    assert teasers.review_events(_graded(70, 29), cfg) == []                 # 99 legs: too early
    ev = teasers.review_events(_graded(70, 30), cfg)                          # 100 legs at 70%
    assert len(ev) == 1 and ev[0][0] == "review|NFL|teaser-underdog|2026-12-01" and "REVIEW (not a bet)" in ev[0][1] and "70-30" in ev[0][1]
    assert teasers.review_events(_graded(73, 27), cfg) == []                 # 73% clears 72.4%
    assert teasers.review_events(_graded(70, 30, line=-7.5), cfg) == []      # favorite legs do not count
    assert teasers.review_events(_graded(70, 30, since=datetime(2026, 11, 20)), cfg) == []   # legs before the build date do not count
    assert teasers.review_events(_graded(70, 30), {"teasers": {"ticket_legs": "both", "underdog_since": "2026-12-01"}}) == []


def test_review_line_goes_through_lane_events():
    from engine.picks import playbook
    cfg = {"teasers": {"ticket_legs": "underdog", "underdog_since": "2026-12-01"}, "playbook": {"sports": {}}}
    keys = [k for k, _ in playbook.lane_events(_graded(70, 30), cfg)]
    assert "review|NFL|teaser-underdog|2026-12-01" in keys


def test_live_config_sends_underdog_tickets_and_docs_say_so():
    cfg = yaml.safe_load((ROOT / "config.yaml").read_text())
    st = teasers.settings(cfg)
    assert st["ticket_legs"] == "underdog" and st["underdog_since"] == "2026-12-01" and st["underdog_review_legs"] == 100
    assert st["price"] == -110 and st["real_money"] is True              # decision 0055: underdog-only tickets sent again
    note = cfg["lanes"]["nfl_teasers"]["models"]["wong_teasers"]["note"]
    assert "underdog legs only (decision 0048)" in note and "75.8%" not in note
    charter = (ROOT / "CHARTER.md").read_text()
    assert "decision 0055" in charter and "underdog legs only, sized by decision 0062's rule (1 NFL unit today" in charter and "**Staked:** nothing." not in charter
    assert "decision 0048" in (ROOT / "PLAYBOOK.md").read_text()
