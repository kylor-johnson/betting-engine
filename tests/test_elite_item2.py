"""Elite plan item 2 (Dec 16): bugs found by the outside review and the Dec 2 review, each with the case that showed it."""
from __future__ import annotations

from engine.picks import playbook

SRC = "https://www.espn.com/nfl/injuries"
ASSUMES = "Cam Ward and Trevor Lawrence start; Spears and Harrell to IR already priced"


def _clear(because: str) -> dict:
    return {"verdict": "clear", "because": because, "market_assumes": ASSUMES, "source": SRC}


def test_titans_style_clear_is_held():
    """Tennessee +15, Nov 24: cleared on absences that 'do not explain the gap; nothing else found'. It lost; the playbook says nothing
    found is a hold."""
    assert not playbook.valid_clear(_clear("Tennessee's new absences are not starters and do not explain the gap; nothing else found."))
    assert not playbook.valid_clear(_clear("Checked both injury reports: no absence on either side that the number has missed."))
    assert not playbook.valid_clear(_clear("No injury news for either team since Monday; the market number looks stale to me."))
    assert not playbook.valid_clear(_clear("Nothing explains the market's number; the model's script is simply further from it."))


def test_a_real_positive_reason_still_clears():
    assert playbook.valid_clear(_clear("Pinnacle moved 2 points at 10:12 MT after Ward was ruled out (Schefter); Wagerhouse has not moved."))


def test_game_season_labels():
    from datetime import datetime
    assert playbook.game_season("NBA", datetime(2026, 12, 16)) == 2027          # 2026-27, labelled by its end year (nba_data)
    assert playbook.game_season("NBA", datetime(2027, 4, 10)) == 2027
    assert playbook.game_season("NBA", datetime(2027, 10, 22)) == 2028         # opening night of the next season, not last season
    assert playbook.game_season("NFL", datetime(2027, 1, 10)) == 2026          # a playoff game belongs to the season before
    assert playbook.game_season("NFL", datetime(2027, 9, 9)) == 2027
    assert playbook.game_season("College", datetime(2027, 1, 1)) == 2026       # a bowl game
    assert playbook.game_season("College", datetime(2027, 8, 28)) == 2027


def test_next_season_opener_gets_no_number_from_last_seasons_form():
    """Before: an October opener read LAST season's form as if it were this season's. Now its season has no games yet, so it falls under
    the same minimum the model was fitted with and gets no number (a problem line), never last season's numbers."""
    from datetime import date
    from engine.models import college_script, nba_script
    r = nba_script.live_row({"runs": {}, "finals": {}, "last_day": {}}, 2028, "BOS", "NYK", 1, 110.0, date(2027, 10, 22))
    assert r["games"] < playbook.NBA_MIN_GAMES
    r = college_script.live_row({"runs": {}, "finals": {}}, 2027, 1, 2, 1, 0, 28.0)
    assert min(r["games"], r["opp_games"]) < playbook.COLLEGE_MIN_GAMES


def test_nba_box_scores_refresh_without_props(monkeypatch):
    """The NBA numbers fetch their own box scores (before, only props grading did, and only with an NBA prop open); twice in one read
    is one download."""
    from engine.models import nba_data
    calls = []
    monkeypatch.setattr(nba_data, "download", lambda seasons, log=None: calls.append(seasons) or 0)
    monkeypatch.setattr(nba_data, "_REFRESHED", {})
    nba_data.refresh(2027)
    nba_data.refresh(2027)
    assert calls == [[2027]]
    assert nba_data.season_window(2028) == (__import__("datetime").date(2027, 10, 15), __import__("datetime").date(2028, 6, 30))


def test_box_score_check_warns_only_in_season(monkeypatch):
    from datetime import date, datetime, timezone
    from engine import checks
    from engine.models import nba_data
    monkeypatch.setattr(nba_data, "newest_game_date", lambda: date(2026, 12, 10))
    assert checks.nba_box_scores_note(datetime(2026, 12, 16, 20, tzinfo=timezone.utc)).startswith("WARNING")
    monkeypatch.setattr(nba_data, "newest_game_date", lambda: date(2026, 12, 15))
    assert checks.nba_box_scores_note(datetime(2026, 12, 16, 20, tzinfo=timezone.utc)).startswith("fresh")
    assert checks.nba_box_scores_note(datetime(2027, 8, 1, 20, tzinfo=timezone.utc)) == "out of season"


def test_live_backup_flag_matches_training():
    """Dec 2 review proposal 2: training marks every game the established starter misses; live, a backup's 2nd+ start carried no flag.
    Now each team's live `established_out` must match training's flag on that team's latest game. Needs the nflverse files (Kylor's Mac)."""
    import pytest
    from engine.models import nfl_qb
    if not nfl_qb.GAMES_CSV.exists():
        pytest.skip("nflverse files not on this machine")
    tab, gv = nfl_qb.table(), nfl_qb.game_values()
    for team, v in tab.items():
        last = (v.get("last_game") or {}).get("game_id")
        trained = gv.get((last, team))
        live = (v.get("established_out") or {}).get("points")
        assert (trained is None) == (live is None), (team, trained, live)
        if live is not None:
            assert abs(live - trained) < 1.0, (team, trained, live)
