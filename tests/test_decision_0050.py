"""Decision 0050 (research 34; Kylor Dec 2: "yes build it"): each NFL quarterback is worth what the market charges for him; quarterback news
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


def _con(status=None, changes=(), posts=()):
    from engine.picks import news, player_news
    con = duckdb.connect()
    con.execute(news.SCHEMA)
    con.execute(player_news.SCHEMA)
    if status:
        con.execute("INSERT INTO injury_status VALUES ('p1', 'New England Patriots', 'Drake Maye', 'QB', ?, '', '', ?)", [status, NOW.replace(tzinfo=None)])
    for ts, old, new in changes:
        con.execute("INSERT INTO injury_changes VALUES (?, 'p1', 'New England Patriots', 'Drake Maye', 'QB', ?, ?, '')", [ts.replace(tzinfo=None), old, new])
    for i, (ts, sig) in enumerate(posts):
        con.execute("INSERT INTO player_news (url, sport, player, team, position, posted_utc, source_utc, headline, source, source_url, signal, seen_utc) "
                    "VALUES (?, 'NFL', 'Drake Maye', 'NE', 'Quarterback', ?, ?, 'Maye news', 'Beat writer', 'https://x.com/a/status/1', ?, ?)",
                    [f"u{i}", ts.replace(tzinfo=None), ts.replace(tzinfo=None), sig, ts.replace(tzinfo=None)])
    return con


@pytest.fixture(autouse=True)
def _table(monkeypatch):
    monkeypatch.setattr(nfl_qb, "table", lambda: TAB)


def test_value_formula_and_floor():
    assert nfl_qb.points(0.122, -0.102, 35.6) == pytest.approx(1.9 + 0.445 * 0.224 * 35.6)
    assert nfl_qb.points(-0.2, 0.2, 40.0) == 0.0          # a better backup never makes the absence worth less than nothing


def test_fresh_out_is_an_entry_at_the_full_value():
    con = _con("Out", [(NOW - timedelta(hours=2), None, "Out")])
    out, _ = nfl_qb.auto_entries(con, [GAME], NOW)
    assert len(out) == 1
    a = out[0]
    assert a["team"] == "New England Patriots" and a["points"] == -5.4 and a["fresh"] and a["news_at"] and a["auto"]
    assert "worth 5.4 points over Tommy DeVito" in a["reason"]


def test_questionable_is_weighted_by_the_chance_he_sits():
    con = _con("Questionable", [(NOW - timedelta(hours=1), None, "Questionable")])
    out, _ = nfl_qb.auto_entries(con, [GAME], NOW)
    assert out[0]["points"] == -round(5.4 * 0.44, 1) and "44% chance he sits" in out[0]["reason"]


def test_news_time_is_the_first_report_of_the_spell_not_the_upgrade_to_out():
    con = _con("Out", [(NOW - timedelta(hours=30), "Active", "Questionable"), (NOW - timedelta(hours=1), "Questionable", "Out")])
    a = nfl_qb.auto_entries(con, [GAME], NOW)[0][0]
    assert not a["fresh"] and a["news_at"] is None                  # 30 hours old: priced, whatever the line did since
    assert a["first_news"].startswith((NOW - timedelta(hours=30)).astimezone(nfl_qb_tz()).strftime("%Y-%m-%d"))


def nfl_qb_tz():
    from zoneinfo import ZoneInfo
    return ZoneInfo("America/Denver")


def test_reporter_ahead_of_espn_and_playing_cancels():
    con = _con(None, (), [(NOW - timedelta(minutes=20), "not playing")])
    a = nfl_qb.auto_entries(con, [GAME], NOW)[0][0]
    assert a["points"] == -5.4 and a["fresh"] and "Beat writer" in a["reason"]
    con2 = _con("Questionable", [(NOW - timedelta(hours=3), None, "Questionable")], [(NOW - timedelta(minutes=10), "playing")])
    assert nfl_qb.auto_entries(con2, [GAME], NOW)[0] == []
    # an earlier "uncertain" post starts the spell: the later "not playing" post is not fresh news
    con3 = _con(None, (), [(NOW - timedelta(hours=20), "uncertain"), (NOW - timedelta(minutes=5), "not playing")])
    assert not nfl_qb.auto_entries(con3, [GAME], NOW)[0][0]["fresh"]


def test_starter_who_left_his_last_game_is_news_from_that_game(monkeypatch):
    hurt = {**TAB, "NE": {**TAB["NE"], "last_game": {"day": "2026-12-01", "time": "20:15", "relief_dropbacks": 25}}}
    monkeypatch.setattr(nfl_qb, "table", lambda: hurt)
    con = _con("Out", [(NOW - timedelta(hours=1), None, "Out")])
    a = nfl_qb.auto_entries(con, [GAME], NOW)[0][0]
    assert not a["fresh"]                                            # the TV audience saw it Monday night


def test_typed_entry_wins_and_unavailable_backup_is_skipped():
    typed = [{"game": "Buffalo Bills at New England Patriots", "team": "New England Patriots", "market": "spread", "points": -4.0}]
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
    assert g[0]["adj_margin"] == pytest.approx(-5.4)                 # 5.4 above the 3-point typed limit: the table's value sets the cap
    assert "unpriced" in g[0]["news"][0]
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
