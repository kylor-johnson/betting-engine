"""Research 28: the teaser per-game cap must treat game_cap_units 0 as 'no cap' (decision 0041), like playbook.py does."""
from datetime import datetime, timezone

import duckdb

from engine.picks import teasers
from test_review14 import S

UTC = timezone.utc


def _tickets(monkeypatch, playbook_cfg):
    con = duckdb.connect()
    con.execute(teasers.SCHEMA)
    import engine.version as v
    monkeypatch.setattr(v, "stamp", lambda cfg, con: "test")
    now = datetime(2029, 12, 31, tzinfo=UTC)
    cfg = {"teasers": {}, "timezone_display": "America/Denver", "unit": 25, "playbook": playbook_cfg}
    teasers.scan({**cfg, "teasers": {"real_money": False}}, con, [S(), S(event_id="e2", home="PIT", away="DEN", home_spread=2.5, total=38.0)], now)
    sent = []
    out = teasers.tickets_to_send(cfg, con, now, sender=lambda env, text, lane, kind: sent.append((lane, kind)))
    return out, sent


def test_cap_zero_means_no_cap_and_the_ticket_is_staked(monkeypatch):
    out, sent = _tickets(monkeypatch, {"live_since": "2029-12-30", "game_cap_units": 0})
    assert len(out) == 1 and "TEASER BET (A)" in out[0] and "PAPER" not in out[0]
    assert sent == [("nfl_teasers", "bet")]


def test_a_real_cap_still_applies(monkeypatch):
    from engine.picks import playbook
    monkeypatch.setattr(playbook, "game_exposure", lambda con, ev: 25.0)
    out, sent = _tickets(monkeypatch, {"live_since": "2029-12-30", "game_cap_units": 1})
    assert len(out) == 1 and "PAPER TEASER" in out[0]
