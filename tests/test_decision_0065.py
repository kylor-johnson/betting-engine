"""Decision 0065: Wagerhouse's straight NFL player props are logged on every read (logged only, never drive a pick)."""
from __future__ import annotations

from datetime import datetime, timezone

from engine.odds import derivatives
from engine.odds.espn import SourceError

ROW = {"Team1ID": "Trevor Lawrence ", "Team2ID": "Passing Yards", "TotalPoints": 221.5, "TtlPtsAdj1": -115, "TtlPtsAdj2": -115,
       "GameDateTime": "2026-12-14 20:15:01.000", "SportSubType": "NFLPLRPROPS"}


class FakeWH:
    def __init__(self, rows=None, fail=False):
        self.rows, self.fail, self.subs = rows or [], fail, []

    def prop_lines(self, sub):
        self.subs.append(sub)
        if self.fail:
            raise SourceError("down")
        return self.rows


def test_prop_rows_read_like_pinnacle_descriptions_with_utc_start():
    rows = derivatives.wagerhouse_prop_rows(FakeWH([ROW, {**ROW, "TotalPoints": None}]))
    assert rows == [("NFL", "", "", "2026-12-15T01:15:01+00:00", "prop", "Game", "Trevor Lawrence Total Passing Yards", 221.5, -115.0, -115.0)]


def test_collect_logs_props_for_nfl_and_reports_a_failure(monkeypatch):
    monkeypatch.setattr(derivatives, "wagerhouse_rows", lambda wh, s: [])
    monkeypatch.setattr(derivatives, "pinnacle_rows", lambda s: [])
    now = datetime(2026, 12, 14, 20, tzinfo=timezone.utc)
    wh = FakeWH([ROW])
    out, problems = derivatives.collect(wh, ["NFL", "NBA"], now)
    assert wh.subs == ["NFLPLRPROPS"] and len(out) == 1 and out[0][1] == "Wagerhouse" and out[0][8] == "Trevor Lawrence Total Passing Yards"
    out, problems = derivatives.collect(FakeWH(fail=True), ["NFL"], now)
    assert out == [] and problems == ["Wagerhouse NFL player-prop read: down"]
    wh = FakeWH([ROW])
    derivatives.collect(wh, ["NBA"], now)
    assert wh.subs == []                               # NFL props only
