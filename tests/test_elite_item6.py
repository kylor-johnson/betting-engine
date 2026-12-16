"""Elite plan item 6 (decision 0073): quarter Kelly, caps and the hard stop, in shadow only."""
from __future__ import annotations

from datetime import date, datetime, timedelta

import duckdb


def _b(units, events, day=date(2027, 1, 3), week="2027-W01", cause=None):
    return {"units": units, "events": events, "day": day, "week": week, "cause": cause}


def test_quarter_kelly_and_grade_caps():
    from engine.picks import staking as s
    assert s.kelly_units(0.024, -110, "A") == 0.5            # full Kelly ~5.0%, a quarter of 50 units = 0.63, rounded down
    assert s.kelly_units(0.0, -110, "A") == 0.0 and s.kelly_units(-0.01, -110, "A") == 0.0 and s.kelly_units(None, -110, "A") == 0.0
    assert s.kelly_units(0.20, -110, "A") == 1.0 and s.kelly_units(0.20, -110, "B") == 0.5      # never above today's sizes
    assert s.kelly_units(0.005, -110, "A") == 0.0                                                # under a half unit is $0


def test_game_day_week_caps():
    from engine.picks import staking as s
    d, w = date(2027, 1, 3), "2027-W01"
    assert s.apply_caps(1.0, ["g1"], d, w, None, [_b(1.0, ["g1", "g2"])]) == (0.0, "game cap 1 unit")   # a teaser leg counts on its game
    assert s.apply_caps(1.0, ["g9"], d, w, None, [_b(1.0, [f"x{i}"]) for i in range(3)])[0] == 0.0      # 3 units already that day
    assert s.apply_caps(1.0, ["g9"], d, w, None, [_b(1.0, [f"x{i}"]) for i in range(2)]) == (1.0, "")
    week = [_b(1.0, [f"y{i}"], day=d - timedelta(days=i % 3)) for i in range(7)] + [_b(0.5, ["z"], day=date(2027, 1, 7))]
    u, why = s.apply_caps(1.0, ["g9"], date(2027, 1, 8), w, None, week)
    assert u == 0.5 and "week cap" in why


def test_shared_cause_is_one_exposure_at_half_size():
    from engine.picks import staking as s
    d, w = date(2027, 1, 3), "2027-W01"
    u, why = s.apply_caps(1.0, ["g2"], d, w, "news|k", [_b(0.5, ["g1"], cause="news|k")])
    assert u == 0.5 and why == "second bet on the same cause: half size"
    u, why = s.apply_caps(1.0, ["g2"], d, w, "news|k", [_b(1.0, ["g1"], cause="news|k")])
    assert u == 0.0 and "shared-cause" in why


def test_lane_pause():
    from engine.picks import staking as s
    assert s.paused([-1.0] * 5) and not s.paused([-1.0] * 4 + [0.9])
    assert not s.paused([0.0] * 50 + [-1.0] * 10)                  # only the first 50 count


def test_teasers_under_the_hard_stop_simulated():
    from engine.picks import staking as s
    # decision 0062's pessimistic leg rate (75.1%) at 1 unit a ticket, 20,000 seasons: the hard stop trips at most 2% of the time
    for n in (12, 30):
        assert s.simulate_hard_stop(0.751, n) <= 0.02
    assert s.simulate_hard_stop(0.60, 30) > 0.2                    # a losing leg rate does trip it


def _db():
    from engine.picks import playbook as pb, teasers
    con = duckdb.connect()
    con.execute(pb.SCHEMA)
    con.execute(teasers.SCHEMA)
    return con


def test_shadow_logs_once_and_never_touches_live_rows():
    from engine.picks import staking as s
    from engine import config
    con = _db()
    t = s.SINCE + timedelta(hours=10)
    con.execute("INSERT INTO teaser_legs VALUES ('la', ?, 'g1', 'A at B', 'home', 'B', 1.5, 7.5, 44, ?, 'w', 'v'), "
                "('lb', ?, 'g2', 'C at D', 'home', 'D', 2.5, 8.5, 41, ?, 'w', 'v')", [t, t + timedelta(days=2)] * 2)
    con.execute("INSERT INTO teaser_tickets VALUES ('la+lb', ?, 'la', 'lb', 1.0, 50, -110, 'x')", [t])
    con.execute("INSERT INTO playbook_picks (pick_key, first_seen_utc, sport, event_id, game, market, side, pick, line, price, grade, edge, "
                "units, dollars, kickoff_utc, why) VALUES ('p1', ?, 'NFL', 'g1', 'A at B', 'side', 'home', 'B +3', 3, -110, 'A', 0.05, 0, 0, ?, 'w')",
                [t + timedelta(minutes=5), t + timedelta(days=2)])
    before = (con.execute("SELECT * FROM playbook_picks").fetchall(), con.execute("SELECT * FROM teaser_tickets").fetchall())
    cfg = config.load_config()
    s.shadow(con, cfg, t + timedelta(hours=1))
    s.shadow(con, cfg, t + timedelta(hours=2))
    assert (con.execute("SELECT * FROM playbook_picks").fetchall(), con.execute("SELECT * FROM teaser_tickets").fetchall()) == before
    rows = dict((k, (u, r, lu)) for k, u, r, lu in con.execute("SELECT key, units, reason, live_units FROM shadow_stakes").fetchall())
    assert len(rows) == 2
    assert rows["la+lb"] == (1.0, "decision 0062 ticket size", 1.0)
    assert rows["p1"][0] == 0.0 and rows["p1"][2] == 0.0          # no closes in the lane yet: no low end, $0


def test_hard_stop_zeroes_every_shadow_stake():
    from engine.picks import staking as s
    from engine import config
    con = _db()
    t = s.SINCE + timedelta(days=1)
    for i in range(10):            # ten losing 1-unit tickets since the start: real money down 10
        con.execute("INSERT INTO teaser_legs VALUES (?, ?, ?, 'A at B', 'home', 'B', 1.5, 7.5, 44, ?, 'w', 'v'), "
                    "(?, ?, ?, 'C at D', 'home', 'D', 2.5, 8.5, 41, ?, 'w', 'v')",
                    [f"a{i}", t, f"ga{i}", t, f"b{i}", t, f"gb{i}", t])
        con.execute("INSERT INTO teaser_tickets VALUES (?, ?, ?, ?, 1.0, 50, -110, 'x')", [f"a{i}+b{i}", t, f"a{i}", f"b{i}"])
        con.execute("INSERT INTO teaser_grades (leg_key, result) VALUES (?, 'L'), (?, 'W')", [f"a{i}", f"b{i}"])
    assert s.real_units(con) == -10.0
    con.execute("INSERT INTO teaser_legs VALUES ('na', ?, 'n1', 'E at F', 'home', 'F', 1.5, 7.5, 44, ?, 'w', 'v'), "
                "('nb', ?, 'n2', 'G at H', 'home', 'H', 2.5, 8.5, 41, ?, 'w', 'v')", [t, t + timedelta(days=3)] * 2)
    con.execute("INSERT INTO teaser_tickets VALUES ('na+nb', ?, 'na', 'nb', 1.0, 50, -110, 'x')", [t + timedelta(days=2)])
    s.shadow(con, config.load_config(), t + timedelta(days=2))
    u, why = con.execute("SELECT units, reason FROM shadow_stakes WHERE key = 'na+nb'").fetchone()
    assert u == 0.0 and why.startswith("hard stop")
