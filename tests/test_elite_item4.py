"""Elite plan item 4 (decision 0072): the news desk diagnosis. News-led picks are recorded whatever `news_picks` says, old ones are filled
from their messages without touching any other stored value, and a news post filed under a teammate no longer becomes his signal."""
from __future__ import annotations

from datetime import datetime, timezone

import duckdb


def _cand(**kw):
    c = {"event_id": "e", "market": "side", "side": "home", "edge": 0.05, "news_edge": 0.0, "check": False}
    c.update(kw)
    return c


def test_news_led_is_recorded_with_news_picks_off():
    from engine.picks import playbook as pb
    from engine import config
    st = pb.settings(config.load_config(), "NFL")
    assert not st.get("news_picks")                       # today's NFL setting (decision 0054)
    out = {c["event_id"]: c for c in pb.grade_all([_cand(event_id="a", edge=0.06), _cand(event_id="b", edge=0.035, news_edge=0.02)], st)}
    assert out["b"]["news_led"] and not out["b"].get("news_pick")      # marked, never staked: staking is unchanged
    assert not out["a"]["news_led"]


def test_news_edge_from_message():
    from engine.picks import playbook as pb
    msg = "Edge +5.7%: -0.7% from the price alone (...), +6.4% from our handicap (of which +13.4% is unpriced news)."
    assert abs(pb.news_edge_from_text(msg) - 0.134) < 1e-9
    assert pb.news_edge_from_text("Edge +3.0%: no news") is None


def test_backfill_fills_news_columns_and_changes_nothing_else():
    from engine.picks import playbook as pb
    con = duckdb.connect()
    con.execute(pb.SCHEMA)
    con.execute(pb.ALERTS_SCHEMA)
    con.execute("INSERT INTO playbook_picks (pick_key, first_seen_utc, sport, event_id, game, market, side, pick, line, price, grade, edge, "
                "units, dollars, why) VALUES ('k1', '2026-12-09 22:02', 'NFL', 'e1', 'A at B', 'side', 'away', 'A -3', -3, 100, 'B', 0.057, "
                "0, 0, 'w'), ('k2', '2026-12-10', 'NFL', 'e2', 'C at D', 'side', 'home', 'D +3', 3, -110, 'B', 0.05, 0, 0, 'w')")
    con.execute("INSERT INTO alerts_sent VALUES ('playbook|k1', '2026-12-09 22:02', 'paper', 'Edge +5.7% (of which +13.4% is unpriced news).', "
                "false), ('playbook|k2', '2026-12-10', 'paper', 'Edge +5.0% from our handicap.', false)")
    before = con.execute("SELECT * EXCLUDE (news_edge, news_led, slot) FROM playbook_picks ORDER BY pick_key").fetchall()
    pb._backfill(con)
    pb._backfill(con)                                                    # twice: fills empty cells only
    assert con.execute("SELECT * EXCLUDE (news_edge, news_led, slot) FROM playbook_picks ORDER BY pick_key").fetchall() == before
    got = dict((k, (ne, led)) for k, ne, led in con.execute("SELECT pick_key, news_edge, news_led FROM playbook_picks").fetchall())
    assert abs(got["k1"][0] - 0.134) < 1e-9 and got["k1"][1] is True
    assert got["k2"] == (None, None)


def test_post_filed_under_a_teammate_is_not_his_signal():
    from engine.picks.player_news import names_player, Post
    assert not names_player("Malik Willis", "Kyle McCord will start for the Dolphins in Week 14.")       # Dec 12: read as Willis playing
    assert not names_player("Bobby Portis", "The Heat will start Davion Mitchell, Klay Thompson, Pelle Larsson, Giannis Antetokounmpo.")
    assert names_player("Tarik Biberovic", "Tarik Biberović (heel) is out for Tuesday’s game.")          # accents ignored
    assert names_player("Yanic Konan Niederhäuser", "Yanic Konan Niederhäuder (toe) is questionable.")    # misspelt surname, first name
    assert names_player("Kenneth Walker III", "Walker (ankle) will play Sunday.")                        # suffix dropped
    assert names_player("", "Anything")
    p = Post(url="u", sport="NFL", player="Malik Willis", team="MIA", position="QB", posted=datetime(2026, 12, 12, tzinfo=timezone.utc),
             headline="Kyle McCord will start for the Dolphins in Week 14.", source="", source_url="")
    assert p.signal is None


def test_latest_signals_skips_a_misfiled_stored_row():
    from engine.picks import player_news as pn
    con = duckdb.connect()
    con.execute(pn.SCHEMA)
    now = datetime(2026, 12, 12, 22, tzinfo=timezone.utc)
    for url, player, head in (("u1", "Malik Willis", "Kyle McCord will start for the Dolphins in Week 14."),
                              ("u2", "Tua Tagovailoa", "Tua Tagovailoa will play Sunday.")):
        con.execute("INSERT INTO player_news (url, sport, player, posted_utc, headline, signal) VALUES (?, 'NFL', ?, ?, ?, 'playing')",
                    [url, player, datetime(2026, 12, 12, 21), head])
    got = pn.latest_signals(con, "NFL", now)
    assert "malik willis" not in {k.lower() for k in got} and len(got) == 1


def test_scorecard_news_line():
    from engine.picks import playbook as pb
    from engine.reports import scorecard
    con = duckdb.connect()
    con.execute(pb.SCHEMA)
    con.execute("INSERT INTO playbook_picks (pick_key, first_seen_utc, sport, event_id, game, market, side, pick, line, price, grade, edge, "
                "units, dollars, why, news_edge, news_led) VALUES ('k1', '2026-12-09 22:02', 'NFL', 'e1', 'A at B', 'side', 'away', 'A -3', "
                "-3, 100, 'B', 0.057, 0, 0, 'w', 0.134, true)")
    line = scorecard.news_line(con)
    assert "News-led picks" in line and "1 since" in line and "NFL 1" in line and "0069" in line
