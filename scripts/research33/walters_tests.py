"""Research 33 addendum 2: two Billy Walters principles never tested in this engine. Pre-registered, no tuning; every variant printed.

Usage: python3 scripts/research33/walters_tests.py /path/to/nflverse_games.csv /path/to/cfbd_dir

W1 (Walters, research 01 line 25: "upgrade a team that just lost by 19 or more"): bet that team in its next game of the same season,
   against the closing spread. NFL 2015-2026 (nflverse closing lines), college 2021-2026 (CFBD, first provider with a spread, FBS vs FBS).
W2 (Walters, research 14a 1.6: "bet favorites early and underdogs late"): college 2021-2026, provider lines with both an opening and a
   closing spread. (a) average move of the favorite's spread from open to close; (b) favorite against the OPENING number;
   (c) underdog against the CLOSING number. Needs 52.4% at -110. Luck = 2 SE.
"""
import csv
import glob
import json
import math
import sys
from collections import defaultdict


def rec(xs, label):
    w = sum(xs); n = len(xs)
    r = w / n
    print(f"{label}: {w}-{n-w}, {r:.1%} (luck ±{200*math.sqrt(r*(1-r)/n):.1f}), needs 52.4%")


def nfl_w1(path):
    games = defaultdict(list)
    for r in csv.DictReader(open(path)):
        if r["game_type"] != "REG" or r["result"] in ("", None) or r["spread_line"] in ("", None) or int(r["season"]) < 2015:
            continue
        res, sl = float(r["result"]), float(r["spread_line"])     # res = home - away; home favoured by sl
        for team, margin, spread in ((r["home_team"], res, -sl), (r["away_team"], -res, sl)):
            games[(r["season"], team)].append((int(r["week"]), margin, spread))
    out = []
    for gs in games.values():
        gs.sort()
        for prev, nxt in zip(gs, gs[1:]):
            if prev[1] <= -19:
                x = nxt[1] + nxt[2]
                if x != 0:
                    out.append(1 if x > 0 else 0)
    rec(out, "W1 NFL, next game after losing by 19+, ATS at the close")


def cfb_games(d):
    rows = []
    for f in sorted(glob.glob(f"{d}/cfbd_lines_*.json")):
        for g in json.load(open(f)):
            if g.get("homeScore") is None or g.get("homeClassification") != "fbs" or g.get("awayClassification") != "fbs":
                continue
            rows.append(g)
    return rows


def cfb_w1(rows):
    games = defaultdict(list)
    for g in rows:
        ln = next((l for l in g["lines"] if l.get("spread") is not None), None)
        if ln is None:
            continue
        m = g["homeScore"] - g["awayScore"]
        sp = ln["spread"]                       # home spread
        key = (g["startDate"], g["id"])
        games[(g["season"], g["homeTeam"])].append((key, m, sp))
        games[(g["season"], g["awayTeam"])].append((key, -m, -sp))
    out = []
    for gs in games.values():
        gs.sort()
        for prev, nxt in zip(gs, gs[1:]):
            if prev[1] <= -19:
                x = nxt[1] + nxt[2]
                if x != 0:
                    out.append(1 if x > 0 else 0)
    rec(out, "W1 College, next game after losing by 19+, ATS at the close")


def cfb_w2(rows):
    moves, fav_open, dog_close = [], [], []
    for g in rows:
        ln = next((l for l in g["lines"] if l.get("spread") is not None and l.get("spreadOpen") is not None), None)
        if ln is None or ln["spreadOpen"] == 0:
            continue
        o, c = ln["spreadOpen"], ln["spread"]      # home spreads
        m = g["homeScore"] - g["awayScore"]
        fav_home = o < 0
        moves.append((o - c) if fav_home else (c - o))          # + = moved toward the favourite
        # favourite at the opening number
        x = (m + o) if fav_home else (-m - o)
        if x != 0:
            fav_open.append(1 if x > 0 else 0)
        # underdog at the closing number (underdog by the opener)
        y = (-m - c) if fav_home else (m + c)
        if y != 0:
            dog_close.append(1 if y > 0 else 0)
    n = len(moves); mu = sum(moves) / n; sd = math.sqrt(sum((v - mu) ** 2 for v in moves) / (n - 1))
    print(f"W2a College, favourite's spread move open->close: {mu:+.2f} points on {n} (luck ±{2*sd/math.sqrt(n):.2f})")
    rec(fav_open, "W2b College, favourite at the OPENING number")
    rec(dog_close, "W2c College, underdog at the CLOSING number")


if __name__ == "__main__":
    nfl_w1(sys.argv[1])
    rows = cfb_games(sys.argv[2])
    cfb_w1(rows)
    cfb_w2(rows)
