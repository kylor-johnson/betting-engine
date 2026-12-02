"""Critique of cfb-spread: the opener signal by which book's opener (CFBD spreadOpen), walk-forward own numbers from wf_side.py.
Declared: gap 3+ between own and the opener; move to that book's close toward us; record at the open. usage: opener_by_book.py games.json"""
import json, math, sys
from engine.models import college_script as cs

games = {g["eid"]: g for g in json.load(open(sys.argv[1])) if g["fbs"]}
raw = {str(g["id"]): g for g in cs._games()}
for book in ("Bovada", "DraftKings", "ESPN Bet"):
    mv, w, l = [], 0, 0
    for eid, g in games.items():
        ln = next((x for x in raw[eid].get("lines") or [] if x.get("provider") == book), None)
        if not ln or ln.get("spreadOpen") is None or ln.get("spread") is None:
            continue
        op, cl = -float(ln["spreadOpen"]), -float(ln["spread"])
        if abs(op - cl) > 10:
            continue
        gap = g["own"] - op
        if abs(gap) < 3:
            continue
        sg = 1 if gap > 0 else -1
        mv.append((cl - op) * sg)
        r = (g["actual"] - op) * sg
        w += r > 0; l += r < 0
    n = len(mv); m = sum(mv) / n; sd = math.sqrt(sum((x - m) ** 2 for x in mv) / (n - 1))
    print(f"{book}: n={n} move toward us {m:+.2f} (se {sd / math.sqrt(n):.2f}); at the open {w}-{l} ({w / (w + l):.3f}, se {math.sqrt(.25 / (w + l)):.3f})")
