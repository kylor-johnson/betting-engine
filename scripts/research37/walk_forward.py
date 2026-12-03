"""Research 37 (decision 0056, the news desk's history test). Declared before running:

A. Play chances. Regulars (50%+ of snaps over their last 3 games) on the final injury report, Questionable only (Out/Doubtful are ~0%,
   no-status ~98%: nothing to learn). The desk's table: one chance per cell (last practice x new concussion x played the last game), fitted
   on 2016-2022, shrunk toward the Questionable average with 20 cases. Judged on 2023-2025 by squared error (Brier) against the flat rule
   "Questionable plays 72%" (its 2016-2022 average). Luck range = 2 standard errors of the paired difference.
B. Line move. QB starters on the final report (Questionable, Doubtful or Out) who played the team's last game, 2023-2025, ESPN BET opener
   to close: does (1 - play chance from A's table, Out = 1, Doubtful = 0.97) x the starter's value move the line? Value = research 34's
   flat 3.2 (per-game values are not stored for games the starter played). Slope through the origin, with its luck range.
Usage: uv run python scripts/research37/walk_forward.py <dir with nflverse 2016/2017 injuries and snap counts>
"""
import sys
from statistics import mean
sys.path.insert(0, "src"); sys.path.insert(0, "scripts/direction")
import base_rates as B
from qb_q_line_move import games, se          # noqa: E402  (ESPN BET openers keyed by season/week/team)
from engine.models import openers

K = 20.0
rows = B.c.sql("""SELECT season, game_type, week, team, position, opct3, pr, conc, fresh, played::INT, st FROM rows
                  WHERE pct3 >= 0.5 AND st IN ('Questionable','Doubtful','Out')""").fetchall()
cell = lambda r: (r[6], bool(r[7]), bool(r[8]))
train = [r for r in rows if r[0] <= 2022 and r[10] == "Questionable"]
test = [r for r in rows if r[0] >= 2023 and r[10] == "Questionable"]
flat = mean(r[9] for r in train)
cells = {}
for r in train:
    cells.setdefault(cell(r), []).append(r[9])
table = {k: (sum(v) + K * flat) / (len(v) + K) for k, v in cells.items()}
p = lambda r: table.get(cell(r), flat)
d = [(r[9] - flat) ** 2 - (r[9] - p(r)) ** 2 for r in test]
m = mean(d); s = (sum((x - m) ** 2 for x in d) / (len(d) - 1) / len(d)) ** 0.5
print(f"A. Questionable regulars: train {len(train)} (2016-2022, flat {flat:.3f}), test {len(test)} (2023-2025)")
print(f"   Brier flat {mean((r[9]-flat)**2 for r in test):.4f}, desk table {mean((r[9]-p(r))**2 for r in test):.4f}; gain {m:+.4f} (luck ±{2*s:.4f})")
for k in sorted(table, key=lambda k: -len(cells[k])):
    tt = [r[9] for r in test if cell(r) == k]
    print(f"   {k}: fitted {table[k]:.2f} on {len(cells[k])}; 2023-2025 actual {mean(tt) if tt else float('nan'):.2f} on {len(tt)}")
qb = [r for r in test if r[4] == "QB" and (r[5] or 0) >= 0.6]
if qb:
    dq = [(r[9] - flat) ** 2 - (r[9] - p(r)) ** 2 for r in qb]
    print(f"   QB starters only: {len(qb)} cases, gain {mean(dq):+.4f}")

# B
pairs = []
for r in B.c.sql("""SELECT season, game_type, week, team, pr, conc, fresh, st FROM rows WHERE season >= 2023 AND position = 'QB' AND opct3 >= 0.6
                    AND fresh AND st IN ('Questionable','Doubtful','Out')""").fetchall():
    season, gt, week, team, pr, conc, fresh, st = r
    g = games.get((season, gt == "REG", week, team))
    if not g:
        continue
    l = openers.nfl_lines(g[0])
    if not l or l[0] is None or l[1] is None:
        continue
    sits = {"Out": 1.0, "Doubtful": 0.97}.get(st, 1 - table.get((pr, bool(conc), True), flat))
    pairs.append((sits * 3.2, (l[1] - l[0]) * (1 if g[1] == "home" else -1)))
if pairs:
    sxy = sum(x * y for x, y in pairs); sxx = sum(x * x for x, _ in pairs); b = sxy / sxx
    res = [y - b * x for x, y in pairs]; sb = (sum(e * e for e in res) / (len(pairs) - 1) / sxx) ** 0.5
    print(f"B. QB starters on the final report who played the last game, 2023-2025: {len(pairs)} games")
    print(f"   opener->close move against the team = {b:.2f} x predicted (luck ±{2*sb:.2f}); average predicted {mean(x for x,_ in pairs):.2f}, "
          f"average move {mean(y for _,y in pairs):+.2f}")
