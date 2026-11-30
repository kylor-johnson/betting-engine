"""Decision 0044 (research 29, Kylor Nov 30: "yes to your version"): tracked lanes with news picks, the research agent's Pass vetoes its
own news number, the $0-staked-lane check, and closing-line value after the price on one scale."""
from __future__ import annotations

from datetime import datetime, timedelta, timezone

import duckdb

from test_news_in_playbook import ADJ, NOW, _game, _pin, _with_file
from test_review18 import _pb_con
from test_tuning_check import _cfg, _con


def _cand(**kw):
    c = {"event_id": "e", "market": "side", "side": "home", "edge": 0.05, "news_edge": 0.0, "check": False}
    c.update(kw)
    return c


def test_paper_lane_keeps_tracked_picks_and_marks_news_picks():
    from engine.picks import playbook as pb
    st = pb.settings(_cfg(), "NFL")
    script_only = _cand(event_id="a", edge=0.06)
    news = _cand(event_id="b", edge=0.035, news_edge=0.02)           # without the news 1.5%: under the 3% bar
    out = {c["event_id"]: c for c in pb.grade_all([script_only, news], st)}
    assert out["a"]["grade"] == "B" and not out["a"].get("news_pick")   # tracked at $0, still issued and graded
    assert out["b"]["grade"] == "B" and out["b"]["news_pick"] and "0044" in out["b"]["note"]
    nba = pb.settings(_cfg(), "NBA")                                    # NBA: no news path
    assert not pb.grade_all([_cand(edge=0.035, news_edge=0.02)], nba)[0].get("news_pick")


def test_one_position_per_game_prefers_the_news_pick_in_a_tracked_lane():
    from engine.picks import playbook as pb
    st = pb.settings(_cfg(), "NFL")
    bigger_script = _cand(market="total", side="over", edge=0.08)
    news = _cand(edge=0.035, news_edge=0.02)
    [kept] = pb.grade_all([bigger_script, news], st)
    assert kept["news_pick"] and kept["market"] == "side"


def test_college_team_totals_tracked_but_news_team_total_staked():
    from engine.picks import playbook as pb
    st = pb.settings(_cfg(), "College")
    tt = _cand(market="team_total", side="home_over", edge=0.05)
    [g] = pb.grade_all([tt], st)
    assert g["grade"] == "B" and not g.get("news_pick")
    assert pb._paper_or_staked(_con(), st, g, 0.5, 12.5, "B pick", 25.0, full_game=True)[1] == 0
    side = _cand(edge=0.05)
    [s] = pb.grade_all([side], st)
    assert not s.get("news_pick")                                    # a staked market needs no news flag
    assert pb._paper_or_staked(_con(), st, s, 0.5, 12.5, "B pick", 25.0, full_game=True)[1] == 12.5


def test_agent_pass_vetoes_its_own_news_entry(tmp_path, monkeypatch):
    from engine.picks import playbook as pb
    from engine.odds import espn
    _with_file(tmp_path, monkeypatch, ADJ)
    key = (espn.norm("USC Trojans at UCLA Bruins"), "spread")
    con = _pb_con()
    _pin(con, [(NOW - timedelta(days=1), 7.0), (NOW, 7.0)])
    g = [_game()]
    pb.apply_news(con, g, "College", NOW, verdicts={key: [("2026-11-26", "Pass")]})
    assert g[0].get("adj_margin", 0.0) == 0.0 and "marked this game Pass" in g[0]["news"][0]
    # a later Bet, an older Pass, or a Pass on the total does not stop it
    for v in ({key: [("2026-11-26", "Pass"), ("2026-11-27", "Bet")]}, {key: [("2026-11-25", "Pass")]},
              {(key[0], "total"): [("2026-11-26", "Pass")]}):
        g = [_game()]
        pb.apply_news(con, g, "College", NOW, verdicts=v)
        assert g[0]["adj_margin"] == 4.0, v


def test_agent_verdicts_read_from_decisions_files(tmp_path):
    from engine.picks import playbook as pb
    from engine.odds import espn
    (tmp_path / "2026-11-28-nba.yaml").write_text(
        'decisions:\n  - game: "Oklahoma City Thunder at Milwaukee Bucks"\n    market: spread\n    side: away\n    status: Pass\n')
    (tmp_path / "2026-11-28-nba-checks.yaml").write_text("checks: []\n")
    v = pb.agent_verdicts("NBA", folder=tmp_path)
    assert v == {(espn.norm("Oklahoma City Thunder at Milwaukee Bucks"), "spread"): [("2026-11-28", "Pass")]}
    okc = {"game": "Oklahoma City Thunder at Milwaukee Bucks", "market": "spread", "added": "2026-11-28 13:00 MT"}
    assert pb.agent_passed(okc, v)


def test_zero_stake_check_flags_staked_lanes_only():
    from engine import checks
    cfg = _cfg()
    con = _con()
    t = datetime(2026, 12, 1, 18, 0)
    ins = "INSERT INTO playbook_picks (pick_key, first_seen_utc, sport, market, dollars, paper_reason) VALUES (?, ?, ?, ?, ?, ?)"
    for i, reason in enumerate(["paper: NFL sides are not staked", "paper: this lane is not staked (decisions 0025, 0044)"]):
        con.execute(ins, [f"n{i}", t + timedelta(hours=i), "NFL", "side", 0.0, reason])
    for i in range(2):                                                # college team totals tracked: expected $0
        con.execute(ins, [f"c{i}", t + timedelta(hours=i), "College", "team_total", 0.0,
                          "paper: College team_totals are tracked, not sent (decision 0044; config playbook.sports.College.paper_markets)"])
    assert checks.zero_stake_lanes(con, cfg) == []
    for i in range(2):                                                # a staked market coming out $0 for another reason: a fault
        con.execute(ins, [f"p{i}", t + timedelta(hours=5 + i), "NBA", "prop", 0.0, "paper: $25 is already on this game"])
    assert checks.zero_stake_lanes(con, cfg) == ["NBA props: last 2 picks $0 (paper: $25 is already on this game)"]
    for i in range(2):
        con.execute("INSERT INTO teaser_tickets (ticket_key, sent_utc, dollars) VALUES (?, ?, 0)", [f"t{i}", t + timedelta(hours=i)])
    assert "NFL teasers: last 2 tickets $0 although teasers are real money" in checks.zero_stake_lanes(con, cfg)
    con.execute("INSERT INTO teaser_tickets (ticket_key, sent_utc, dollars) VALUES ('t9', ?, 50)", [t + timedelta(hours=9)])
    assert not any("teasers" in x for x in checks.zero_stake_lanes(con, cfg))
    # tickets from before the cap fix never count
    con2 = _con()
    for i in range(2):
        con2.execute("INSERT INTO teaser_tickets (ticket_key, sent_utc, dollars) VALUES (?, ?, 0)", [f"t{i}", datetime(2026, 11, 28 + i)])
    assert checks.zero_stake_lanes(con2, cfg) == []


def test_clv_after_price_one_scale():
    from engine.picks import playbook as pb
    assert abs(pb.clv_after_price("side", 0.0, -110) - (0.5 - 110 / 210)) < 1e-9      # no move at -110: -2.4%
    assert abs(pb.clv_after_price("total", 0.03, -110) - (0.53 - 110 / 210)) < 1e-9
    assert pb.clv_after_price("team_total", -0.02, -115) == -0.02                    # stored after the price already
    assert pb.clv_after_price("prop", None, -110) is None
    con = duckdb.connect()
    con.execute(pb.SCHEMA)
    con.execute("INSERT INTO playbook_picks (pick_key, sport, market, price, units) VALUES ('a', 'College', 'side', -110, 0.5), ('b', 'College', 'team_total', -115, 0)")
    con.execute("INSERT INTO playbook_grades (pick_key, clv_chance) VALUES ('a', 0.05), ('b', 0.01)")
    m, n, _ = pb.clv_one_scale(con, "p.sport = ?", ["College"])
    assert n == 2 and abs(m - ((0.55 - 110 / 210) + 0.01) / 2) < 1e-9


def test_lane_change_line_and_cards_say_tracked():
    from engine import lanes
    cfg = _cfg()
    ls = lanes.lanes(cfg)
    assert lanes.lane_state(cfg, ls["nfl_sides_totals"]) == "paper (news picks staked)"
    assert lanes.lane_state(cfg, ls["nba_sides_totals"]) == "paper"
    assert lanes.lane_state(cfg, ls["college_sides_totals"]) == "staked (team totals paper; news picks staked)"
    assert "news picks (B, half a unit; real money)" in lanes.can_produce(cfg, ls["nfl_sides_totals"])
    assert "team totals tracked, not sent" in lanes.can_produce(cfg, ls["college_sides_totals"])
    assert "news picks" not in lanes.can_produce(cfg, ls["nba_sides_totals"])


def test_t1_college_team_totals_level_corrected():
    from engine.picks import paper_lanes as pl
    kick = datetime(2026, 12, 5, 20)
    # script 31.5 against a market of 26: 5.5 points high. A level of -4.5 (the script ran that high this season) leaves 1: no pick at 0.4.
    cands = [("e1", "A at B", "home_over", 26.0, -115, 31.5, 26.0, kick), ("e1", "A at B", "home_under", 26.0, -115, 31.5, 26.0, kick)]
    assert pl.t1_picks(cands, -4.5, 0.4, 6.0, 0.03) == []
    over = pl.t1_picks(cands, 0.0, 0.4, 6.0, 0.03)                    # no level: 2.2 points over the market at -115
    assert [p["side"] for p in over] == ["home_over"] and over[0]["key"] == "T1|College|e1|team_total|Game|home|over"
    assert pl.t1_picks(cands, 1.0, 0.4, 6.0, 0.03) == []              # corrected 6.5 from the market: past CHECK, held
    assert pl.clv_of({**over[0], "kick_utc": kick}, (26.0, -110, -110), {}) < 0      # graded on the college spread of points (11.0)


def test_t1_level_uses_games_already_played_only():
    from engine.picks import paper_lanes as pl
    from engine.picks import playbook as pb
    con = duckdb.connect()
    con.execute(pb.SCHEMA)
    now = datetime(2026, 11, 30, 18, tzinfo=timezone.utc)
    ins = ("INSERT INTO playbook_candidates (cand_key, sport, event_id, market, side, kickoff_utc, last_own_value, last_market_value, last_seen_utc) "
           "VALUES (?, 'College', ?, 'team_total', ?, ?, ?, ?, ?)")
    con.execute(ins, ["a", "g1", "home_over", datetime(2026, 11, 28), 30.0, 28.0, datetime(2026, 11, 28)])
    con.execute(ins, ["b", "g1", "home_under", datetime(2026, 11, 28), 30.0, 28.0, datetime(2026, 11, 28)])   # same team-game: once
    con.execute(ins, ["c", "g1", "away_over", datetime(2026, 11, 28), 20.0, 21.0, datetime(2026, 11, 28)])
    con.execute(ins, ["d", "g2", "home_over", datetime(2026, 12, 5), 40.0, 10.0, datetime(2026, 11, 30)])     # not played yet
    level, n = pl.t1_level(con, now)
    assert n == 2 and abs(level - (-2.0 + 1.0) / 2) < 1e-9
