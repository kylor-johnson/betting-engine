"""Decision 0047 (research 32, Kylor Nov 30: "build the F1 fix and the other three"): teaser legs split by kind at $0, results by pick
timing on the tracker, the charter's lane-hold rule, and no stale one-unit-a-game wording."""
from __future__ import annotations

from datetime import datetime, timedelta
from pathlib import Path

import duckdb

ROOT = Path(__file__).resolve().parents[1]


def _teaser_con(legs):
    from engine.picks import teasers
    con = duckdb.connect()
    con.execute(teasers.SCHEMA)
    t = datetime(2026, 11, 22, 12)
    for i, (eid, line, res) in enumerate(legs):
        con.execute("INSERT INTO teaser_legs (leg_key, first_seen_utc, event_id, line, nfl_week) VALUES (?, ?, ?, ?, 'w1')",
                    [f"k{i}", t + timedelta(minutes=i), eid, line])
        if res:
            con.execute("INSERT INTO teaser_grades (leg_key, result) VALUES (?, ?)", [f"k{i}", res])
    return con


def test_teaser_legs_split_by_kind_and_underdog_only_tickets():
    from engine.picks import teasers
    st = teasers.settings({})
    con = _teaser_con([("a", 2.5, "W"), ("b", -7.5, "L"), ("c", 1.5, "W"), ("d", -8.5, "W"), ("e", 2.0, "L")])
    k = teasers.by_kind(con, st)
    assert (k["underdog"]["w"], k["underdog"]["l"]) == (2, 1)
    assert (k["favorite"]["w"], k["favorite"]["l"]) == (1, 1)
    assert k["underdog"]["luck"] == "too few to tell"
    # underdog legs paired in first-seen order: a+c (W, W) = 1 ticket won; e waits for a partner
    assert k["underdog_tickets"] == {"w": 1, "l": 0, "units": round(100 / 110, 2)}
    text = teasers.by_kind_text(k, teasers.breakeven(st["price"]))
    assert "Underdog legs 2-1" in text and "favorite legs 1-1" in text and "$0 comparison" in text


def test_luck_range_from_ten_legs():
    from engine.picks import teasers
    assert teasers.luck(8, 10) == "55%-100%"
    assert teasers.luck(3, 9) == "too few to tell"


def test_tracker_timing_buckets_sent_and_tracked():
    from engine.bets import tracker
    from engine.picks import playbook as pb
    con = duckdb.connect()
    con.execute(pb.SCHEMA)
    kick = datetime(2026, 12, 5, 18)
    rows = [("a", 2, 0.5, 0.05), ("b", 2, 0.0, 0.02), ("c", 100, 0.5, 0.06)]        # (key, hours before, units, clv chance)
    for key, h, u, cc in rows:
        con.execute("INSERT INTO playbook_picks (pick_key, first_seen_utc, kickoff_utc, sport, market, price, units) VALUES (?, ?, ?, 'College', 'side', -110, ?)",
                    [key, kick - timedelta(hours=h), kick, u])
        con.execute("INSERT INTO playbook_grades (pick_key, clv_chance) VALUES (?, ?)", [key, cc])
    out = tracker.timing_lines(con, datetime(2026, 11, 23))
    assert out[0] == "## Closing-line value by how early the pick was issued"
    under6 = next(r for r in out if r.startswith("| under 6 hours"))
    assert f"{100 * pb.clv_after_price('side', 0.05, -110):+.1f}% on 1" in under6.split("|")[2]      # sent
    assert f"{100 * pb.clv_after_price('side', 0.02, -110):+.1f}% on 1" in under6.split("|")[3]      # tracked
    assert "on 1" in next(r for r in out if r.startswith("| 3+ days")).split("|")[2]
    assert tracker.timing_lines(duckdb.connect(), datetime(2026, 11, 23)) == []


def test_charter_holds_lane_states_and_no_stale_cap_wording():
    charter = (ROOT / "CHARTER.md").read_text()
    assert "A lane's state changes only on a fixed review date" in charter and "0047" in charter   # reworded by decision 0074
    assert "At most 1 unit on any one game" not in charter
    assert "one-unit-a-game cap, the weekly cap" not in (ROOT / "src/engine/bets/tracker.py").read_text()
    assert 'f"At most one unit a game across' not in (ROOT / "src/engine/picks/playbook.py").read_text()
