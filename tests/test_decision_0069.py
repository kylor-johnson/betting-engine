"""Decision 0069 (elite plan item 1): grading on Pinnacle's closing PRICE as well as its line, moved prop closes carried, teaser legs read
at the bet-time line against the closing line (Kylor's note 4), the results check, drawdown and the pre-registered gates."""
from __future__ import annotations

from datetime import datetime, timedelta

import duckdb
import pytest

from engine import stale
from engine.odds import snapshots as snap
from engine.picks import closing, playbook, teasers
from engine.picks.pricing import Landing, bell_rows
from engine.reports import gates, move_test

SPREAD = Landing(bell_rows("spread", 13.0, -25, 25), "spread", window=0.25, min_n=100)
TOTAL = Landing(bell_rows("total", 10.0, 30, 70), "total", window=0.25, min_n=100)


# ------------------------------------------------------------------------------------------------ 1a: the priced close

def test_no_vig_first():
    assert closing.no_vig_first(-110, -110) == pytest.approx(0.5)
    assert closing.no_vig_first(-125, 105) == pytest.approx(0.5325, abs=1e-3)
    assert closing.no_vig_first(None, -110) is None


def test_at_the_closing_line_the_chance_is_the_no_vig_chance():
    for nv in (0.45, 0.5, 0.56):
        assert closing.chance_at(TOTAL, "total", 47.5, nv, 47.5, "over") == pytest.approx(nv, abs=0.01)
        assert closing.chance_at(SPREAD, "spread", -3.5, nv, -3.5, "home") == pytest.approx(nv, abs=0.01)


def test_a_bet_into_a_minus_125_close_grades_higher_than_into_minus_110():
    """Same line, same -110 price: a close of -125 on our side means Pinnacle made our side 53.3%, not 50%. Before decision 0069 both
    graded the same (the close was read as a coin flip at its line)."""
    flat = closing.clv_priced(SPREAD, "spread", -3.5, closing.no_vig_first(-110, -110), -3.5, "home", -110)
    juiced = closing.clv_priced(SPREAD, "spread", -3.5, closing.no_vig_first(-125, 105), -3.5, "home", -110)
    against = closing.clv_priced(SPREAD, "spread", -3.5, closing.no_vig_first(105, -125), -3.5, "home", -110)
    assert flat == pytest.approx(0.5 - 110 / 210, abs=0.002)                      # -2.4%: the price's cost, nothing else
    assert juiced - flat == pytest.approx(0.0325, abs=0.005)
    assert flat - against == pytest.approx(0.0325, abs=0.005)


def test_a_moved_line_is_read_off_the_table():
    """Over 46.5 when the close is 47.5 at even money: the over at the lower number is worth more than 50%; the under less."""
    over = closing.chance_at(TOTAL, "total", 47.5, 0.5, 46.5, "over")
    under = closing.chance_at(TOTAL, "total", 47.5, 0.5, 46.5, "under")
    assert over > 0.52 and under < 0.48


def test_side_total_close_reads_the_closing_price(monkeypatch):
    monkeypatch.setattr(stale, "landings", lambda sport, cfg: (SPREAD, TOTAL))
    con = duckdb.connect()
    con.execute(snap.SCHEMA)
    kick = datetime(2026, 12, 20, 18)
    con.execute("INSERT INTO line_snapshots (ts_utc, source, event_id, home_spread, home_spread_price, away_spread_price, total, over_price, "
                "under_price) VALUES (?, ?, 'e1', -3.5, -125, 105, 47.5, -110, -110)", [kick - timedelta(minutes=5), snap.SHARP])
    cfg = {"margin_sd": {"NBA": {"spread": 13.0, "total": 10.0}}}
    close, _, _, priced = playbook.side_total_close(con, cfg, "NBA", "e1", "spread", "home", -3.5, -110, kick)
    assert close == -3.5 and priced == pytest.approx(0.5325 - 110 / 210, abs=0.005)
    close, _, _, priced = playbook.side_total_close(con, cfg, "NBA", "e1", "total", "under", 47.5, -110, kick)
    assert close == 47.5 and priced == pytest.approx(0.5 - 110 / 210, abs=0.005)


def test_clv_after_price_prefers_the_priced_value():
    assert playbook.clv_after_price("side", 0.55, -110, 0.0123) == 0.0123
    assert playbook.clv_after_price("side", 0.05, -110, None) == pytest.approx(0.55 - 110 / 210, abs=1e-4)   # sides store chance - 0.5


# ------------------------------------------------------------------------------------------------ 1b: props whose line moved

def _props_con(rows):
    from engine.models import props
    con = duckdb.connect()
    con.execute(props.SCHEMA)
    for i, (line, outcome) in enumerate(rows):
        con.execute("INSERT INTO prop_evals (ts_utc, start_utc, player_id, stat, line, outcome, sport) VALUES (?, ?, ?, 'passing_yards', ?, ?, 'NFL')",
                    [datetime(2025, 9, 1), f"s{i}", f"p{i}", line, outcome])
    return con


def test_a_prop_close_with_few_games_near_it_uses_the_scaled_table():
    closing._PROP_ROWS.clear(), closing._PROP_LANDS.clear()
    # 90 passing-yards games with lines 180-300 that land around their line: too few near any one line, enough to scale
    rows = [(180 + (i % 13) * 10, 180 + (i % 13) * 10 + ((i * 37) % 81) - 40) for i in range(90)]
    con = _props_con(rows)
    land = closing.prop_landing(con, "NFL", "passing_yards", 240.5)
    assert land is not None
    # the over at 230.5 when Pinnacle closed 240.5 at even money is worth more than half; the under at 250.5 too
    assert closing.prop_moved_chance(con, "NFL", "passing_yards", 240.5, 0.5, 230.5, "over") > 0.55
    assert closing.prop_moved_chance(con, "NFL", "passing_yards", 240.5, 0.5, 250.5, "under") > 0.55
    # an over that the close moved AWAY from (we hold over 250.5, it closed 240.5) is worth less than half: the Allen/Smith case
    assert closing.prop_moved_chance(con, "NFL", "passing_yards", 240.5, 0.5, 250.5, "over") < 0.45
    closing._PROP_ROWS.clear(), closing._PROP_LANDS.clear()


def test_too_few_prop_games_gives_no_chance_rather_than_a_guess():
    closing._PROP_ROWS.clear(), closing._PROP_LANDS.clear()
    con = _props_con([(240.5, 250.0)] * 10)
    assert closing.prop_moved_chance(con, "NFL", "passing_yards", 240.5, 0.5, 230.5, "over") is None
    closing._PROP_ROWS.clear(), closing._PROP_LANDS.clear()


# ------------------------------------------------------------------------------------------------ 1c: teaser legs at the bet-time line

def test_teaser_leg_clv_sign():
    """Kylor's note 4. Away +2.5 at send, teased to +8.5. A close of away +1.5 (home -1.5) means he holds a better number than the
    history's leg would have: positive leg CLV. A close of away +3.5 (home -3.5): worse, negative."""
    e_bet, e_close = closing.teaser_leg_expectations(SPREAD, -1.5, 0.5, "away", 2.5)
    assert e_bet > e_close
    e_bet, e_close = closing.teaser_leg_expectations(SPREAD, -3.5, 0.5, "away", 2.5)
    assert e_bet < e_close
    e_bet, e_close = closing.teaser_leg_expectations(SPREAD, 2.5, 0.5, "home", 2.5)       # home +2.5, closed +2.5: the same leg
    assert e_bet == pytest.approx(e_close)


def _chk(n, clv_each, e_bet=0.76):
    xs = [clv_each + (0.004 if i % 2 else -0.004) for i in range(n)]
    m = sum(xs) / n
    sd = (sum((x - m) ** 2 for x in xs) / (n - 1)) ** 0.5
    return {"n": n, "w": 0, "n_exp": n, "e_bet": e_bet, "e_bet_luck": 0.02, "e_close": e_bet - m, "e_close_luck": 0.02,
            "leg_clv": m, "leg_clv_luck": 2 * sd / n ** 0.5, "left_range": 0}


def test_bet_time_review_fires_on_30_legs_two_points_worse():
    st = teasers.settings({})
    out = teasers.bet_time_review(_chk(30, -0.02), st)
    assert len(out) == 1 and out[0][0] == "review|NFL|teaser-bet-time|30" and "REVIEW (not a bet)" in out[0][1]
    assert teasers.bet_time_review(_chk(29, -0.02), st) == []                  # under 30 legs
    assert teasers.bet_time_review(_chk(30, -0.005), st) == []                 # beyond luck but not a full point worse
    assert teasers.bet_time_review(_chk(30, 0.01), st) == []                   # better than the close
    assert teasers.bet_time_review(_chk(30, 0.0, e_bet=0.70), st) == []        # an absolute E_bet is never judged (the table runs low)


def test_expect_legs_fills_e_bet_and_e_close(monkeypatch):
    monkeypatch.setattr(stale, "landings", lambda sport, cfg: (SPREAD, TOTAL))
    con = duckdb.connect()
    con.execute(snap.SCHEMA)
    con.execute(teasers.SCHEMA)
    kick = datetime(2026, 12, 20, 18)
    for key, side, line, close in (("a|away", "away", 2.5, -1.5), ("b|away", "away", 2.5, -3.5)):
        eid = key[0]
        con.execute("INSERT INTO teaser_legs (leg_key, first_seen_utc, event_id, side, line, kickoff_utc) VALUES (?, ?, ?, ?, ?, ?)",
                    [key, kick - timedelta(days=3), eid, side, line, kick])
        con.execute("INSERT INTO line_snapshots (ts_utc, source, event_id, home_spread, home_spread_price, away_spread_price) VALUES (?, ?, ?, ?, -110, -110)",
                    [kick - timedelta(minutes=5), snap.SHARP, eid, close])
        c, nv = teasers._close(con, eid, kick)
        con.execute("INSERT INTO teaser_grades (leg_key, result, pinnacle_close, close_nv_home) VALUES (?, 'W', ?, ?)", [key, c, nv])
    assert teasers.expect_legs(con, {}) == 2
    assert teasers.expect_legs(con, {}) == 0                                   # only empty values are filled
    got = dict(con.execute("SELECT leg_key, e_bet - e_close FROM teaser_grades").fetchall())
    assert got["a|away"] > 0 > got["b|away"]
    chk = teasers.leg_check(con, {})
    assert chk["n_exp"] == 2 and chk["left_range"] == 1                         # +3.5 closed outside +1.5 to +2.5


# ------------------------------------------------------------------------------------------------ 1d: results check, drawdown, gates

def _graded(rows):
    con = duckdb.connect()
    con.execute(playbook.SCHEMA)
    t = datetime(2026, 12, 18, 18)
    for i, (res, priced) in enumerate(rows):
        con.execute("INSERT INTO playbook_picks (pick_key, first_seen_utc, sport, market, side, price, units, kickoff_utc) "
                    "VALUES (?, ?, 'NBA', 'side', 'home', -110, 1, ?)", [f"k{i}", t, t + timedelta(hours=i)])
        prof = {"W": 0.909, "L": -1.0, "P": 0.0}[res]
        con.execute("INSERT INTO playbook_grades (pick_key, result, profit_units, clv_chance, clv_priced) VALUES (?, ?, ?, 0.5, ?)",
                    [f"k{i}", res, prof, priced])
    return con


def test_results_check_matches_the_close_and_vetoes_a_collapse():
    fair = 0.5 - 110 / 210                       # every pick at exactly the close's 50%: expected wins = n / 2
    con = _graded([("W" if i % 2 else "L", fair) for i in range(40)])
    rc = playbook.results_check(con)
    assert rc["n"] == 40 and rc["won"] == 20 and rc["exp_wins"] == pytest.approx(20, abs=0.01)
    assert rc["wins_luck"] == pytest.approx(2 * (40 * 0.25) ** 0.5, abs=0.01)
    assert playbook.results_ok(rc) is True
    con = _graded([("W" if i < 5 else "L", fair) for i in range(40)])          # 5 of 40 when the close expected 20
    assert playbook.results_ok(playbook.results_check(con)) is False
    assert playbook.results_ok(playbook.results_check(_graded([]))) is None


def test_drawdown_from_the_peak():
    con = _graded([("W", None), ("W", None), ("L", None), ("L", None), ("L", None), ("W", None)])
    worst, now = playbook.drawdown(con)
    assert worst == pytest.approx(3.0) and now == pytest.approx(3.0 - 0.909, abs=0.01)


def test_gates():
    assert gates.money_gate(0.012, 100, 0.007, 100, 0.01)[0] == "pass"
    assert gates.money_gate(0.012, 100, 0.013, 100, 0.01)[0] == "fail"         # low end below 0
    assert gates.money_gate(0.008, 100, 0.005, 100, 0.01)[0] == "fail"         # below the +1.0% floor
    assert gates.money_gate(0.05, 60, 0.01, 100, 0.01)[0] == "open"            # sample not reached
    moves = [("NBA", "side", 120, 0.25, 0.1, ""), ("NBA", "total", 130, 0.22, 0.2, "")]
    assert gates.move_gate(moves, "NBA", ("side",))[0] == "pass"
    assert gates.move_gate(moves, "NBA", ("side", "total"))[0] == "fail"       # total's low end 0.02 < 0.05
    assert gates.move_gate(moves, "NBA", ("side", "team_total"))[0] == "open"
    assert gates.scoring_gate(96, 100)[0] == "pass" and gates.scoring_gate(90, 100)[0] == "fail"
    assert "none judged yet" in gates.summary([("money", gates.money_gate(None, 0, None, 100, 0.01))])


def test_move_test_since_counts_only_fresh_games():
    con = duckdb.connect()
    con.execute(playbook.SCHEMA)
    con.execute(snap.SCHEMA)
    for i, seen in enumerate((datetime(2026, 12, 10), datetime(2026, 12, 20))):
        kick = seen + timedelta(days=1)
        con.execute("INSERT INTO playbook_candidates (cand_key, first_seen_utc, sport, event_id, market, side, own_value, market_value, kickoff_utc, game) "
                    "VALUES (?, ?, 'NBA', ?, 'total', 'over', 221, 220, ?, 'A at B')", [f"c{i}", seen, f"e{i}", kick])
        con.execute("INSERT INTO line_snapshots (ts_utc, source, event_id, total) VALUES (?, 'pinnacle', ?, 220.5)", [kick - timedelta(hours=1), f"e{i}"])
    assert len(move_test.full_game(con)[("NBA", "total")]) == 2
    assert len(move_test.full_game(con, gates.BARS_FROM)[("NBA", "total")]) == 1


def test_backfill_never_changes_an_existing_value(monkeypatch):
    """Kylor, Dec 16: purely additive. A prop whose Pinnacle line moved keeps clv_chance empty (its old meaning: no chance at a moved
    line); the carried value goes to the new clv_priced column only. A value already in clv_chance is never rewritten."""
    from engine.models import props
    monkeypatch.setattr(closing, "prop_moved_chance", lambda *a, **k: 0.40)
    con = duckdb.connect()
    con.execute(playbook.SCHEMA)
    con.execute(props.SCHEMA)
    kick = datetime(2026, 12, 14, 18)
    for key, line, close, cc in (("prop|p1|passing_yards|over|244.5|e1", 244.5, 215.5, None), ("prop|p2|receptions|under|4.5|e1", 4.5, 4.5, -0.0217)):
        pid = key.split("|")[1]
        con.execute("INSERT INTO playbook_picks (pick_key, sport, event_id, game, market, side, line, price, units, kickoff_utc) "
                    "VALUES (?, 'NFL', 'e1', 'A at B', 'prop', 'over', ?, -110, 0.5, ?)", [key, line, kick])
        con.execute("INSERT INTO playbook_grades (pick_key, result, profit_units, pinnacle_close, clv_chance) VALUES (?, 'L', -0.5, ?, ?)",
                    [key, close, cc])
        con.execute("INSERT INTO prop_evals (ts_utc, start_utc, away, home, player_id, stat, line, market_p_over, sport) "
                    "VALUES (?, ?, 'A', 'B', ?, ?, ?, 0.5, 'NFL')", [kick - timedelta(hours=1), kick.isoformat() + "Z", pid, key.split("|")[2], close])
    before = dict(con.execute("SELECT pick_key, clv_chance FROM playbook_grades").fetchall())
    playbook.reprice_grades(con, {})
    after = dict(con.execute("SELECT pick_key, clv_chance FROM playbook_grades").fetchall())
    assert after == before
    priced = dict(con.execute("SELECT pick_key, clv_priced FROM playbook_grades").fetchall())
    assert priced["prop|p1|passing_yards|over|244.5|e1"] == pytest.approx(0.40 - 110 / 210, abs=1e-3)
    assert priced["prop|p2|receptions|under|4.5|e1"] == -0.0217
