"""Shared test setup (elite plan item 2): the suite passes on a fresh clone.

`data.nosync/` is not in git (the CollegeFootballData cache needs Kylor's key, and the NFL file is 2 MB). When the college cache is
missing, the college landing table is a bell curve instead: enough for the tests that only need a table with sensible shape. With the
real data present (Kylor's Mac), nothing here changes anything: the real tables are built as before."""
from __future__ import annotations

import pytest


@pytest.fixture(autouse=True, scope="session")
def _college_landing_without_the_cfbd_cache():
    from engine import stale
    from engine.models import openers
    from engine.picks.pricing import Landing, bell_rows
    if not any(openers.CFBD_CACHE.glob("cfbd_lines_*.json")) and "College" not in stale._CACHE:
        stale._CACHE["College"] = (Landing(bell_rows("spread", 16.0, -45, 45), "spread", window=1.5, min_n=600),
                                   Landing(bell_rows("total", 16.0, 30, 85), "total", window=3.0, min_n=600))
    yield
