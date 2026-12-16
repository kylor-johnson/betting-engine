"""Commit what the scheduled jobs write (cards, decisions, adjustments, the generated status page).

The scheduler used to leave these uncommitted all day, so "uncommitted work" could mean a person's or a job's.
Now the job commits its own outputs, by path, so it never sweeps up a person's unfinished edits to src/.
A failure is reported, never fatal, and never retried in a loop.
"""
from __future__ import annotations

import subprocess
from datetime import datetime

from engine import config

PATHS = ["docs/cards", "adjustments.yaml", "docs/lanes/STATUS.md", "docs/lanes/PLAYBOOK-RECORD.md", "docs/lanes/NEWS-PROPS.md", "docs/lanes/TRACKER.md", "docs/lanes/CHECKS.md", "docs/lanes/COLLEGE-OPENERS.md", "docs/lanes/PAPER-LANES.md", "docs/lanes/SELF-REVIEW.md", "docs/leans"]


def _git(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run(["git", *args], cwd=config.ROOT, capture_output=True, text=True, timeout=60)


def commit_generated(label: str = "") -> str:
    """Returns one line saying what happened."""
    if (config.ROOT / ".git" / "index.lock").exists():
        return "Auto-commit skipped: another git command is running (index.lock)."
    from engine import session_lock
    lk = session_lock.held()
    if lk:
        return f"Auto-commit skipped: a session holds the code lock ({lk['session']}); its outputs wait for the next run after it releases."
    try:
        PATHS_NOW = [p for p in PATHS if (config.ROOT / p).exists()]
        dirty = _git("status", "--porcelain", "--", *PATHS_NOW).stdout.strip()
        if not dirty:
            return "Auto-commit: nothing new to commit."
        add = _git("add", "--", *PATHS_NOW)
        if add.returncode:
            return f"Auto-commit failed at add: {add.stderr.strip()[:200]}"
        stamp = datetime.now(config.display_tz(config.load_config())).strftime("%a %b %-d %-I:%M %p MT")
        msg = f"Scheduled run outputs, {stamp}{' (' + label + ')' if label else ''} [automatic commit by the engine]"
        done = _git("commit", "-m", msg, "--", *PATHS_NOW)
        if done.returncode:
            return f"Auto-commit failed: {(done.stderr or done.stdout).strip()[:200]}"
        return "Auto-commit: scheduled-run outputs committed."
    except Exception as e:
        return f"Auto-commit failed: {type(e).__name__}: {e}"


AUTO_MARK = "[automatic commit by the engine]"


def ahead_of_origin() -> str:
    """One line for CHECKS.md (elite plan item 0): how many commits local `main` holds that GitHub's copy does not, and how many of them are
    work rather than scheduled outputs. Read from the last fetched `origin/main`; no network. Information only: it never fails a check,
    because the engine's own outputs are not pushed automatically and the push is Kylor's call. An outside review of the GitHub copy missed
    a day of work on Dec 16 for exactly this reason."""
    try:
        r = _git("log", "--format=%s", "origin/main..main")
        if r.returncode:
            return "GitHub copy: unknown (no origin/main to compare)."
        subjects = [s for s in r.stdout.splitlines() if s.strip()]
        work = [s for s in subjects if AUTO_MARK not in s]
        if not subjects:
            return "GitHub copy: up to date with local main."
        return (f"GitHub copy: local main is {len(subjects)} commits ahead ({len(work)} work, {len(subjects) - len(work)} scheduled "
                "outputs). An outside reader of GitHub does not see them until Kylor pushes.")
    except Exception as e:
        return f"GitHub copy: unknown ({type(e).__name__})."
