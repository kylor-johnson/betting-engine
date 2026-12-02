"""Shared setup for the nfl-spread critique (Dec 2, 2026). Read-only: the QB value cache is redirected to scratch so nothing in data.nosync
is written, and the database is only ever a scratch copy opened read-only."""
from __future__ import annotations

import os
import pickle
from pathlib import Path

SCRATCH = Path(os.environ.get("CRIT_SCRATCH", "/private/tmp/claude-501/-Users-kylorjohnson/8ae9955c-3bd6-4f4f-a0e3-aa559483fc93/scratchpad"))
DB_COPY = SCRATCH / "engine.duckdb"


def patch_cache():
    from engine.models import nfl_qb
    nfl_qb.CACHE = SCRATCH / "nfl_qb_value.json"


def rows(refresh: bool = False):
    """script.build_features() rows, cached in scratch (it takes a few minutes)."""
    p = SCRATCH / "nfl_rows.pkl"
    if p.exists() and not refresh:
        return pickle.loads(p.read_bytes())
    patch_cache()
    from engine.models import script
    r = script.build_features()
    p.write_bytes(pickle.dumps(r))
    return r


def games_csv():
    import csv
    from engine import config
    return {r["game_id"]: r for r in csv.DictReader(open(config.DATA / "raw" / "nflverse_games.csv"))}
