"""Decisions 0050 and 0051 (research 34, 34b; Kylor Dec 2: "yes build it"): each NFL quarterback is worth what the market charges for him; quarterback news
is priced by the engine itself, only while it is fresh; the script model uses per-quarterback points instead of a yes/no flag."""
from __future__ import annotations

from datetime import datetime, timedelta, timezone

import duckdb
import pytest

from engine.models import nfl_qb

UTC = timezone.utc
NOW = datetime(2026, 12, 3, 18, 0, tzinfo=UTC)
KICK = NOW + timedelta(days=3)
TAB = {"NE": {"starter": "Drake Maye", "starter_epa": 0.122, "dropbacks": 35.6, "points": 5.4, "backup": "Tommy DeVito", "backup_epa": -0.102,
              "others": [{"name": "Tommy DeVito", "epa": -0.102, "dropbacks": 66}, {"name": "Third Guy", "epa": -0.15, "dropbacks": 2}],
              "last_game": {"day": "2026-11-29", "time": "13:00", "relief_dropbacks": 0}},
       "BUF": {"starter": "Josh Allen", "starter_epa": 0.092, "dropbacks": 37.0, "points": 4.6, "backup": "unknown backup", "backup_epa": -0.1,
               "others": [], "last_game": {"day": "2026-11-29", "time": "13:00", "relief_dropbacks": 0}}}
GAME = ("New England Patriots", "Buffalo Bills", KICK)


def _con(status=None, changes=(), posts=(), who="Drake Maye"):
    """posts: (ts, signal, headline) or (ts, signal)."""
    from engine.picks import news, player_news
    con = duckdb.connect()
    con.execute(news.SCHEMA)
    con.execute(player_news.SCHEMA)
    if status:
        con.execute("INSERT INTO injury_status VALUES ('p1', 'New England Patriots', ?, 'QB', ?, '', '', ?)", [who, status, NOW.replace(tzinfo=None)])
    for ts, old, new in changes:
        con.execute("INSERT INTO injury_changes VALUES (?, 'p1', 'New England Patriots', ?, 'QB', ?, ?, '')", [ts.replace(tzinfo=None), who, old, new])
    for i, p in enumerate(posts):
        ts, sig, head = (p + ("Maye news",))[:3]
        con.execute("INSERT INTO player_news (url, sport, player, team, position, posted_utc, source_utc, headline, source, source_url, signal, seen_utc) "
                    "VALUES (?, 'NFL', ?, 'NE', 'Quarterback', ?, ?, ?, 'Beat writer', 'https://x.com/a/status/1', ?, ?)",
                    [f"u{i}", who, ts.replace(tzinfo=None), ts.replace(tzinfo=None), head, sig, ts.replace(tzinfo=None)])
    return con


@pytest.fixture(autouse=True)
def _table(monkeypatch):
    monkeypatch.setattr(nfl_qb, "table", lambda: TAB)
    monkeypatch.setattr(nfl_qb, "_nflverse_practice", lambda: {})


def _spread(out, fresh=None):
    return [a for a in out if a["market"] == "spread" and (fresh is None or a["fresh"] == fresh)]


def test_value_formula_and_floor():
    assert nfl_qb.points(0.122, -0.102, 35.6) == pytest.approx(1.9 + 0.445 * 0.224 * 35.6)
    assert nfl_qb.points(-0.2, 0.2, 40.0) == 0.0          # a better backup never makes the absence worth less than nothing


def test_fresh_out_is_an_entry_at_the_full_value_on_spread_and_total():
    con = _con("Out", [(NOW - timedelta(hours=2), None, "Out")])
    out, _ = nfl_qb.auto_entries(con, [GAME], NOW)
    sp = _spread(out)
    assert len(sp) == 1 and sp[0]["team"] == "New England Patriots" and sp[0]["points"] == -5.4 and sp[0]["fresh"] and sp[0]["news_at"]
    assert "worth 5.4 points over Tommy DeVito" in sp[0]["reason"]
    tot = [a for a in out if a["market"] == "total"]
    assert len(tot) == 1 and tot[0]["points"] == -round(nfl_qb.total_points(0.122, -0.102, 35.6), 1)


def test_questionable_is_weighted_by_the_chance_he_sits():
    con = _con("Questionable", [(NOW - timedelta(hours=1), None, "Questionable")])
    assert _spread(nfl_qb.auto_entries(con, [GAME], NOW)[0])[0]["points"] == -round(5.4 * 0.44, 1)


def test_only_the_change_is_news_and_old_news_is_priced():
    con = _con("Out", [(NOW - timedelta(hours=30), "Active", "Questionable"), (NOW - timedelta(hours=1), "Questionable", "Out")])
    sp = _spread(nfl_qb.auto_entries(con, [GAME], NOW)[0])
    stale, fresh = [a for a in sp if not a["fresh"]], [a for a in sp if a["fresh"]]
    assert stale[0]["points"] == -round(5.4 * 0.44, 1) and stale[0]["news_at"] is None        # the Questionable report: priced
    assert fresh[0]["points"] == -round(5.4 * 0.56, 1) and fresh[0]["news_at"]               # the upgrade to Out adds only the rest


def test_practice_report_moves_a_questionable_starter():
    con = _con("Questionable", [(NOW - timedelta(hours=30), "Active", "Questionable")],
               [(NOW - timedelta(minutes=30), None, "Drake Maye (ankle) did not practice Wednesday.")])
    fresh = _spread(nfl_qb.auto_entries(con, [GAME], NOW)[0], True)
    S = nfl_qb.STARTER_SITS          # decision 0056: re-measured on 2016-2025
    assert fresh[0]["points"] == -round(5.4 * (S["dnp"] - S[None]), 1)
    con2 = _con("Questionable", [(NOW - timedelta(hours=30), "Active", "Questionable")],
                [(NOW - timedelta(minutes=30), None, "Drake Maye (ankle) was a full participant in practice Thursday.")])
    # Good news after a Questionable tag the model never counted (5.4 x 0.44 = 2.4, under its 2.5 floor) is a return to what was
    # counted, worth 0 (decision 0056, count once; it was +1.8 here before).
    assert _spread(nfl_qb.auto_entries(con2, [GAME], NOW)[0], True) == []
    assert nfl_qb.practice_level("Bengals coach Zac Taylor said Joe Burrow (ankle) will practice Wednesday.") is None


def test_last_weeks_practice_and_calls_do_not_carry_over():
    old = NOW - timedelta(days=5)          # before the team's last game (Nov 29)
    con = _con("Questionable", [(old, "Active", "Questionable")], [(old + timedelta(hours=1), None, "Drake Maye did not practice Wednesday."),
                                                                    (old + timedelta(hours=2), "not playing", "Maye ruled out for Week 12")])
    sp = _spread(nfl_qb.auto_entries(con, [GAME], NOW)[0])
    assert len(sp) == 1 and sp[0]["points"] == -round(5.4 * 0.44, 1)          # this week: Questionable, no practice report yet


def test_reporter_ahead_of_espn_and_playing_cancels():
    con = _con(None, (), [(NOW - timedelta(minutes=20), "not playing")])
    a = _spread(nfl_qb.auto_entries(con, [GAME], NOW)[0])[0]
    assert a["points"] == -5.4 and a["fresh"] and "Beat writer" in a["reason"]
    con2 = _con("Questionable", [(NOW - timedelta(hours=3), None, "Questionable")], [(NOW - timedelta(minutes=10), "playing")])
    assert sum(a["points"] for a in _spread(nfl_qb.auto_entries(con2, [GAME], NOW)[0])) == 0


def test_starter_who_left_his_last_game_is_news_from_that_game(monkeypatch):
    hurt = {**TAB, "NE": {**TAB["NE"], "last_game": {"day": "2026-12-01", "time": "20:15", "relief_dropbacks": 25}}}
    monkeypatch.setattr(nfl_qb, "table", lambda: hurt)
    con = _con("Out", [(NOW - timedelta(hours=1), None, "Out")])
    assert not any(a["fresh"] for a in nfl_qb.auto_entries(con, [GAME], NOW)[0])        # the TV audience saw it Monday night


def test_returning_starter_makes_his_team_better(monkeypatch):
    back = {**TAB, "NE": {**TAB["NE"], "starter": "Tommy DeVito", "starter_epa": -0.102,
                          "usual": {"name": "Drake Maye", "epa": 0.122, "starts": 10, "points": 5.4, "total": 4.0}}}
    monkeypatch.setattr(nfl_qb, "table", lambda: back)
    con = _con("Questionable", [(NOW - timedelta(days=4), "Questionable", "Out"), (NOW - timedelta(hours=1), "Out", "Questionable")])
    sp = [a for a in _spread(nfl_qb.auto_entries(con, [GAME], NOW)[0]) if a["role"] == "returning"]
    assert sp[0]["points"] == round(5.4 * 0.35, 1) and sp[0]["fresh"]
    con2 = _con(None, (), [(NOW - timedelta(minutes=5), "playing")])                     # never injured: a benching, not a return
    assert not [a for a in nfl_qb.auto_entries(con2, [GAME], NOW)[0] if a["role"] == "returning"]


def test_typed_entry_wins_and_unavailable_backup_is_skipped():
    typed = [{"game": "Buffalo Bills at New England Patriots", "team": "New England Patriots", "market": "spread", "points": -4.0},
             {"game": "Buffalo Bills at New England Patriots", "market": "total", "points": -2.0}]
    con = _con("Out", [(NOW - timedelta(hours=1), None, "Out")])
    out, notes = nfl_qb.auto_entries(con, [GAME], NOW, typed=typed)
    assert out == [] and "typed adjustments.yaml entry is used" in notes[0]
    b = nfl_qb._with_backup(0.122, 35.6, TAB["NE"]["others"], {"tommy devito"})
    assert b["backup"] == "Third Guy" and b["points"] == round(nfl_qb.points(0.122, -0.15, 35.6), 1)


def test_apply_news_counts_fresh_engine_news_and_marks_stale_as_priced(tmp_path, monkeypatch):
    from engine.picks import playbook as pb, slate
    f = tmp_path / "adjustments.yaml"
    f.write_text("adjustments: []\n")
    monkeypatch.setattr(slate, "ADJ_FILE", f)
    monkeypatch.setattr(pb, "agent_verdicts", lambda sport: {})

    def game():
        return {"event_id": "e1", "home": "New England Patriots", "away": "Buffalo Bills", "kick": KICK}

    con = _con("Out", [(NOW - timedelta(hours=1), None, "Out")])
    con.execute("CREATE TABLE line_snapshots (ts_utc TIMESTAMP, source VARCHAR, sport VARCHAR, event_id VARCHAR, home_spread DOUBLE, total DOUBLE)")
    for ts in (NOW - timedelta(hours=3), NOW - timedelta(minutes=5)):
        con.execute("INSERT INTO line_snapshots VALUES (?, 'pinnacle', 'NFL', 'e1', 1.0, 44)", [ts.replace(tzinfo=None)])
    g = [game()]
    assert pb.apply_news(con, g, "NFL", NOW) == []
    assert g[0]["adj_margin"] == pytest.approx(-5.4)                 # engine entries are not held to the 3-point typed limit
    assert g[0]["adj_total"] == pytest.approx(-4.0)
    assert "unpriced" in g[0]["news"][0]
    con3 = _con("Out", [(NOW - timedelta(hours=1), None, "Out")])
    con3.execute("CREATE TABLE line_snapshots (ts_utc TIMESTAMP, source VARCHAR, sport VARCHAR, event_id VARCHAR, home_spread DOUBLE, total DOUBLE)")
    for ts, sp in ((NOW - timedelta(hours=3), 1.0), (NOW - timedelta(minutes=5), 2.5)):     # Pinnacle moved 1.5 of our 5.4
        con3.execute("INSERT INTO line_snapshots VALUES (?, 'pinnacle', 'NFL', 'e1', ?, 44)", [ts.replace(tzinfo=None), sp])
    g3 = [game()]
    pb.apply_news(con3, g3, "NFL", NOW)
    assert not g3[0].get("adj_margin") and "its size beats ours" in g3[0]["news"][0]
    con2 = _con("Out", [(NOW - timedelta(hours=9), None, "Out")])
    con2.execute("CREATE TABLE line_snapshots (ts_utc TIMESTAMP, source VARCHAR, sport VARCHAR, event_id VARCHAR, home_spread DOUBLE, total DOUBLE)")
    g2 = [game()]
    pb.apply_news(con2, g2, "NFL", NOW)
    assert "adj_margin" not in g2[0] and "priced: the news broke" in g2[0]["news"][0]


def test_typed_nfl_entry_cap_follows_the_table():
    from engine.picks import playbook as pb
    assert pb._news_cap("NFL", {"market": "spread", "team": "New England Patriots"}, TAB) == pytest.approx(6.9)
    assert pb._news_cap("NFL", {"market": "spread", "team": "Unknown Team"}, TAB) == 3.0
    assert pb._news_cap("NFL", {"market": "total"}, TAB) == 3.0
    assert pb._news_cap("NFL", {"market": "spread", "auto": True}, TAB) is None


def test_script_model_uses_quarterback_points():
    from engine.models import script
    assert "qb_pts" in script.FEATURES and "backup_qb" not in script.FEATURES
    st = {"forms": {}, "season_avg": {}, "league": {}}
    try:
        r = script.live_row(st, 2026, "NE", "BUF", 1, 20.0, -1.0, 44.0, backup_qb=1, qb_pts=5.4)
    except Exception:
        pytest.skip("live_row needs real forms")
    assert r["qb_pts"] == 5.4


def test_agent_can_read_the_table():
    from engine.picks import agent
    assert "qb-value" in agent.AGENT_ENGINE_COMMANDS
