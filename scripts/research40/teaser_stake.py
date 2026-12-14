"""Research 40 addendum: how big should an underdog teaser ticket be? Kelly sizing on the leg rate, taken at its pessimistic end
(two standard errors below history + live), then a simulation of the NFL 10-unit stop. Read-only, no data written.

Run: UV_PROJECT_ENVIRONMENT=.venv.nosync uv run python scripts/research40/teaser_stake.py
"""
import math
import random

W, L = 352 + 10, 95 + 2          # underdog legs: nflverse 2015-2026 (pushes as losses) + live since Nov 23
B = 100 / 110                    # 2-team 6-point at -110 pays 0.909 per unit risked


def kelly(p_leg):
    p = p_leg * p_leg
    return (B * p - (1 - p)) / B, p


p_hat = W / (W + L)
se = math.sqrt(p_hat * (1 - p_hat) / (W + L))
print(f"Leg rate {p_hat:.3f} on {W + L} legs, luck ±{2 * se:.3f}; break-even {math.sqrt(1 / (1 + B)):.3f}")
for lab, pl in (("history + live", p_hat), ("pessimistic (2 SE below)", p_hat - 2 * se), ("2023-26 era only, 2 SE below", 0.798 - 2 * math.sqrt(.798 * .202 / 203))):
    f, p = kelly(pl)
    print(f"  {lab}: leg {pl:.3f}, ticket wins {p:.3f}, return {p * (1 + B) - 1:+.1%}, full Kelly {f:.1%} of bankroll, quarter {f / 4:.1%}, half {f / 2:.1%}")

random.seed(40)
print("\nNFL stop (-10 units from live_since) and the season's spread, 20,000 runs:")
for pl_lab, pl in (("history", p_hat), ("pessimistic", p_hat - 2 * se), ("break-even (no edge)", math.sqrt(1 / (1 + B)))):
    for stake in (1.0, 1.5, 2.0):
        for n in (12, 30):
            trips, ends = 0, []
            for _ in range(20000):
                bank, low = 0.0, 0.0
                for _ in range(n):
                    win = random.random() < pl and random.random() < pl
                    bank += stake * B if win else -stake
                    low = min(low, bank)
                trips += low <= -10
                ends.append(bank)
            ends.sort()
            print(f"  {pl_lab:22s} {stake:.1f} u x {n:2d} tickets: average {sum(ends) / len(ends):+5.1f} u, middle 90% {ends[1000]:+5.1f} to {ends[19000]:+5.1f} u, stop trips {trips / 200:.1f}%")
