"""Decision 0067: college basketball lines logged in their own tables, never a lane."""
from datetime import date, datetime, timedelta, timezone
from zoneinfo import ZoneInfo

import duckdb

from engine import config
from engine.odds import cbb_log

NOW = datetime(2026, 12, 15, 3, 0, tzinfo=timezone.utc)
MT = ZoneInfo("America/Denver")


def _wh(t1="Siena", t2="Monmouth", fav="Siena", spread=-6, rot=601, start="2026-12-15 17:00:01.000", total=None):
    return {"Team1ID": t1, "Team2ID": t2, "Team1RotNum": rot, "FavoredTeamID": fav, "Spread": spread, "SpreadAdj1": -110,
            "SpreadAdj2": -110, "GameDateTime": start, "TotalPoints": total, "TtlPtsAdj1": -110 if total else None,
            "TtlPtsAdj2": -110 if total else None, "MoneyLine1": None, "MoneyLine2": None, "CircledMaxWagerSpread": None,
            "PeriodDescription": "Game"}


def test_wagerhouse_rows_keep_rotation_and_home_spread():
    rows = cbb_log.wh_rows([_wh(), _wh(start="2026-12-14 17:00:01.000", rot=603)], NOW)
    assert len(rows) == 1                       # the game already started is left out
    r = rows[0]
    assert r[1] == "wagerhouse" and r[2] == 601 and (r[3], r[4]) == ("Siena", "Monmouth")
    assert r[6] == 6.0                          # Siena (away) favoured by 6: home +6


def test_pinnacle_rows_keep_rotation_limits_and_skip_alternates():
    matchups = [{"id": 1, "type": "matchup", "rotation": 613, "startTime": "2026-12-16T00:00:00Z",
                 "participants": [{"alignment": "home", "name": "Duquesne"}, {"alignment": "away", "name": "Delaware"}]},
                {"id": 2, "type": "matchup", "parent": {"id": 1}, "startTime": "2026-12-16T00:00:00Z", "participants": []}]
    markets = [{"matchupId": 1, "period": 0, "status": "open", "type": "spread", "isAlternate": False,
                "limits": [{"amount": 1500, "type": "maxRiskStake"}],
                "prices": [{"designation": "home", "points": -8.0, "price": -105}, {"designation": "away", "points": 8.0, "price": -108}]},
               {"matchupId": 1, "period": 0, "status": "open", "type": "spread", "isAlternate": True,
                "prices": [{"designation": "home", "points": -10.0, "price": 120}, {"designation": "away", "points": 10.0, "price": -150}]},
               {"matchupId": 1, "period": 0, "status": "open", "type": "total", "limits": [{"amount": 750, "type": "maxRiskStake"}],
                "prices": [{"designation": "over", "points": 134.5, "price": -110}, {"designation": "under", "points": 134.5, "price": -104}]}]
    rows = cbb_log.pin_rows(matchups, markets, NOW, None)
    assert len(rows) == 1
    r = rows[0]
    assert (r[2], r[3], r[4], r[6], r[11], r[14], r[15]) == (613, "Delaware", "Duquesne", -8.0, 134.5, 1500, 750)


def test_closing_read_due_once_per_tip_time():
    con = duckdb.connect()
    con.execute(cbb_log.SCHEMA)
    start = NOW + timedelta(minutes=15)
    row = (NOW - timedelta(hours=2), "pinnacle", 613, "A", "B", start, -8.0, -105.0, -108.0, None, None, 140.0, -110.0, -110.0,
           None, None, None)
    con.execute(f"INSERT INTO cbb_lines VALUES ({','.join('?' * 17)})", [x.replace(tzinfo=None) if isinstance(x, datetime) else x for x in row])
    con.execute("INSERT INTO cbb_reads VALUES (?,?,?,?,?,?)", [(NOW - timedelta(hours=2)).replace(tzinfo=None), "read", True, 1, 1, ""])
    assert cbb_log.closing_due(con, NOW) == start
    cbb_log.store(con, [], [], NOW, "closing")
    assert cbb_log.closing_due(con, NOW + timedelta(minutes=2)) is None      # already read for this tip
    assert cbb_log.closing_due(con, NOW - timedelta(minutes=30)) is None     # too early


def test_results_parse_and_fetch_once_a_day():
    data = {"events": [{"id": "401", "date": "2026-12-15T00:00Z", "competitions": [{
        "neutralSite": True, "conferenceCompetition": False, "status": {"type": {"completed": True}},
        "competitors": [{"homeAway": "home", "score": "71", "team": {"id": "1", "displayName": "Duke Blue Devils"}},
                        {"homeAway": "away", "score": "60", "team": {"id": "2", "displayName": "Campbell Fighting Camels"}}]}]}]}
    rows = cbb_log.results_rows(data, date(2026, 12, 14), NOW)
    assert rows[0][1:2] == ("401",) and rows[0][7:12] == (60, 71, True, True, False)
    con = duckdb.connect()
    con.execute(cbb_log.SCHEMA)
    at = datetime(2026, 12, 15, 15, 0, tzinfo=timezone.utc)     # 8am MT
    assert cbb_log.results_due(con, at, MT) == date(2026, 12, 14)
    con.execute("INSERT INTO cbb_reads VALUES (?,?,?,?,?,?)", [at.replace(tzinfo=None), "results 2026-12-14", True, 0, 0, "0 games"])
    assert cbb_log.results_due(con, at, MT) is None
    assert cbb_log.results_due(con, datetime(2026, 12, 15, 12, 0, tzinfo=timezone.utc), MT) is None   # 5am MT: not yet


def test_cbb_is_logged_but_never_a_sport_or_lane():
    cfg = config.load_config()
    assert (cfg.get("cbb_log") or {}).get("enabled") is True
    assert "CBB" not in cfg["sports"]               # decision 0066 freeze: no lane, no pick path, no alert reads CBB
    assert "College" not in str(cbb_log.SPORT)
