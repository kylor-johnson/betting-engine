"""Research 40 addendum 2: how often NFL games land on each exact total, overall and in high-total games, by era, and what half a point is
worth around 53.5 / 54.5. nflverse closing lines and finals, regular season and playoffs. Read-only.

Run: UV_PROJECT_ENVIRONMENT=.venv.nosync uv run python scripts/research40/key_totals.py
"""
import csv
import math
import os
from collections import Counter

PATH = os.path.join(os.path.dirname(__file__), "..", "..", "data.nosync", "raw", "nflverse_games.csv")
games = []
with open(PATH) as fh:
    for r in csv.DictReader(fh):
        if r["total"] in ("", None) or r["total_line"] in ("", None):
            continue
        games.append((int(r["season"]), float(r["total_line"]), int(float(r["total"]))))

ERAS = (("2015-2023 (after the extra-point move)", 2015, 2023), ("2024-2026 (new kickoff rule)", 2024, 2099))


def share(rows, t):
    return sum(1 for g in rows if g[2] == t) / len(rows) if rows else 0.0


print("## Exact-total landing rate, every game\n")
print("| Total | " + " | ".join(e[0] for e in ERAS) + " |")
print("|---|" + "---|" * len(ERAS))
eras = {e[0]: [g for g in games if e[1] <= g[0] <= e[2]] for e in ERAS}
for t in (37, 40, 41, 43, 44, 47, 48, 51, 52, 53, 54, 55, 58):
    print(f"| {t} | " + " | ".join(f"{100 * share(eras[e[0]], t):.1f}%" for e in ERAS) + " |")
print("| games | " + " | ".join(str(len(eras[e[0]])) for e in ERAS) + " |")

print("\n## Games closing 51.5 to 56.5 (where a 53.5 or 54.5 number lives)\n")
print("| Total | " + " | ".join(e[0] for e in ERAS) + " | all since 2015 |")
print("|---|" + "---|" * (len(ERAS) + 1))
hi = {k: [g for g in v if 51.5 <= g[1] <= 56.5] for k, v in eras.items()}
allhi = [g for g in games if g[0] >= 2015 and 51.5 <= g[1] <= 56.5]
for t in (51, 52, 53, 54, 55, 56, 57):
    print(f"| {t} | " + " | ".join(f"{100 * share(hi[e[0]], t):.1f}%" for e in ERAS) + f" | {100 * share(allhi, t):.1f}% |")
print("| games | " + " | ".join(str(len(hi[e[0]])) for e in ERAS) + f" | {len(allhi)} |")
p54 = share(allhi, 54)
se = math.sqrt(p54 * (1 - p54) / len(allhi))
print(f"\nOver 53.5 instead of over 54.5 wins the extra games that land on exactly 54: {100 * p54:.1f}% (luck ±{200 * se:.1f}) of games closing 51.5-56.5.")
print("That is worth that many points of win chance; buying it at 10 cents (-110 to -120) costs 2.1 points (52.4% to 54.5%).")
# over rate in high-total games, by era
for k, v in hi.items():
    o = sum(g[2] > g[1] for g in v)
    u = sum(g[2] < g[1] for g in v)
    print(f"{k}: games closing 51.5-56.5 went over {o}-{u} ({100 * o / max(o + u, 1):.1f}%)")
