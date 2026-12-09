"""Decision 0058: each script input checked on held-out seasons every Monday; reports and flags, switches nothing."""
from __future__ import annotations

import random
from datetime import datetime, timezone

import duckdb
import pytest

from engine.reports import input_checks as ic
from engine.reports import self_review


def _games(n=600, info=0.0, help_number=True, seed=3):
    """full and without runs: the input moves our number by x; the result carries `info` of x beyond the close."""
    rnd = random.Random(seed)
    full, wo = [], []
    for i in range(n):
        close = rnd.gauss(0, 6)
        x = rnd.gauss(0, 2)
        actual = close + info * x + rnd.gauss(0, 12)
        base = close + rnd.gauss(0, 3)
        own_full = base + x if help_number else base
        own_wo = base if help_number else base + x
        full.append({"game_id": i, "own_margin": own_full, "mkt_margin": close, "actual_margin": actual})
        wo.append({"game_id": i, "own_margin": own_wo, "mkt_margin": close, "actual_margin": actual})
    return full, wo


def test_input_the_close_already_has():
    r = ic.compare(*_games(info=0.0), "own_margin", "mkt_margin", "actual_margin")
    assert r["n"] == 600 and r["market_verdict"] == "the close already has it"


def test_input_that_adds_beyond_the_close():
    r = ic.compare(*_games(info=1.0, n=3000), "own_margin", "mkt_margin", "actual_margin")
    assert r["market_verdict"] == "adds beyond the closing line" and abs(r["weight"] - 1.0) < 0.3


def test_input_that_barely_moves_has_nothing_to_measure():
    full, wo = _games()
    for g, h in zip(full, wo):
        h["own_margin"] = g["own_margin"] - 0.01
    assert ic.compare(full, wo, "own_margin", "mkt_margin", "actual_margin")["market_verdict"] == "no difference to measure"


def test_verdict_words():
    assert ic.number_verdict(5.0, 2.0) == "makes our number better"
    assert ic.number_verdict(-5.0, 2.0) == "makes our number worse"
    assert ic.number_verdict(1.0, 2.0) == "no difference beyond luck"
    assert ic.market_verdict(-1.0, 0.2) == "points the wrong way against the close"


def test_run_records_and_flags_only_changes(monkeypatch):
    rows = [{"sport": "NFL", "input": "forecast wind", "market": "total", "n": 500, "weight": 0.2, "weight_se": 0.4, "err_gain": 0.0,
             "err_luck": 1.0, "market_verdict": "the close already has it", "number_verdict": "no difference beyond luck"}]
    monkeypatch.setattr(ic, "nfl", lambda: [dict(r) for r in rows])
    monkeypatch.setattr(ic, "nba", lambda: (_ for _ in ()).throw(RuntimeError("no box scores")))
    con = duckdb.connect()
    res, changed = ic.run(con, datetime(2026, 12, 14, 17, tzinfo=timezone.utc))
    assert any(r["input"] == "(check failed to run)" and "no box scores" in r["market_verdict"] for r in res)    # fails loudly
    assert len(changed) == 2
    first = ic.telegram_lines(changed, True)
    assert len(first) == 1 and "first look" in first[0]
    _, changed = ic.run(con, datetime(2026, 12, 21, 17, tzinfo=timezone.utc))
    assert [c["input"] for c in changed] == []                                   # nothing changed, nothing sent
    rows[0]["market_verdict"] = "adds beyond the closing line"
    _, changed = ic.run(con, datetime(2026, 12, 28, 17, tzinfo=timezone.utc))
    assert len(changed) == 1 and "now \"adds beyond the closing line\"" in ic.telegram_lines(changed, False)[0]


def test_self_review_page_shows_inputs(tmp_path, monkeypatch):
    monkeypatch.setattr(self_review, "LEARNED", tmp_path / "l.json")
    monkeypatch.setattr(self_review, "OUT", tmp_path / "S.md")
    monkeypatch.setattr(ic, "nfl", lambda: [{"sport": "NFL", "input": "quarterback value", "market": "side", "n": 856, "weight": 0.3,
                                             "weight_se": 0.25, "err_gain": 4.9, "err_luck": 3.3, "market_verdict": "the close already has it",
                                             "number_verdict": "makes our number better"}])
    monkeypatch.setattr(ic, "nba", lambda: [])
    con = duckdb.connect()
    cfg = {"timezone_display": "America/Denver", "playbook": {"live_since": "2026-11-23"}, "teasers": {}}
    ws, lanes = self_review.run(con, cfg, datetime(2026, 12, 14, 17, tzinfo=timezone.utc))
    page = self_review.OUT.read_text()
    assert "## Each input on its own" in page and "| NFL | quarterback value | side | 856 |" in page
    text = self_review.telegram_text(ws, lanes, datetime(2026, 12, 14, 10))
    assert text and "Inputs, first look" in text
