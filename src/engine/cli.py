"""Command line entry point: `engine <command>`."""
from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

from engine import config
from engine.odds import snapshots as _db

ROOT, DATA = config.ROOT, config.DATA
MASTER = DATA / "raw" / "wagerhouse_graded_master.json"


def _history_file(explicit: str | None) -> Path | None:
    if explicit:
        return Path(explicit)
    if MASTER.exists():
        return MASTER
    return max((DATA / "raw").glob("wagerhouse_graded_wagers_pull_*.json"), default=None)


def _audit(pull: Path, week: str | None = None):
    from engine.bets import audit
    from engine.bets.history import load_wagers, weekly_figures

    cfg = config.load_config()
    wagers = load_wagers(pull)
    figures = weekly_figures(pull)
    if week:
        wagers = [w for w in wagers if w.week == week]
        figures = {k: v for k, v in figures.items() if k == week}
    priced = audit.price_all(wagers, cfg["margin_sd"], DATA / "raw" / "espn")
    return cfg, wagers, priced, figures


def cmd_audit(args) -> int:
    from engine.bets import store
    from engine.reports import audit_report

    pull = _history_file(args.history)
    if pull is None or not pull.exists():
        print("No history found in data.nosync/raw/. Run `engine sync` first.", file=sys.stderr)
        return 2
    cfg, wagers, priced, figures = _audit(pull)
    store.save_audit(config.DB, wagers, priced)
    out = ROOT / "docs" / "research" / "01-bet-audit.md"
    out.write_text(audit_report.build(wagers, priced, figures, cfg, cfg["timezone_display"]))
    print(f"Audited {len(wagers)} wagers from {pull.name}. Report: {out.relative_to(ROOT)}")
    return 0


def cmd_sync(args) -> int:
    """Pull recent graded bets from the account and fold them into the history."""
    from engine.bets.history import merge_pull
    from engine.odds.wagerhouse import Wagerhouse

    env = config.load_env()
    master = json.loads(MASTER.read_text()) if MASTER.exists() else None
    if master is None:
        seed = _history_file(None)
        if seed:
            master = merge_pull(None, json.loads(seed.read_text()))
    wh = Wagerhouse(env.get("WAGERHOUSE_USER", ""), env.get("WAGERHOUSE_PASSWORD", ""))
    pull = wh.graded_pull(weeks=args.weeks)
    merged = merge_pull(master, pull)
    MASTER.parent.mkdir(parents=True, exist_ok=True)
    MASTER.write_text(json.dumps(merged))
    n = len({(r["TicketNumber"], r["WagerNumber"]) for r in merged["rows"]})
    print(f"Synced {args.weeks} week(s). History now holds {n} wagers across {len(merged['weeks'])} weeks.")
    return 0


def cmd_report(args) -> int:
    """Weekly report for one account week (default: the last completed one)."""
    from engine.alerts import telegram
    from engine.bets.history import weekly_figures
    from engine.reports import audit_report

    if not args.no_sync:
        rc = cmd_sync(argparse.Namespace(weeks=2))
        if rc:
            return rc
    pull = _history_file(None)
    weeks = sorted(weekly_figures(pull))
    if not weeks:
        print("No weeks in the history.", file=sys.stderr)
        return 2
    week = args.week or (weeks[-2] if len(weeks) > 1 else weeks[-1])
    cfg, wagers, priced, figures = _audit(pull, week)
    if not wagers:
        print(f"No graded wagers in the week of {week}.")
        return 0
    text = audit_report.build(wagers, priced, figures, cfg, cfg["timezone_display"], title=f"Weekly report: week of {week}")
    out = DATA / "reports" / f"weekly_{week}.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text)
    print(f"Report: {out}")
    summary = text.split("## Bottom line\n", 1)[1].split("\n## ", 1)[0].replace("**", "").strip()
    from engine.odds import snapshots as snap
    from engine.picks import grade
    gcon = snap.connect(config.DB)
    try:
        engine_lines = grade.summary(gcon, cfg)
    finally:
        gcon.close()
    msg = (f"Week of {week}\n{summary}\n\nThe engine's own picks (all time):\n" + "\n".join(engine_lines)
           + f"\n\nFull report: data.nosync/reports/weekly_{week}.md")
    if args.no_send:
        print(msg)
    else:
        if not telegram.send(config.load_env(), msg, kind="info"):
            print("Held back by telegram.send_kinds; printing instead:\n" + msg)
    return 0


def cmd_poll(args) -> int:
    from engine import poll

    code, lines = poll.run(force=args.force, send_alerts=not args.no_send)
    stamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%SZ")
    for line in lines:
        print(f"{stamp} {line}")
    return code


def cmd_burst(args) -> int:
    from engine import burst
    code, lines = burst.run(force=args.force)
    try:
        lines += burst.closing()            # decision 0039: the closing read before NFL and college kickoffs
    except Exception as e:
        lines.append(f"Closing read check failed: {type(e).__name__}: {e}")
    try:                                    # decision 0067: CBB closing reads and yesterday's results (log only)
        from engine.odds import cbb_log
        lines += cbb_log.tick(config.load_config(), config.load_env())
    except Exception as e:
        lines.append(f"CBB log tick failed: {type(e).__name__}: {e}")
    stamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%SZ")
    for line in lines:
        print(f"{stamp} {line}")
    return code


def cmd_book(args) -> int:
    from engine.odds import snapshots
    from engine.reports import book_report

    con = snapshots.connect(config.DB)
    try:
        print(book_report.build(con))
    finally:
        con.close()
    return 0


def cmd_telegram_setup(args) -> int:
    from engine.alerts import telegram

    env = config.load_env()
    chat = telegram.find_chat_id(env.get("TELEGRAM_BOT_TOKEN", ""))
    if not chat:
        print("The bot has no messages yet. Open Telegram, send your bot any message, and run this again.", file=sys.stderr)
        return 2
    config.set_env_value("TELEGRAM_CHAT_ID", chat)
    telegram.send(config.load_env(), "Betting engine connected. Alerts will arrive here.", kind="system")
    print("Chat id saved and a test message sent.")
    return 0


def cmd_watch(args) -> int:
    from engine.bets.parser import parse
    from engine.odds import snapshots

    con = snapshots.connect(config.DB)
    try:
        if args.action == "add":
            t = parse(" ".join(args.text))
            target = t.line if t.market != "ml" else t.price
            if target is None:
                raise ValueError("a moneyline watch needs a price, e.g. `Bills ML -150`")
            worst = t.price if t.market != "ml" else None
            nid = con.execute("SELECT coalesce(max(id), 0) + 1 FROM watchlist").fetchone()[0]
            con.execute("INSERT INTO watchlist VALUES (?,?,?,?,?,?,?,?)",
                        [nid, datetime.now(timezone.utc).replace(tzinfo=None), t.team, t.market, target, worst, "", True])
            print(f"Watching #{nid}: {t.team} {t.market} {target:+g} or better" + (f", price {worst:+g} or better" if worst else ""))
        elif args.action == "remove":
            con.execute("UPDATE watchlist SET active = false WHERE id = ?", [int(args.text[0])])
            print(f"Removed #{args.text[0]}")
        else:
            rows = con.execute("SELECT id, team, market, target, worst_price FROM watchlist WHERE active ORDER BY id").fetchall()
            print("\n".join(f"#{r[0]} {r[1]} {r[2]} {r[3]:+g}" + (f" (price {r[4]:+g} or better)" if r[4] else "") for r in rows) or "Watchlist is empty.")
    finally:
        con.close()
    return 0


def cmd_bet_add(args) -> int:
    from engine.bets.parser import parse
    from engine.odds import snapshots

    raw = " ".join(args.text)
    t = parse(raw)
    cfg = config.load_config()
    con = snapshots.connect(config.DB)
    try:
        con.execute("INSERT INTO manual_bets VALUES (?,?,?,?,?,?,?,?)",
                    [datetime.now(timezone.utc).replace(tzinfo=None), raw, t.team, t.market, t.line, t.price, t.stake, args.note or ""])
    finally:
        con.close()
    cap = cfg["unit"] * cfg["max_units"]
    print(f"Logged: {t.team} {t.market} {'' if t.line is None else format(t.line, '+g')} {'' if t.price is None else format(t.price, '+g')} ${t.stake or 0:g}")
    if t.stake and t.stake > cap:
        print(f"Over the cap: ${t.stake:g} is more than {cfg['max_units']} units (${cap}).")
    return 0


def cmd_slate(args) -> int:
    """Build the slate sheet: every number for every game, from live prices."""
    from engine.picks import slate

    sheet = slate.build(args.sport, days_ahead=args.days)
    path = slate.save(sheet)
    flagged = [(g["game"], s["pick"], s["value"]) for g in sheet["games"] for m in g["markets"]
               for s in m.get("sides", []) if s["numbers_say_bet"]]
    print(f"Slate sheet: {path}")
    print(f"{args.sport}: {len(sheet['games'])} games priced. The numbers flag {len(flagged)} side(s) for a second look:")
    for game, pick, val in flagged:
        print(f"  {pick}  ({game})  {100 * val:+.1f}% per $1")
    for pr in sheet["problems"]:
        print(f"  NOTE: {pr}")
    return 0


def cmd_agent(args) -> int:
    from engine.picks import agent, slate

    sports = list(slate.SPORTS) if args.sport == "all" else [args.sport]
    worst = 0
    for sport in sports:
        code, lines = agent.run(args.reason, send=not args.no_send, skip_research=args.skip_research, sport=sport)
        stamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%SZ")
        for line in lines:
            print(f"{stamp} {line}")
        worst = max(worst, code)
    return worst


def cmd_totals_test(args) -> int:
    """Walk-forward test: does the pace-and-efficiency totals model add anything to the market's total?"""
    import csv
    import io

    from engine.picks import sources, totals

    rows = sources.nfl_games(DATA / "raw" / "nflverse_games.csv")
    closes = {r["game_id"]: (float(r["total_line"]), float(r["total"])) for r in rows
              if r["total_line"] not in ("", None) and r["total"] not in ("", None) and r["game_type"] == "REG"}
    year = max(int(r["season"]) for r in rows if r["total"] not in ("", None))
    res = totals.backtest(list(range(year - 4, year + 1)), year, closes)
    print(f"{res['games']} games, weeks 5 and later, {year - 4} to {year}.")
    print(f"Average miss: market {res['mae_close']:.2f} points, model {res['mae_model']:.2f}.")
    print(f"Best blend puts {100 * res['best_market_weight']:.0f}% on the market.")
    for gap, (w, n) in res["bets"].items():
        print(f"Betting the model's side when it disagreed by {gap}+ points: {w}-{n - w} ({100 * w / n:.1f}%; break-even is 52.4%).")
    return 0


def cmd_matchup(args) -> int:
    """Side-by-side play-by-play numbers for two NFL teams (use nflverse abbreviations, e.g. TEN DAL)."""
    from engine.picks import matchup

    mu, pw = matchup.current(datetime.now(timezone.utc))
    a, b = args.away.upper(), args.home.upper()
    for t in (a, b):
        if t not in mu:
            print(f"Unknown team {t}. Known: {' '.join(sorted(mu))}", file=sys.stderr)
            return 2
    print(matchup.sheet(mu, a, b))
    pm = matchup.power_margin(pw, b, a, config.load_config()["picks"]["home_field"]["NFL"])
    print(f"\nEngine's own play-by-play number: {b} by {pm:+.1f} at home (context only; it did not beat the closing spread in testing).")
    return 0


def cmd_spread_test(args) -> int:
    """Walk-forward test of the engine's own power number against closing spreads."""
    from engine.picks import matchup, sources

    rows = sources.nfl_games(DATA / "raw" / "nflverse_games.csv")
    closes = {r["game_id"]: (float(r["spread_line"]), float(r["result"])) for r in rows
              if r["spread_line"] not in ("", None) and r["result"] not in ("", None) and r["game_type"] == "REG"}
    year = max(int(r["season"]) for r in rows if r["result"] not in ("", None))
    res = matchup.spread_backtest(list(range(year - 4, year + 1)), year, closes, config.load_config()["picks"]["home_field"]["NFL"])
    print(f"{res['games']} games. Average miss: market {res['mae_close']:.2f}, own number {res['mae_model']:.2f}.")
    print(f"Best blend puts {100 * res['best_market_weight_all']:.0f}% on the market.")
    for gap, (w, n) in res["ats"].items():
        print(f"Betting the own number's side at a {gap}+ point gap: {w}-{n - w} ({100 * w / n:.1f}%; break-even 52.4%).")
    return 0


def cmd_model_test(args) -> int:
    """Walk-forward tests of the candidate models on seasons they never saw (docs/research/05-model-first-picks.md)."""
    import json

    if args.model == "wind":
        from engine.models import wind_totals
        r = wind_totals.run(forecast_check=True)
        b, k = r["fit_all_before_2019"]
        print(f"{r['games_with_weather']} outdoor games with weather. Fitted on 2010-2018: {b:+.3f} points per mph above {k:g} mph.")
        h = r["held_out"]
        print(f"Held out 2019 on ({h['games']} games): average squared miss, close {h['mse_close']}, close plus wind {h['mse_model']}.")
        for x in h["records"]:
            print(f"  Unders where the model is {x['threshold']:g}+ below the close: {x['won']}-{x['lost']} ({100 * (x['win_rate'] or 0):.1f}%; break-even 52.4%), {x['units_at_110']:+} units")
        for s in h["per_season"]:
            x = s["under_1"]
            print(f"  {s['season']}: {x['won']}-{x['lost']}")
        if "forecast_vs_reanalysis" in r:
            f = r["forecast_vs_reanalysis"]
            print(f"Day-before forecast vs actual wind, {f['games']} games since 2024: off by {f['mean_abs_gap_mph']} mph on average, correlation {f['correlation']}.")
            for x in r["held_out_with_forecast"]["records"]:
                print(f"  Using the forecast, {x['threshold']:g}+: {x['won']}-{x['lost']}, {x['units_at_110']:+} units")
    elif args.model == "first-half":
        from engine.models import first_half
        print(json.dumps(first_half.run(), indent=1))
    elif args.model == "openers":
        from engine.models import openers
        for league in ("NFL", "College"):
            for source in ("close", "result"):
                for lag in (0, 7):
                    print(f"\n{league}: our number from earlier {'closing lines' if source == 'close' else 'final scores'}"
                          f"{', opener assumed a week earlier' if lag else ''}")
                    for kind, res in openers.run(league, source, lag).items():
                        for t, bets in res["bets"].items():
                            x = openers.summarize(bets)
                            if x["n"]:
                                print(f"  {kind} gap {t:g}+: {x['won']}-{x['lost']} at the opener ({100 * x['pct']:.1f}%), "
                                      f"{x['units']:+.1f} units, line moved our way {x['moved_our_way']} / against {x['moved_against']}, "
                                      f"average {x['avg_clv']:+.2f} points")
    return 0


def cmd_props(args) -> int:
    """Price the latest Pinnacle NFL props with the props model, grade finished ones, write the testing sheet."""
    import duckdb

    from engine.models import props

    now = datetime.now(timezone.utc)
    cfg = config.load_config()
    pc = (cfg.get("models") or {}).get("props") or {}
    if args.sport == "NBA":
        from engine.models import nba_props
        con = _db.connect(config.DB)
        m = nba_props.NbaModel(now)
        rows = nba_props.evaluate_logged(con, m, now)
        graded = nba_props.grade(con)
        from engine import version
        pv = version.props_version(cfg)
        props.stamp_versions(con, pv)
        sc = props.scorecard(con, pc.get("edge", 0.05), sport="NBA", version=pv)
        path = props.write_sheet(rows, sc, pc, m, now, sport="NBA", about=nba_props.ABOUT, kinds=nba_props.KIND,
                                 paper=props.paper_text(props.paper_record(con, "NBA")))
        con.close()
        print(f"Props sheet: {path}")
        print(f"Priced {len(rows)} NBA props from the latest Pinnacle read (box scores through {m.through}); graded {graded} new.")
        print(props.gate_line(sc, pc))
        return 0
    m = props.Model(now.year if now.month >= 3 else now.year - 1)
    con = _db.connect(config.DB)
    rows = props.evaluate_logged(con, m, now)
    graded = props.grade(con, m.season)
    from engine import version
    pv = version.props_version(cfg)
    props.stamp_versions(con, pv)
    sc = props.scorecard(con, pc.get("edge", 0.05), version=pv)
    path = props.write_sheet(rows, sc, pc, m, now, paper=props.paper_text(props.paper_record(con, "NFL")))
    con.close()
    print(f"Props sheet: {path}")
    print(f"Priced {len(rows)} props from the latest Pinnacle read (stats through week {m.through_week}); graded {graded} new.")
    print(props.gate_line(sc, pc))
    return 0


def cmd_nba_history(args) -> int:
    """Download (or top up) NBA box scores and closing lines from ESPN, for the NBA props model."""
    from engine.models import nba_data

    n = nba_data.download()
    print(f"Fetched {n} new NBA games; {len(nba_data.load())} on disk.")
    return 0


def cmd_nba_props_test(args) -> int:
    """Held-out test of the NBA props model, with and without the minutes/injury terms."""
    from engine.models import nba_props

    for stat, v in nba_props.backtest().items():
        print(f"{stat}: {v['base']['player_games']} player-games. Probability score: plain average {v['plain']['brier']}, "
              f"base {v['base']['brier']}, with news {v['news']['brier']}; on games news changed ({v['news_when_news']['player_games']}): "
              f"{v['base_when_news']['brier']} -> {v['news_when_news']['brier']}. Latest fit: {list(v['params'].values())[-1] if v['params'] else ''}")
    return 0


def cmd_props_test(args) -> int:
    """Held-out test of the props model (2023 on): accuracy against a plain average and honesty of its probabilities."""
    from engine.models import props

    r = props.backtest(2023)
    for stat, v in r.items():
        cal = max(abs(c["said"] - c["happened"]) for c in v["calibration"]) if v["calibration"] else None
        print(f"{stat}: {v['player_games']} player-games. Typical miss {v['mae_model']} vs {v['mae_plain_average']} for a plain average; "
              f"probability score {v['brier_model']} vs {v['brier_plain_average']} (lower is better); worst calibration gap {cal:.3f}.")
    return 0


def cmd_news(args) -> int:
    """Every adjustments.yaml entry for upcoming games and whether it counts in the playbook number now (decision 0029)."""
    from datetime import datetime, timezone
    from engine.picks import playbook
    con = _db.connect(config.DB, read_only=True)
    try:
        now = datetime.now(timezone.utc)
        bad = 0
        seen: list[dict] = []
        for sport in ([args.sport] if args.sport else ["NFL", "College", "NBA"]):
            games, problems = playbook.live_games(con, now, sport)
            seen += games
            problems += playbook.apply_news(con, games, sport, now, log_timing=False)   # read-only here
            print(f"# {sport}")
            for line in problems:
                print("PROBLEM: " + line)
            print("\n".join(playbook.news_section(games)[2:]) + "\n")
            bad += sum(1 for g in games for n in (g.get("news") or []) if "no news_at" in n or "matches neither" in n)
        lost = playbook.unmatched_news(seen)
        if lost:
            scope = f"no upcoming {args.sport} game" if args.sport else "no upcoming game in any sport"
            print(f"# Entries that match {scope} (they count for nothing)\n")
            print("\n".join(f"- {g}" for g in lost))
            print("\nIf the game is still to be played, rewrite `game` (and `team`) exactly as Wagerhouse names them above, \"Away at Home\". "
                  "Remove entries for games already played.\n")
            if not args.sport:
                bad += len(lost)
        if bad:
            print(f"{bad} entr{'y' if bad == 1 else 'ies'} that count for nothing until fixed: add `news_at` (when the news was first "
                  "published, from the source) or fix the game or team name to match Wagerhouse's.")
        return 1 if bad else 0
    finally:
        con.close()


def cmd_tracker_publish(args) -> int:
    """Build the live model-picks page and push it to Vercel (config public_tracker)."""
    from engine.bets import public_page
    cfg = config.load_config()
    con = _db.connect(config.DB, read_only=True)
    try:
        if args.local:
            folder, _ = public_page.build(con, cfg)
            print(f"Built {folder / 'index.html'} (not published).")
            return 0
        msg = public_page.publish(con, cfg, force=True)
    finally:
        con.close()
    print(msg or "Nothing to publish.")
    return 0 if msg.startswith("Live picks page published") else 1


def cmd_check(args) -> int:
    """The charter's working checks (decision 0030). Exit 1 if any fail."""
    from engine import checks
    cfg = config.load_config()
    con = _db.connect(config.DB, read_only=True)
    try:
        path, res = checks.write(con, cfg)
    finally:
        con.close()
    print(path.read_text())
    return 1 if any(not ok for _, ok, _ in res) else 0


def cmd_scorecard(args) -> int:
    """The Monday scorecard, printed (it is sent to Telegram by the hourly read on Mondays from 9am)."""
    from engine.reports import scorecard
    cfg = config.load_config()
    con = _db.connect(config.DB, read_only=True)
    try:
        print(scorecard.text(con, cfg))
    finally:
        con.close()
    return 0


def cmd_redteam(args) -> int:
    """Outside picks Kylor forwards, graded against Pinnacle's close (decision 0063). A check on the tipster, never an input."""
    from engine.reports import redteam
    cfg = config.load_config()
    if args.action == "add":
        received = datetime.fromisoformat(args.received)
        if received.tzinfo is None:
            received = received.replace(tzinfo=config.display_tz(cfg))
        con = _db.connect(config.DB)
        try:
            pid = redteam.add(con, source=args.source, received_utc=received.astimezone(timezone.utc).replace(tzinfo=None),
                              sport=args.sport, team=args.team, market=args.market, side=args.side, line=args.line,
                              price=args.price, units=args.units, text=args.text or "")
        finally:
            con.close()
        print(f"logged {pid}")
        return 0
    con = _db.connect(config.DB, read_only=True)
    try:
        print(redteam.text(con, cfg))
    finally:
        con.close()
    return 0


def cmd_review(args) -> int:
    """The weekly self-review (decision 0057). --dry-run prints what it would do and changes nothing."""
    from engine.reports import self_review
    cfg = config.load_config()
    con = _db.connect(config.DB, read_only=args.dry_run)
    try:
        if args.dry_run:
            from engine.picks import playbook
            for sport, market in con.execute("SELECT DISTINCT sport, market FROM playbook_candidates WHERE outcome IS NOT NULL ORDER BY 1, 2").fetchall():
                r = {"sport": sport, "market": market}
                rows = playbook.candidate_rows(con, sport, market)
                f = self_review.fit(rows)
                if f is None:
                    continue
                cur = float(playbook.settings(cfg, r["sport"])["weights"].get(r["market"], 0))
                new = self_review.weight_move(cur, *f) if len(rows) >= self_review.MIN_N else None
                print(f"{r['sport']} {r['market']}: in force {cur:g}, fitted {f[0]:.3f} ± {2 * f[1]:.3f} on {len(rows)}"
                      + ("" if new is None else f" -> would move to {new:g}"))
            return 0
        ws, lanes = self_review.run(con, cfg)
        now_local = datetime.now(timezone.utc).astimezone(config.display_tz(cfg))
        print(self_review.telegram_text(ws, lanes, now_local) or "Nothing moved and no lane reached its date.")
        print(f"Wrote {self_review.OUT}")
    finally:
        con.close()
    return 0


def cmd_news_timing(args) -> int:
    """The news desk's timing log: was the engine first to quarterback news, or behind Pinnacle (decision 0056)."""
    from engine.reports import news_timing
    con = _db.connect(config.DB, read_only=True)
    try:
        print(news_timing.text(con))
    finally:
        con.close()
    return 0


def cmd_qb_value(args) -> int:
    """What each NFL team's current starter is worth to the spread and total (research 34, decisions 0050 and 0051), and the quarterback news
    the engine is pricing: each starter's chance to sit (and a returning starter's chance to play) after every report this week."""
    from datetime import datetime, timezone
    from engine.models import nfl_qb
    tab = nfl_qb.table()
    con = _db.connect(config.DB, read_only=True)
    try:
        news = nfl_qb.news(con, tab, datetime.now(timezone.utc))
    finally:
        con.close()
    print(f"NFL quarterback values (research 34). Spread points = {nfl_qb.A} + {nfl_qb.B} x EPA-a-dropback gap x dropbacks a game; total points "
          f"= {nfl_qb.TOTAL_A} + {nfl_qb.TOTAL_B} x the same. How much the spread and the total move if the starter sits. Size an "
          "adjustments.yaml entry at these numbers.")
    rows = []
    for team, v in tab.items():
        qs = news.get(team) or []
        st = qs[0] if qs else {"value": v["points"], "total": v.get("total", 0), "events": [(None, 0.0, None, None)]}
        now_c = st["events"][-1][1]
        line = f"{team:4} {v['starter']:22} {v['starter_epa']:+.3f}  {st['value']:4.1f} spread  {st['total']:4.1f} total"
        if now_c:
            line += f"  now {now_c:.0%} chance he sits ({st['events'][-1][3]})"
        for q in qs[1:]:
            line += f"\n     returning: {q['player']} worth {q['value']:g} spread, {q['total']:g} total; now {q['events'][-1][1]:.0%} chance he plays"
        rows.append((st["value"], line))
    for _, line in sorted(rows, key=lambda r: -r[0]):
        print(line)
    return 0


def cmd_lock(args) -> int:
    from engine import session_lock
    if args.action == "take":
        if not args.why:
            print('Say why: engine lock take "what this session is changing"')
            return 2
        msg = session_lock.take(args.why, force=args.force)
        print(msg)
        return 1 if msg.startswith("REFUSED") else 0
    if args.action == "release":
        print(session_lock.release())
        return 0
    lk = session_lock.read()
    if lk is None:
        print("No lock held.")
    else:
        print(lk["raw"] + ("" if session_lock.held() else "\n(stale: older than %d hours; may be taken)" % session_lock.STALE_HOURS))
    return 0


def cmd_status(args) -> int:
    """The lane status table, generated from config.yaml and the database (charter drift guard)."""
    from engine import lanes
    from engine.alerts import telegram

    cfg = config.load_config()
    con = _db.connect(config.DB)
    try:
        print(lanes.table_markdown(cfg, con))
        from engine import version
        print("\n" + version.versions_text(con))
        path = lanes.write_status_file(cfg, con)
        print(f"\nWritten: {path.relative_to(config.ROOT)}")
        if args.send:
            telegram.send(config.load_env(), "LANE STATUS (all lanes)\n" + lanes.table_text(cfg, con), kind="system")
            print("Sent to Telegram.")
    finally:
        con.close()
    return 0


def cmd_nba_watch(args) -> int:
    """NBA injury watcher: news for players who matter, lines at your book and Pinnacle, research run."""
    from engine.picks import nba_news

    code, lines = nba_news.run(force=args.force, send=not args.dry_run)
    stamp = datetime.now().strftime("%Y-%m-%d %H:%M")
    for line in lines:
        print(f"{stamp} {line}")
    return code


def cmd_reporters(args) -> int:
    """Which listed reporters (ops/reporters.yaml) actually reached the engine through Rotoworld lately."""
    import duckdb

    from engine.picks import player_news

    con = _db.connect(config.DB)
    now = datetime.now(timezone.utc)
    for sport in ("NFL", "NBA"):
        try:
            player_news.update(con, sport, now)
        except Exception as e:
            print(f"{sport}: Rotoworld read failed: {e}")
        c = player_news.coverage(con, sport, now, args.days)
        print(f"{sport}: {c['posts']} relayed posts in {args.days} days; by source: {c['by_kind']}. "
              f"{c['listed_seen']} of {c['listed']} listed reporters seen.")
        if c["top"]:
            print("  most relayed: " + ", ".join(f"{n} ({k})" for n, k in c["top"]))
        print(f"  not seen yet ({len(c['never_seen'])}): " + ", ".join(c["never_seen"][:40]) + (" ..." if len(c["never_seen"]) > 40 else ""))
    con.close()
    return 0


def cmd_board(args) -> int:
    """Rebuild the picks page and open it in the browser."""
    import subprocess

    from engine.picks import board

    path = board.build()
    print(f"Board: {path}")
    if not args.no_open:
        subprocess.run(["open", str(path)], check=False)
    return 0


def cmd_injuries(args) -> int:
    from engine.picks import news

    players = news.fetch(args.sport)
    for p in sorted(players, key=lambda p: (p.team, p.pos != "QB", p.name)):
        if not args.all and args.sport == "NFL" and p.pos != "QB":
            continue
        if args.sport != "NFL" and p.status == "Active":
            continue
        if args.team and args.team.lower() not in p.team.lower():
            continue
        if args.all and p.status == "Active":
            continue
        print(f"{p.team} | {p.pos} {p.name} | {p.status} | {p.updated} | {p.comment[:220]}")
    return 0


def cmd_card(args) -> int:
    """Render the card from the latest slate sheet and the decisions file."""
    import json as _json

    from engine.picks import agent, card

    cfg = config.load_config()
    sheet_path = DATA / "slates" / f"{args.sport}_latest.json"
    if not sheet_path.exists():
        print(f"No {args.sport} slate sheet yet. Run `engine slate --sport {args.sport}` first.", file=sys.stderr)
        return 2
    sheet = _json.loads(sheet_path.read_text())
    day = args.date or datetime.now(config.display_tz(cfg)).strftime("%Y-%m-%d")
    dpath = agent.decisions_path(day, args.sport)
    if not dpath.exists():
        print(f"No decisions file at {dpath.relative_to(ROOT)}.", file=sys.stderr)
        return 2
    decisions, note = card.load_decisions(dpath)
    text, rows = card.build(sheet, decisions, note, cfg)
    out = agent.card_path(day, args.sport)
    out.write_text(text)
    print(f"Card: {out.relative_to(ROOT)}  ({sum(r['status'] == 'Bet' for r in rows)} bets, "
          f"{sum(r['status'] == 'Conditional' for r in rows)} conditional, {sum(r['status'] == 'Pass' for r in rows)} passed)")
    return 0


def cmd_grade(args) -> int:
    from engine.odds import snapshots as snap
    from engine.picks import grade

    cfg = config.load_config()
    con = snap.connect(config.DB)
    try:
        for line in grade.run(cfg, con):
            print(line)
        from engine.picks import leans
        for line in leans.grade(cfg, con):
            print(line)
        print("--")
        for line in grade.summary(con, cfg):
            print(line)
    finally:
        con.close()
    return 0


def cmd_lean(args) -> int:
    from engine.picks import leans
    cfg = config.load_config()
    con = _db.connect(config.DB)
    try:
        if args.bet or args.not_bet:
            print(leans.mark_bet(con, args.bet or args.not_bet, bool(args.bet)))
        print(leans.summary_text(cfg, con))
        for r in leans.open_leans(con):
            print(f"- {r['pick']} ({int(r['price']):+d}) {r['game']}: {r['reason_type']}; don't bet past {r['dont_bet_past']}  [{r['lean_key']}]")
    finally:
        con.close()
    return 0


def cmd_wh_edge(args) -> int:
    from engine.reports import wagerhouse_edge
    cfg = config.load_config()
    con = _db.connect(config.DB, read_only=True)
    try:
        text = wagerhouse_edge.report(con, cfg)
    finally:
        con.close()
    (ROOT / "docs" / "research" / "12-wagerhouse-vs-pinnacle.md").write_text(text)
    print(text)
    return 0


def cmd_playbook(args) -> int:
    """Price the NFL playbook picks now and print the card. --dry-run uses a copy of the database and sends nothing."""
    import shutil, tempfile
    from datetime import datetime, timezone
    from engine.picks import playbook
    cfg, env = config.load_config(), config.load_env()
    now = datetime.now(timezone.utc)
    if args.dry_run:
        tmp = Path(tempfile.mkdtemp()) / "dry.duckdb"
        shutil.copy(config.DB, tmp)
        con = _db.connect(tmp)
    else:
        con = _db.connect(config.DB)
    try:
        for sport in args.sport or ["NFL", "NBA", "College"]:
            ctx = None
            if sport == "NFL" and ((cfg.get("models") or {}).get("props") or {}).get("enabled"):
                from engine.models import props
                pm = props.Model(now.year if now.month >= 3 else now.year - 1)
                ctx = (pm, props.evaluate_logged(con, pm, now))
            if sport == "NBA" and ((cfg.get("models") or {}).get("props") or {}).get("nba_enabled"):
                from engine.models import nba_props
                nm = nba_props.NbaModel(now)
                ctx = (nm, nba_props.evaluate_logged(con, nm, now))
            lines, card = playbook.run(cfg, env, con, now, send=not args.dry_run, props_ctx=ctx, sport=sport)
            print("\n".join(lines))
            print(card)
    finally:
        con.close()
        if args.dry_run:            # the copy is about 21 MB; never leave it behind (audit 24)
            shutil.rmtree(tmp.parent, ignore_errors=True)
    return 0


def cmd_playbook_record(args) -> int:
    """Per-principle record and the weight re-fit, written to docs/lanes/PLAYBOOK-RECORD.md."""
    from engine.picks import playbook
    cfg = config.load_config()
    con = _db.connect(config.DB)
    try:
        playbook.grade_candidates(con)
        text = playbook.record_markdown(con, cfg)
    finally:
        con.close()
    (ROOT / "docs" / "lanes" / "PLAYBOOK-RECORD.md").write_text(text)
    print(text)
    return 0


def cmd_tracker(args) -> int:
    """The model's picks against your actual wagers since Nov 23 (docs/lanes/TRACKER.md). Syncs the account first unless --no-sync."""
    from engine.bets import tracker
    cfg, env = config.load_config(), config.load_env()
    if not args.no_sync:
        print(tracker.sync(env, weeks=1))
    con = _db.connect(config.DB)
    try:
        path = tracker.write(con, cfg)
        print(path.read_text())
    finally:
        con.close()
    if not args.no_open:
        import subprocess
        subprocess.run(["open", str(ROOT / "tracker.html")], check=False)
    return 0


def cmd_stale(args) -> int:
    from engine import stale
    con = _db.connect(config.DB)
    try:
        for line in stale.grade(con):
            print(line)
        print(stale.summary_text(con))
        for r in con.execute("SELECT game, pick, price, pinnacle_line, value, dont_bet_past, ts_utc FROM stale_alerts ORDER BY ts_utc DESC LIMIT 15").fetchall():
            print(f"- {r[6]:%b %-d %H:%M} UTC  {r[1]} ({int(r[2]):+d}) {r[0]}; Pinnacle {r[3]:g}; {100 * r[4]:+.1f}%; don't bet past {r[5]}")
    finally:
        con.close()
    return 0


def cmd_ready(args) -> int:
    from engine import readiness
    cfg = config.load_config()
    con = _db.connect(config.DB)
    try:
        path = readiness.write(cfg, con)
        print(readiness.report(cfg, con))
    finally:
        con.close()
    return 0


def cmd_nba_absences(args) -> int:
    from engine.models import nba_absences, nba_data
    text = nba_absences.report(nba_data.load())
    (ROOT / "docs" / "research" / "13-nba-absences.md").write_text(text)
    print(text)
    return 0


def cmd_calib(args) -> int:
    from engine.models import calibration
    calibration.run_all()
    print("Written: docs/research/11a-calibration.md")
    return 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="engine")
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("audit", help="price every graded bet against closing lines and write the report")
    a.add_argument("--history", help="path to a history file (default: the synced history)")
    a.set_defaults(func=cmd_audit)
    a = sub.add_parser("sync", help="pull recent graded bets from the account (read-only)")
    a.add_argument("--weeks", type=int, default=2)
    a.set_defaults(func=cmd_sync)
    a = sub.add_parser("report", help="weekly report, sent to Telegram")
    a.add_argument("--week", help="first day of the account week, e.g. 2026-11-10")
    a.add_argument("--no-sync", action="store_true")
    a.add_argument("--no-send", action="store_true")
    a.set_defaults(func=cmd_report)
    a = sub.add_parser("poll", help="read lines and send alerts (the scheduled job runs this)")
    a.add_argument("--force", action="store_true", help="read now even outside the scheduled hours")
    a.add_argument("--no-send", action="store_true", help="print alerts instead of sending them")
    a.set_defaults(func=cmd_poll)
    a = sub.add_parser("burst", help="fast Wagerhouse and Pinnacle reads inside the configured windows (launchd runs it every 10 minutes)")
    a.add_argument("--force", action="store_true", help="read now even outside a window or past the daily cap")
    a.set_defaults(func=cmd_burst)
    a = sub.add_parser("book", help="how Wagerhouse compares with the market so far")
    a.set_defaults(func=cmd_book)
    a = sub.add_parser("slate", help="build the slate sheet: fair lines and edges for every NFL game")
    a.add_argument("--days", type=int, default=None)
    a.add_argument("--sport", choices=["NFL", "College", "NBA"], default="NFL")
    a.set_defaults(func=cmd_slate)
    a = sub.add_parser("agent", help="research run: numbers, Claude research and decisions, card, pick alerts")
    a.add_argument("--reason", default="manual run")
    a.add_argument("--sport", choices=["NFL", "College", "NBA", "all"], default="all")
    a.add_argument("--no-send", action="store_true", help="print alerts instead of sending them")
    a.add_argument("--skip-research", action="store_true", help="re-price the existing decisions without a new research run")
    a.set_defaults(func=cmd_agent)
    a = sub.add_parser("totals-test", help="test the NFL totals model against the market's closing totals")
    a.set_defaults(func=cmd_totals_test)
    a = sub.add_parser("matchup", help="play-by-play matchup numbers for two NFL teams: matchup TEN DAL (away home)")
    a.add_argument("away")
    a.add_argument("home")
    a.set_defaults(func=cmd_matchup)
    a = sub.add_parser("spread-test", help="test the engine's own NFL power number against closing spreads")
    a.set_defaults(func=cmd_spread_test)
    a = sub.add_parser("model-test", help="walk-forward test of a candidate model: wind, first-half or openers")
    a.add_argument("model", choices=["wind", "first-half", "openers"])
    a.set_defaults(func=cmd_model_test)
    a = sub.add_parser("props", help="props model vs Pinnacle's props: price, grade, write the testing sheet")
    a.add_argument("--sport", choices=["NFL", "NBA"], default="NFL")
    a.set_defaults(func=cmd_props)
    a = sub.add_parser("nba-history", help="download or top up NBA box scores and closing lines (ESPN)")
    a.set_defaults(func=cmd_nba_history)
    a = sub.add_parser("nba-props-test", help="held-out test of the NBA props model")
    a.set_defaults(func=cmd_nba_props_test)
    a = sub.add_parser("props-test", help="held-out test of the props model")
    a.set_defaults(func=cmd_props_test)
    a = sub.add_parser("status", help="the lane status table, generated from config and the database")
    a.add_argument("--send", action="store_true", help="also send it to Telegram")
    a.set_defaults(func=cmd_status)
    a = sub.add_parser("nba-watch", help="NBA injury watcher (launchd runs it at 10am, 3pm and 5pm Mountain)")
    a.add_argument("--force", action="store_true", help="run outside the watch hours")
    a.add_argument("--dry-run", action="store_true", help="print, do not message or start a research run")
    a.set_defaults(func=cmd_nba_watch)
    a = sub.add_parser("reporters", help="which listed reporters reached the engine through Rotoworld lately")
    a.add_argument("--days", type=int, default=7)
    a.set_defaults(func=cmd_reporters)
    a = sub.add_parser("board", help="rebuild the picks page (board.html) and open it")
    a.add_argument("--no-open", action="store_true")
    a.set_defaults(func=cmd_board)
    a = sub.add_parser("injuries", help="current NFL injury statuses (quarterbacks by default)")
    a.add_argument("--all", action="store_true", help="every position, not only quarterbacks")
    a.add_argument("--team", help="filter by team name")
    a.add_argument("--sport", choices=["NFL", "NBA"], default="NFL")
    a.set_defaults(func=cmd_injuries)
    a = sub.add_parser("card", help="render the card from the slate sheet and the decisions file")
    a.add_argument("--date", help="card date, e.g. 2026-11-22 (default: today, Mountain)")
    a.add_argument("--sport", choices=["NFL", "College", "NBA"], default="NFL")
    a.set_defaults(func=cmd_card)
    a = sub.add_parser("grade", help="grade the engine's own picks on result and against Pinnacle's close")
    a.set_defaults(func=cmd_grade)
    a = sub.add_parser("lean", help="paper Leans: list open ones and the record; --bet KEY / --not-bet KEY records whether you bet one at its number")
    a.add_argument("--bet", metavar="KEY")
    a.add_argument("--not-bet", metavar="KEY")
    a.set_defaults(func=cmd_lean)
    a = sub.add_parser("playbook", help="price the NFL playbook picks now (PLAYBOOK.md); --dry-run sends nothing and writes nothing")
    a.add_argument("--dry-run", action="store_true")
    a.add_argument("--sport", action="append", choices=["NFL", "NBA", "College"], help="one sport (repeatable); default all three")
    a.set_defaults(func=cmd_playbook)
    a = sub.add_parser("playbook-record", help="playbook record by sport and market, and the weight re-fit (writes docs/lanes/PLAYBOOK-RECORD.md)")
    a.set_defaults(func=cmd_playbook_record)
    a = sub.add_parser("tracker", help="the model's picks against your actual wagers since Nov 23 (writes docs/lanes/TRACKER.md)")
    a.add_argument("--no-sync", action="store_true", help="skip the account read")
    a.add_argument("--no-open", action="store_true", help="do not open tracker.html")
    a.set_defaults(func=cmd_tracker)
    a = sub.add_parser("wh-edge", help="where Wagerhouse is soft against Pinnacle and how fast it follows (writes docs/research/12-...md)")
    a.set_defaults(func=cmd_wh_edge)
    a = sub.add_parser("stale", help="stale-number price alerts: grade them and show the record")
    a.set_defaults(func=cmd_stale)
    a = sub.add_parser("check", help="the charter's working checks: Telegram, limits, grading, lanes, reads, lock, sport parity (writes docs/lanes/CHECKS.md)")
    a.set_defaults(func=cmd_check)
    a = sub.add_parser("qb-value", help="what each NFL starter is worth to the spread, and quarterback news the engine is pricing (decision 0050)")
    a.set_defaults(func=cmd_qb_value)
    a = sub.add_parser("news-timing", help="the news desk's timing log: quarterback news the engine priced, and whether Pinnacle moved before or after our read")
    a.set_defaults(func=cmd_news_timing)
    a = sub.add_parser("review", help="the weekly self-review: re-fit weights (tracked markets move by themselves) and judge lanes on their dates (decision 0057)")
    a.add_argument("--dry-run", action="store_true", help="print what it would do; change nothing")
    a.set_defaults(func=cmd_review)
    a = sub.add_parser("redteam", help="outside picks you forwarded, graded against Pinnacle's close: a check on them, never an input (decision 0063)")
    a.add_argument("action", nargs="?", choices=["show", "add"], default="show")
    a.add_argument("--source", default="Sharp")
    a.add_argument("--received", help="when you got it, Mountain time, e.g. 2026-12-14T07:00")
    a.add_argument("--sport", choices=["NFL", "College", "NBA"], default="NFL")
    a.add_argument("--team", help="full team name as the line log has it, e.g. 'Chicago Bears'")
    a.add_argument("--market", choices=["side", "total", "prop"], default="total")
    a.add_argument("--side", help="over / under for totals; the team for sides; free text for props")
    a.add_argument("--line", type=float)
    a.add_argument("--price", type=float)
    a.add_argument("--units", type=float)
    a.add_argument("--text", help="the pick as written")
    a.set_defaults(func=cmd_redteam)
    a = sub.add_parser("scorecard", help="the Monday scorecard: each lane against the closing line, its luck range and its verdict date")
    a.set_defaults(func=cmd_scorecard)
    a = sub.add_parser("news", help="every adjustments.yaml entry for upcoming games and whether it counts in the playbook number now")
    a.add_argument("--sport", choices=["NFL", "College", "NBA"])
    a.set_defaults(func=cmd_news)
    a = sub.add_parser("tracker-publish", help="build the live model-picks page (only picks sent to Telegram) and push it to Vercel")
    a.add_argument("--local", action="store_true", help="build the page only, do not publish")
    a.set_defaults(func=cmd_tracker_publish)
    a = sub.add_parser("lock", help='one session owns the code: lock take "why" / lock release / lock (show); decision 0027')
    a.add_argument("action", nargs="?", choices=["take", "release", "show"], default="show")
    a.add_argument("why", nargs="?", default="")
    a.add_argument("--force", action="store_true", help="take over a lock another session holds (only when Kylor says so)")
    a.set_defaults(func=cmd_lock)
    a = sub.add_parser("ready", help="retired as a gate (decision 0027); the old readiness stages, for reference only")
    a.set_defaults(func=cmd_ready)
    a = sub.add_parser("nba-absences", help="does the NBA closing spread already carry who is missing? (writes docs/research/13-...md)")
    a.set_defaults(func=cmd_nba_absences)
    a = sub.add_parser("calib-test", help="walk-forward reliability check of the landing tables (writes docs/research/11a-calibration.md)")
    a.set_defaults(func=cmd_calib)
    a = sub.add_parser("telegram-setup", help="find the chat id and send a test message")
    a.set_defaults(func=cmd_telegram_setup)
    a = sub.add_parser("watch", help='watchlist: add "Kansas State +10", list, remove 3')
    a.add_argument("action", choices=["add", "list", "remove"])
    a.add_argument("text", nargs="*")
    a.set_defaults(func=cmd_watch)
    a = sub.add_parser("bet", help='log a bet by hand: bet add "Kansas State +10 -110 25"')
    a.add_argument("action", choices=["add"])
    a.add_argument("text", nargs="+")
    a.add_argument("--note")
    a.set_defaults(func=cmd_bet_add)
    args = ap.parse_args(argv)
    try:
        return args.func(args)
    except Exception as e:
        from engine.odds.espn import SourceError
        if isinstance(e, (SourceError, ValueError, PermissionError)):
            print(f"FAILED: {e}", file=sys.stderr)
            return 1
        raise


if __name__ == "__main__":
    raise SystemExit(main())
