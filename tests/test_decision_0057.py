"""Decision 0057: the weekly self-review. Weights learn on tracked markets only, beyond luck only; lanes are judged on their dates by fixed
rules; money is never switched by code."""
from __future__ import annotations

import random
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

import duckdb
import pytest

from engine.picks import playbook
from engine.reports import self_review

MT = ZoneInfo("America/Denver")


@pytest.fixture(autouse=True)
def _paths(tmp_path, monkeypatch):
    from engine.reports import input_checks
    monkeypatch.setattr(input_checks, "nfl", lambda: [])
    monkeypatch.setattr(input_checks, "nba", lambda: [])
    monkeypatch.setattr(self_review, "LEARNED", tmp_path / "learned.json")
    monkeypatch.setattr(self_review, "OUT", tmp_path / "SELF-REVIEW.md")


def _cfg(nba_full_game="paper", learned=True):
    return {"timezone_display": "America/Denver", "unit": 25, "units_by_sport": {"NFL": 50, "NBA": 25, "College": 25},
            "playbook": {"live_since": "2026-11-23", "learned_weights": learned, "weights": {"side": 0.25, "total": 0.35, "team_total": 0.4},
                         "sports": {"NBA": {"full_game": nba_full_game, "props_stake": False},
                                    "NFL": {"full_game": "paper", "props_stake": False}}},
            "teasers": {"ticket_legs": "underdog", "underdog_since": "2026-12-01"}}


def _con_with_candidates(sport="NBA", market="total", n=400, true_w=0.0, seed=1):
    con = duckdb.connect()
    con.execute(playbook.SCHEMA)
    rnd = random.Random(seed)
    t = datetime(2026, 11, 24)
    for i in range(n):
        mkt = 220 + rnd.gauss(0, 5)
        own = mkt + rnd.gauss(0, 4)
        y = mkt + true_w * (own - mkt) + rnd.gauss(0, 3)
        con.execute("INSERT INTO playbook_candidates (cand_key, first_seen_utc, sport, event_id, market, side, own_value, market_value, outcome) "
                    "VALUES (?, ?, ?, ?, ?, 'over', ?, ?, ?)", [f"k{i}", t + timedelta(minutes=i), sport, f"e{i}", market, own, mkt, y])
    return con


def test_fit_recovers_the_weight_and_its_luck():
    rows = [(m + d, m, m + 0.6 * d + e) for m, d, e in [(0, x / 10, ((x * 7) % 5 - 2) / 10) for x in range(-50, 50)]]
    w, se = self_review.fit(rows)
    assert abs(w - 0.6) < 0.05 and se < 0.05


def test_weight_moves_only_beyond_luck():
    assert self_review.weight_move(0.35, 0.1, 0.2) is None          # inside two standard errors: kept
    assert self_review.weight_move(0.35, -0.3, 0.1) == 0.0          # beyond luck, clipped to 0
    assert self_review.weight_move(0.25, 1.4, 0.2) == 1.0           # clipped to 1


def test_tracked_market_learns_by_itself_and_settings_uses_it():
    con = _con_with_candidates(true_w=0.0)
    cfg = _cfg()
    now = datetime(2026, 12, 14, 17, tzinfo=timezone.utc)
    rows = self_review.learn_weights(con, cfg, now)
    r = next(x for x in rows if x["sport"] == "NBA" and x["market"] == "total")
    assert r["tracked"] and r["new"] < 0.1 and r["applied"]
    assert playbook.settings(cfg, "NBA")["weights"]["total"] == r["new"]
    assert playbook.settings(cfg, "NBA")["config_weights"]["total"] == 0.35
    assert playbook.settings(_cfg(learned=False), "NBA")["weights"]["total"] == 0.35       # switch off = config weights


def test_sent_market_only_asks():
    con = _con_with_candidates(true_w=0.0)
    cfg = _cfg(nba_full_game="staked")
    rows = self_review.learn_weights(con, cfg, datetime(2026, 12, 14, 17, tzinfo=timezone.utc))
    r = next(x for x in rows if x["market"] == "total")
    assert not r["tracked"] and r["new"] < 0.1 and not r["applied"]
    assert self_review.learned_for("NBA") == {}
    text = self_review.telegram_text(rows, [], datetime(2026, 12, 14, 10, tzinfo=MT))
    assert "waits for your yes" in text


def test_too_few_never_moves():
    con = _con_with_candidates(n=30)
    rows = self_review.learn_weights(con, _cfg(), datetime(2026, 12, 14, 17, tzinfo=timezone.utc))
    assert all(r["new"] is None for r in rows)


def test_judge_rules_fixed_before_the_data():
    assert self_review.judge(0.03, 60, 0.01, 0.0, False)[0].startswith("PASSED")
    assert self_review.judge(0.004, 60, 0.002, 0.005, False)[0].startswith("NO ANSWER")    # under the lane's bar
    assert self_review.judge(-0.03, 60, 0.01, 0.0, False)[0].startswith("FAILED")
    assert self_review.judge(0.0, 60, 0.02, 0.0, False) == ("NO ANSWER: inside luck, extended once", True)
    assert self_review.judge(0.0, 60, 0.02, 0.0, True)[0] == "FAILED: no edge shown in two windows"


def _con_with_picks(clv_after=-0.03, n=30, sport="NBA", market="total"):
    con = duckdb.connect()
    con.execute(playbook.SCHEMA)
    con.execute("CREATE TABLE IF NOT EXISTS teaser_legs (leg_key VARCHAR, first_seen_utc TIMESTAMP, line DOUBLE)")
    con.execute("CREATE TABLE IF NOT EXISTS teaser_grades (leg_key VARCHAR, result VARCHAR)")
    t = datetime(2026, 12, 2, 18)
    for i in range(n):
        con.execute("INSERT INTO playbook_picks (pick_key, sport, market, price, units, first_seen_utc) VALUES (?, ?, ?, -110, 0, ?)",
                    [f"p{i}", sport, market, t])
        con.execute("INSERT INTO playbook_grades (pick_key, result, profit_units, clv_chance) VALUES (?, 'L', 0, ?)",
                    [f"p{i}", clv_after + playbook.chance_needed(-110) - 0.5 + 0.002 * (i % 3)])
    return con


def test_lane_waits_for_its_date_then_fails_and_relooks():
    # decision 0074: first look on its fixed date (NBA full-game: Feb 15), the next on the next fixed date (Apr 20), never a rolling date
    con = _con_with_picks(-0.03)
    cfg = _cfg()
    before = self_review.review_lanes(con, cfg, datetime(2027, 2, 10, 17, tzinfo=timezone.utc))
    assert not [r for r in before if r["lane"] == "NBA full-game"]
    on = self_review.review_lanes(con, cfg, datetime(2027, 2, 15, 17, tzinfo=timezone.utc))
    nba = next(r for r in on if r["lane"] == "NBA full-game")
    assert nba["verdict"].startswith("FAILED") and "next fixed review date" in nba["action"]
    again = self_review.review_lanes(con, cfg, datetime(2027, 3, 20, 17, tzinfo=timezone.utc))
    assert not [r for r in again if r["lane"] == "NBA full-game"]               # 28 days on is no longer a look
    later = self_review.review_lanes(con, cfg, datetime(2027, 4, 20, 17, tzinfo=timezone.utc))
    assert [r for r in later if r["lane"] == "NBA full-game"]


def test_passed_lane_asks_and_never_stakes():
    con = _con_with_picks(+0.05)
    cfg = _cfg()
    on = self_review.review_lanes(con, cfg, datetime(2027, 2, 15, 17, tzinfo=timezone.utc))
    nba = next(r for r in on if r["lane"] == "NBA full-game")
    assert nba["verdict"].startswith("PASSED") and "Nothing changes until you say yes" in nba["action"]
    assert cfg["playbook"]["sports"]["NBA"]["full_game"] == "paper"
    assert not [r for r in self_review.review_lanes(con, cfg, datetime(2027, 3, 1, 17, tzinfo=timezone.utc)) if r["lane"] == "NBA full-game"]


def test_nothing_happened_sends_nothing_and_page_is_written():
    con = _con_with_candidates(n=30)
    cfg = _cfg()
    ws, lanes = self_review.run(con, cfg, datetime(2026, 12, 14, 17, tzinfo=timezone.utc))
    assert self_review.telegram_text(ws, lanes, datetime(2026, 12, 14, 10, tzinfo=MT)) is None
    page = self_review.OUT.read_text()
    assert "## Review plan" in page and "NBA full-game | 2027-02-15" in page


def test_plan_covers_every_scorecard_lane():
    from engine.reports import scorecard
    assert {x[0] for x in scorecard.LANES} == set(self_review.PLAN)


def test_due_monday_after_9():
    mon = datetime(2026, 12, 14, 9, 30, tzinfo=MT)
    assert self_review.due(mon, None) and not self_review.due(mon, "2026-12-14") and not self_review.due(mon + timedelta(days=1), None)
