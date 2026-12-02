"""The live side rule replayed on history, with Wagerhouse = the nflverse close at -110 (so the whole edge is handicap, as on the Jaguars
pick). Our number = close + 0.25 x (own - close); a pick = edge >= 3% on the live landing table; CHECK = |own - close| > 3.
Declared before looking: report picks without CHECK (what is staked), picks CHECK holds, and both, by era; then the weights 0.10 and 0.0
as the only other variants (3 variants in all).

Needs wf.py run first (it writes nfl_side_games.json to scratch).
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import common  # noqa: E402

from engine import config, stale  # noqa: E402
from engine.picks.playbook import edge_of  # noqa: E402


def rec(xs):
    w = sum(1 for x in xs if x > 0)
    l = sum(1 for x in xs if x < 0)
    p = sum(1 for x in xs if x == 0)
    n = w + l
    return {"w": w, "l": l, "p": p, "pct": round(w / n, 3) if n else None, "se": round(math.sqrt(.25 / n), 3) if n else None,
            "units_at_-110": round(w * 100 / 110 - l, 1)}


def main():
    g = json.loads((common.SCRATCH / "nfl_side_games.json").read_text())
    ls, _ = stale.landings("NFL", config.load_config())
    out = {}
    for weight in (0.25, 0.10):
        for era, lo, hi in (("2019-22", 2019, 2022), ("2023-26", 2023, 2026)):
            staked, held = [], []
            for x in g:
                if not (lo <= x["season"] <= hi):
                    continue
                mkt = x["spread"]
                ours = mkt + weight * (x["own_margin"] - mkt)
                best = None
                for side in ("home", "away"):
                    try:
                        e, _ = edge_of(ls, -ours, -mkt, side, -110)
                    except ValueError:
                        continue
                    if e >= 0.03 and (best is None or e > best[1]):
                        best = (side, e)
                if not best:
                    continue
                r = (x["actual"] - mkt) * (1 if best[0] == "home" else -1)
                (held if abs(x["own_margin"] - mkt) > 3 else staked).append(r)
            out[f"w={weight} {era}"] = {"staked (no CHECK)": rec(staked), "held by CHECK": rec(held), "all": rec(staked + held)}
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
