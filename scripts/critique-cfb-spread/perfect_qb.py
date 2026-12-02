"""Critique of cfb-spread: upper bound on what a perfect injury feed buys the side number.
Declared variant (one): own margin moved by 4.1 points against any team whose established starter threw no pass in the game (D2 from qb.py).
This uses who played (known only at kickoff), so it is an UPPER bound, not a model. Compare the slope vs the close and the live rule.
usage: perfect_qb.py games.json flags.json"""
import json, math, sys
from engine import stale, config

games = [g for g in json.load(open(sys.argv[1])) if g["fbs"]]
flags = json.load(open(sys.argv[2]))
ls, _ = stale.landings("College", config.load_config())


def run(adj):
    xs, ys, w, l = [], [], 0, 0
    for g in games:
        own = g["own"]
        if adj:
            own -= 4.1 * (flags.get(f"{g['eid']}|{g['home']}") == "D2")
            own += 4.1 * (flags.get(f"{g['eid']}|{g['away']}") == "D2")
        x, y = own - g["close"], g["actual"] - g["close"]
        xs.append(x); ys.append(y)
        if abs(x) > 6:
            continue
        our = g["close"] + 0.25 * x
        for side in ("home", "away"):
            win, push, lose = ls.probs(-our, -g["close"], side)
            if win / (win + lose) - 110 / 210 >= 0.03:
                r = y if side == "home" else -y
                w += r > 0; l += r < 0
    sxx = sum(x * x for x in xs); b = sum(x * y for x, y in zip(xs, ys)) / sxx
    s2 = sum((y - b * x) ** 2 for x, y in zip(xs, ys)) / (len(xs) - 1)
    return f"slope {b:+.3f} (se {math.sqrt(s2 / sxx):.3f}); live rule at the close {w}-{l} ({w / (w + l):.3f})"

print("model as is:          ", run(False))
print("with perfect QB news: ", run(True))
