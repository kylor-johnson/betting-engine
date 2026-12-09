"""Weekly per-input checks (decision 0058; Kylor, Dec 8: "yes do it", after the self-review said inputs were learned only through the
script's overall weight).

Each input inside the game scripts is tested every Monday, on seasons the model never trained on (walk-forward), by taking it out and
putting it back. Two questions, each with a luck range of two standard errors:

1. **Does it make our number closer to the real score?** Per game: squared error without it minus squared error with it.
2. **Does it add anything the closing line doesn't already have?** On the same held-out games: the weight of the input's own
   contribution (our number with it minus without it) on what the close missed (result minus closing line). Above 0 beyond luck = the
   input knows something the market's last number did not. This is the one that matters for betting.

NFL: quarterback value, offense form, defense form, home field, schedule adjustment (2023 on), and forecast wind on totals (2024 on,
day-before forecasts only; outdoor games). NBA: pace, scoring efficiency, home court, back-to-backs (every season after the first two).
College is not covered: its season is over and its script lost walk-forward (research 23); it is due again before the 2027 season.

It reports and flags; it switches nothing off. Taking an input out of a script changes the props and the news desk that read the same
numbers, so that stays a decision note with Kylor's yes (charter drift guard rule 3). A verdict that changes is one Telegram line.
"""
from __future__ import annotations

import math
from datetime import datetime

SCHEMA = """
CREATE TABLE IF NOT EXISTS input_checks (
  looked_utc TIMESTAMP, sport VARCHAR, input VARCHAR, market VARCHAR, n INTEGER, weight DOUBLE, weight_se DOUBLE,
  err_gain DOUBLE, err_luck DOUBLE, market_verdict VARCHAR, number_verdict VARCHAR);
"""

NFL_FIRST_TEST = 2023
NFL_GROUPS = {
    "quarterback value": ("qb_pts",),
    "offense form": ("o_epa", "o_sr", "o_ppd", "o_drives", "o_proe", "o_drives_opp"),
    "defense form": ("d_epa", "d_sr", "d_ppd", "d_drives"),
    "home field": ("home",),
}
NBA_GROUPS = {
    "pace": ("o_poss", "d_poss", "opp_o_poss", "opp_d_poss"),
    "scoring efficiency": ("o_ppp", "d_ppp", "opp_o_ppp", "opp_d_ppp"),
    "home court": ("home",),
    "back-to-backs": ("b2b", "opp_b2b"),
}
MIN_MOVE = 0.1        # points: an input that moves our number less than this on a typical game is "no difference to measure"
MARKETS = {"total": ("own_total", "total", "actual_total"), "side": ("own_margin", "mkt_margin", "actual_margin")}


def _mean_luck(xs: list[float]) -> tuple[float | None, float | None]:
    if len(xs) < 2:
        return None, None
    m = sum(xs) / len(xs)
    sd = math.sqrt(sum((x - m) ** 2 for x in xs) / (len(xs) - 1))
    return m, 2 * sd / math.sqrt(len(xs))


def _weight(xs: list[float], zs: list[float]) -> tuple[float | None, float | None]:
    sxx = sum(x * x for x in xs)
    if len(xs) < 3 or sxx / len(xs) < MIN_MOVE ** 2:      # the input barely moves our number: nothing to weigh
        return None, None
    w = sum(x * z for x, z in zip(xs, zs)) / sxx
    rss = sum((z - w * x) ** 2 for x, z in zip(xs, zs))
    return w, math.sqrt(rss / (len(xs) - 1) / sxx)


def market_verdict(w: float | None, se: float | None) -> str:
    if w is None:
        return "no difference to measure"
    if w - 2 * se > 0:
        return "adds beyond the closing line"
    if w + 2 * se < 0:
        return "points the wrong way against the close"
    return "the close already has it"


def number_verdict(gain: float | None, luck: float | None) -> str:
    if gain is None:
        return "no difference to measure"
    if gain - luck > 0:
        return "makes our number better"
    if gain + luck < 0:
        return "makes our number worse"
    return "no difference beyond luck"


def compare(full: list[dict], without: list[dict], pred: str, mkt: str, act: str) -> dict:
    """Paired comparison on the held-out games both runs priced."""
    wo = {g["game_id"]: g for g in without}
    xs, zs, gains = [], [], []
    for g in full:
        h = wo.get(g["game_id"])
        if h is None:
            continue
        xs.append(g[pred] - h[pred])
        zs.append(g[act] - g[mkt])
        gains.append((h[pred] - g[act]) ** 2 - (g[pred] - g[act]) ** 2)
    w, se = _weight(xs, zs)
    gain, luck = _mean_luck(gains)
    return {"n": len(xs), "weight": w, "weight_se": se, "err_gain": gain, "err_luck": luck,
            "market_verdict": market_verdict(w, se), "number_verdict": number_verdict(gain, luck)}


def nfl() -> list[dict]:
    from engine.models import script
    rows = script.build_features()
    full = script.walk_forward(rows, first_test=NFL_FIRST_TEST)["game"]
    out = []
    for name, group in NFL_GROUPS.items():
        feats = tuple(f for f in script.FEATURES if f not in group)
        wo = script.walk_forward(rows, first_test=NFL_FIRST_TEST, features=feats)["game"]
        out += [{"sport": "NFL", "input": name, "market": m, **compare(full, wo, *keys)} for m, keys in MARKETS.items()]
    wo = script.walk_forward(script.build_features(adjust=False), first_test=NFL_FIRST_TEST)["game"]
    out += [{"sport": "NFL", "input": "schedule adjustment", "market": m, **compare(full, wo, *keys)} for m, keys in MARKETS.items()]
    out.append(nfl_wind())
    return out


def nfl_wind() -> dict:
    """Forecast wind on game totals, outdoor games 2024 on: the slope is fitted on earlier seasons' weather, applied to the day-before
    forecast (research 18: never the weather that happened)."""
    from engine.models import wind_totals as wt
    games = wt.outdoor_games()
    wt.attach_weather(games, forecast=True)
    have = [g for g in games if g.wind is not None]
    xs, zs, gains = [], [], []
    for s in sorted({g.season for g in have if g.season >= 2024}):
        b, k = wt.fit([g for g in have if g.season < s])
        for g in have:
            if g.season == s and g.fwind is not None:
                adj = wt.adjustment(g.fwind, b, k)
                xs.append(adj)
                zs.append(g.actual - g.close)
                gains.append((g.actual - g.close) ** 2 - (g.actual - g.close - adj) ** 2)
    w, se = _weight(xs, zs)
    gain, luck = _mean_luck(gains)
    # here "our number" is the close plus the wind term, so the two questions are the same one asked two ways
    return {"sport": "NFL", "input": "forecast wind", "market": "total", "n": len(xs), "weight": w, "weight_se": se, "err_gain": gain,
            "err_luck": luck, "market_verdict": market_verdict(w, se), "number_verdict": number_verdict(gain, luck)}


def nba() -> list[dict]:
    from engine.models import nba_script
    rows = nba_script.build()
    full = nba_script.walk_forward(rows)["game"]
    out = []
    for name, group in NBA_GROUPS.items():
        feats = tuple(f for f in nba_script.FEATURES if f not in group)
        wo = nba_script.walk_forward(rows, features=feats)["game"]
        out += [{"sport": "NBA", "input": name, "market": m, **compare(full, wo, *keys)} for m, keys in MARKETS.items()]
    return out


def run(con, now: datetime) -> tuple[list[dict], list[dict]]:
    """(every result, the ones whose verdict changed since the last look). A sport that fails to run is one result with its error."""
    con.execute(SCHEMA)
    results = []
    for fn in (nfl, nba):
        try:
            results += fn()
        except Exception as e:      # fail loudly, on the page and in the message, never silently
            results.append({"sport": fn.__name__.upper(), "input": "(check failed to run)", "market": "", "n": 0, "weight": None,
                            "weight_se": None, "err_gain": None, "err_luck": None, "market_verdict": f"{type(e).__name__}: {e}",
                            "number_verdict": ""})
    changed = []
    for r in results:
        last = con.execute("SELECT market_verdict, number_verdict FROM input_checks WHERE sport=? AND input=? AND market=? "
                           "ORDER BY looked_utc DESC LIMIT 1", [r["sport"], r["input"], r["market"]]).fetchone()
        if last is None or last != (r["market_verdict"], r["number_verdict"]):
            changed.append({**r, "was": last})
        con.execute("INSERT INTO input_checks VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                    [now.replace(tzinfo=None), r["sport"], r["input"], r["market"], r["n"], r["weight"], r["weight_se"], r["err_gain"],
                     r["err_luck"], r["market_verdict"], r["number_verdict"]])
    return results, changed


def _w(r: dict) -> str:
    return "n/a" if r["weight"] is None else f"{r['weight']:+.2f} (±{2 * r['weight_se']:.2f})"


def _g(r: dict) -> str:
    return "n/a" if r["err_gain"] is None else f"{r['err_gain']:+.2f} (±{r['err_luck']:.2f})"


def page_lines(results: list[dict]) -> list[str]:
    out = ["## Each input on its own (held-out seasons, every Monday)", "",
           "Each input is taken out of the script and put back, on seasons the model never trained on. \"Adds beyond the closing line\" is "
           "the betting question: the weight of the input's own part of our number on what the close missed (above 0 beyond luck = it knows "
           "something the close did not). \"Our number\" is the squared-error gain per game from having it (above 0 = closer to the real score). "
           "Nothing is switched off by this check; an input that fails is a question to Kylor (decision 0058).", "",
           "| Sport | Input | Market | Held-out games | Against the close: weight | Verdict | Our number: error gain | Verdict |",
           "|---|---|---|---|---|---|---|---|"]
    for r in results:
        out.append(f"| {r['sport']} | {r['input']} | {r['market']} | {r['n']} | {_w(r)} | {r['market_verdict']} | {_g(r)} | {r['number_verdict']} |")
    if not results:
        out.append("| not run yet | | | | | | | |")
    return out


def telegram_lines(changed: list[dict], first_run: bool) -> list[str]:
    if first_run:
        adds = [f"{r['sport']} {r['input']} ({r['market']})" for r in changed if r["market_verdict"] == "adds beyond the closing line"]
        wrong = [f"{r['sport']} {r['input']} ({r['market']})" for r in changed if r["market_verdict"] == "points the wrong way against the close"]
        return [f"• Inputs, first look ({len(changed)} checks): adds beyond the close: {', '.join(adds) or 'none'}; "
                f"points the wrong way: {', '.join(wrong) or 'none'}; the rest the close already has."]
    return [f"• Input {r['sport']} {r['input']} ({r['market']}): now \"{r['market_verdict']}\", our number \"{r['number_verdict']}\" "
            f"(was \"{r['was'][0] if r['was'] else 'not checked'}\"), on {r['n']} held-out games." for r in changed]
