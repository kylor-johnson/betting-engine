"""Decision 0056 (Kylor, Dec 2: "build it"): quarterback news read with its context, measured base rates, every change counted once."""
from __future__ import annotations

from datetime import timedelta

import pytest

from engine.models import nfl_qb
from test_decision_0050 import NOW, GAME, TAB, _con, _spread, _table  # noqa: F401  (fixture reused)


def _add_comment(con, ts, status, comment, who="Drake Maye"):
    con.execute("INSERT INTO injury_comments VALUES (?, 'p1', 'New England Patriots', ?, 'QB', ?, ?)", [ts.replace(tzinfo=None), who, status, comment])


def _change(con, ts, old, new, comment, who="Drake Maye"):
    con.execute("INSERT INTO injury_changes VALUES (?, 'p1', 'New England Patriots', ?, 'QB', ?, ?, ?)", [ts.replace(tzinfo=None), who, old, new, comment])


def test_williams_replay_adds_nothing():
    """Nov 26: 'fine' after X-rays, then ESPN Questionable ('having an X-ray'). Dec 2: back to Active after a full practice. Nothing about the
    game changed, so nothing is added (review of Dec 2, section 0)."""
    t0 = NOW - timedelta(days=1)          # after the team's last game (Nov 29 in the fixture)
    con = _con("Active", (), [(t0 - timedelta(minutes=40), None, "Drake Maye told reporters that he was \"fine\" after undergoing X-rays")])
    _change(con, t0, "Active", "Questionable", "Maye is having an X-ray performed after Sunday's win.")
    _change(con, NOW - timedelta(minutes=30), "Questionable", "Active", "Maye (finger) was a full participant in Wednesday's practice.")
    assert sum(a["points"] for a in nfl_qb.auto_entries(con, [GAME], NOW)[0]) == 0


def test_uncounted_downgrade_makes_the_return_worth_nothing():
    """Without any context: a stale Questionable worth under the model floor was counted by nobody, so the return is not news."""
    tab = {**TAB, "NE": {**TAB["NE"], "points": 4.6}}
    import engine.models.nfl_qb as q
    q_table = q.table
    q.table = lambda: tab
    try:
        con = _con("Active", [(NOW - timedelta(hours=30), "Active", "Questionable"), (NOW - timedelta(minutes=30), "Questionable", "Active")])
        fresh = _spread(nfl_qb.auto_entries(con, [GAME], NOW)[0], True)
        assert sum(a["points"] for a in fresh) == 0
    finally:
        q.table = q_table


def test_counted_downgrade_still_reverses():
    """A stale Questionable at or above the model floor was counted by the model, so the return is real news (value 5.4 x 0.44 = 2.4 is
    under the floor; Out at 5.4 is over it)."""
    con = _con("Active", [(NOW - timedelta(hours=30), "Questionable", "Out"), (NOW - timedelta(minutes=30), "Out", "Active")])
    fresh = _spread(nfl_qb.auto_entries(con, [GAME], NOW)[0], True)
    assert fresh and fresh[0]["points"] > 0


def test_concussion_uses_its_own_rate():
    con = _con("Questionable", ())
    _change(con, NOW - timedelta(hours=1), None, "Questionable", "Maye entered the concussion protocol after Sunday's loss.")
    sp = _spread(nfl_qb.auto_entries(con, [GAME], NOW)[0])
    assert sp[0]["points"] == -round(5.4 * nfl_qb.CONCUSSION_SITS, 1)


def test_precaution_with_no_practice_is_not_news_and_practice_then_is():
    con = _con("Questionable", ())
    _change(con, NOW - timedelta(hours=3), None, "Questionable", "Maye (ankle) was listed as a precaution, coach said.")
    assert _spread(nfl_qb.auto_entries(con, [GAME], NOW)[0]) == []
    _add_comment(con, NOW - timedelta(minutes=20), "Questionable", "Maye (ankle) was limited at Wednesday's practice.")
    sp = _spread(nfl_qb.auto_entries(con, [GAME], NOW)[0], True)
    assert sp[0]["points"] == -round(5.4 * nfl_qb.STARTER_SITS["limited"], 1)


def test_context_words():
    assert nfl_qb.context("Williams told reporters he was \"fine\" after X-rays") == "minor"
    assert nfl_qb.context("Herbert (concussion) did not practice on Wednesday.") == "concussion"
    assert nfl_qb.context("Watson cleared the concussion protocol Friday") != "concussion"
    assert nfl_qb.context("Purdy completed 21 of 26 passes") is None


def test_espn_blurb_logged_when_only_the_words_change(monkeypatch):
    from engine.picks import news
    import duckdb
    con = duckdb.connect()
    con.execute(news.SCHEMA)
    p = lambda c: [news.Player("p1", "San Francisco 49ers", "Brock Purdy", "QB", "Questionable", "", c)]
    monkeypatch.setattr(news, "fetch", lambda sport="NFL": p("Purdy (ankle) will be evaluated Wednesday."))
    news.check(con, NOW)
    monkeypatch.setattr(news, "fetch", lambda sport="NFL": p("Purdy (ankle) was limited at Wednesday's practice."))
    changes, _ = news.check(con, NOW + timedelta(hours=1))
    rows = con.execute("SELECT comment FROM injury_comments ORDER BY ts_utc").fetchall()
    assert changes == [] and [r[0] for r in rows][-1].startswith("Purdy (ankle) was limited")


def test_partly_priced_engine_entry_turns_the_backup_flag_on():
    from engine.picks import playbook
    t = NOW - timedelta(hours=2)
    a = {"game": "Buffalo Bills at New England Patriots", "team": "New England Patriots", "market": "spread", "points": -5.4, "auto": True,
         "news_at": nfl_qb._mt(t.replace(tzinfo=None))}
    rows = [(t - timedelta(hours=1), -3.0, 44.0), (t + timedelta(hours=1), -1.0, 44.0)]     # home spread moved 2 of the 5.4 expected
    assert playbook.qb_out([a], rows, "New England Patriots", "Buffalo Bills", "New England Patriots")


def test_timing_log_writes_once_and_follows_pinnacle():
    import duckdb
    from engine.odds import snapshots
    from engine.reports import news_timing
    con = duckdb.connect()
    con.execute(snapshots.SCHEMA)
    t = (NOW - timedelta(hours=30)).replace(tzinfo=None)
    kick = NOW.replace(tzinfo=None) - timedelta(hours=1)
    for ts, sp in ((t - timedelta(hours=2), -3.0), (t + timedelta(minutes=5), -3.0), (t + timedelta(hours=20), 0.5)):
        con.execute("INSERT INTO line_snapshots (ts_utc, source, sport, event_id, away, home, start_utc, home_spread) VALUES (?, 'pinnacle', 'NFL', 'e1', "
                    "'Buffalo Bills', 'New England Patriots', ?, ?)", [ts, kick, sp])
    g = {"event_id": "e1", "home": "New England Patriots", "away": "Buffalo Bills", "kick": kick.replace(tzinfo=__import__("datetime").timezone.utc)}
    a = {"game": "Buffalo Bills at New England Patriots", "team": "New England Patriots", "market": "spread", "points": -3.0, "auto": True,
         "fresh": True, "role": "starter", "news_at": nfl_qb._mt(t), "reason": "Maye did not practice", "source": "x"}
    read = (t + timedelta(minutes=10)).replace(tzinfo=__import__("datetime").timezone.utc)
    assert news_timing.log(con, [g], [a], read) == 1 and news_timing.log(con, [g], [a], read) == 0
    e = news_timing.follow(con)[0]
    assert e["at_read"] == 0.0 and e["close"] == 3.5          # home spread -3 -> +0.5: 3.5 points against the Patriots
    assert "First (Pinnacle moved half a point our way only after our read): 1" in news_timing.text(con)


def test_pinnacle_outlier_needs_agreeing_books():
    from engine.odds import books
    assert books.pinnacle_outlier(-1.0, {"fanduel": -2.5, "betmgm": -2.5, "bet365": -3.0}) == 1.5
    assert books.pinnacle_outlier(-2.0, {"fanduel": -2.5, "betmgm": -2.5, "bet365": -3.0}) is None
    assert books.pinnacle_outlier(-1.0, {"fanduel": -2.5, "betmgm": -4.5, "bet365": -3.0}) is None      # books disagree: no evidence


def test_stand_in_status_not_priced_while_the_usual_starter_may_return(monkeypatch):
    tab = {**TAB, "NE": {**TAB["NE"], "starter": "Tommy DeVito", "usual": {"name": "Drake Maye", "points": 5.4, "total": 4.0, "epa": 0.122}}}
    monkeypatch.setattr(nfl_qb, "table", lambda: tab)
    con = _con("Questionable", who="Drake Maye")
    _change(con, NOW - timedelta(days=3), "Active", "Out", "Maye (ankle) is out.", who="Drake Maye")
    _change(con, NOW - timedelta(hours=1), "Out", "Questionable", "Maye (ankle) was limited at practice.", who="Drake Maye")
    _change(con, NOW - timedelta(minutes=30), "Active", "Questionable", "DeVito (ankle) is expected to be limited.", who="Tommy DeVito")
    teams = {a["role"] for a in nfl_qb.auto_entries(con, [GAME], NOW)[0]}
    assert teams == {"returning"}
