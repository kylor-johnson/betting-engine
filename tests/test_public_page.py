"""The live model-picks page (Kylor, Nov 23): picks the model sent to Telegram, never his own bets; tracked $0 picks marked tracked (0059)."""
from __future__ import annotations

from datetime import datetime, timedelta, timezone
from types import SimpleNamespace

from test_review18 import _pb_con

NOW = datetime(2026, 11, 26, 18, 0, tzinfo=timezone.utc)


def _pick(con, key, dollars, units, nominal):
    from engine.picks import playbook as pb
    pb._insert_pick(con, [key, (NOW - timedelta(hours=2)).replace(tzinfo=None), "NFL", "e1", "A at B", "side", "home", f"pick {key}", -3.0, -110,
                          "B", 0.05, -4.0, -3.0, -5.0, units, dollars, "B -3.5", (NOW + timedelta(days=1)).replace(tzinfo=None), "w", "why", "v",
                          nominal, 0.01])


def test_model_picks_reach_the_page_with_tracked_ones_marked(monkeypatch):
    from engine.bets import public_page, tracker
    con = _pb_con()
    _pick(con, "staked", 25.0, 0.5, 0.5)
    _pick(con, "paper", 0.0, 0.0, 0.5)
    monkeypatch.setattr(tracker, "wagers", lambda since: (_ for _ in ()).throw(AssertionError("must not read Kylor's own bets")))
    d = public_page.data(con, {}, NOW)
    by = {p["pick"]: p for p in d["picks"]}
    assert set(by) == {"pick staked", "pick paper"}
    assert by["pick staked"]["stake"] == 25.0 and by["pick staked"]["status"] == "upcoming" and not by["pick staked"]["tracked"]
    assert by["pick paper"]["tracked"] and by["pick paper"]["stake"] > 0     # graded at the stake it would carry
    assert "Sent bets" in public_page.html(d) and "Tracked (no money)" in public_page.html(d)
    assert not any(k in d["picks"][0] for k in ("wagers", "bet", "you_net", "you_risk"))
    assert "</script>" not in public_page.html(d).split("const D=")[1].split(";\n")[0]


def test_publish_skips_unchanged_picks_and_reports_a_login_problem(tmp_path, monkeypatch):
    from engine import config
    from engine.bets import public_page
    monkeypatch.setattr(config, "DATA", tmp_path)
    monkeypatch.setattr(config, "load_env", lambda: {})
    con = _pb_con()
    _pick(con, "staked", 25.0, 0.5, 0.5)
    calls = []
    ok = lambda cmd, **kw: (calls.append(cmd), SimpleNamespace(returncode=0, stdout="https://x.vercel.app\n", stderr=""))[1]
    assert public_page.publish(con, {}, runner=ok).startswith("Live picks page published")
    assert public_page.publish(con, {}, runner=ok) == ""                      # same picks: no second deploy
    assert len(calls) == 1 and "--prod" in calls[0]
    bad = lambda cmd, **kw: SimpleNamespace(returncode=1, stdout="", stderr="Error: No existing credentials found. Please run `vercel login`")
    assert "credentials" in public_page.publish(con, {}, force=True, runner=bad)


def test_publish_reports_the_public_address_not_the_login_walled_deploy_address(tmp_path, monkeypatch):
    """The per-deploy URL redirects to a Vercel login; the project's alias opens on a phone."""
    from engine import config
    from engine.bets import public_page
    monkeypatch.setattr(config, "DATA", tmp_path)
    monkeypatch.setattr(config, "load_env", lambda: {})
    con = _pb_con()
    _pick(con, "staked", 25.0, 0.5, 0.5)
    ok = lambda cmd, **kw: SimpleNamespace(returncode=0, stdout="https://p-abc123-team.vercel.app\n",
                                           stderr="Production: https://p-abc123-team.vercel.app [3s]\nAliased: https://p.vercel.app [3s]\n")
    out = public_page.publish(con, {}, runner=ok)
    assert "https://p.vercel.app" in out and "abc123" not in out
