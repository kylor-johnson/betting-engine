"""Elite plan item 0 (Dec 16): CHECKS.md says how far local main is ahead of GitHub's copy, as information, never as a failing check."""
import subprocess
from datetime import datetime, timezone

from engine import checks, config, gitsync


def _git(root, *a):
    subprocess.run(["git", *a], cwd=root, check=True, capture_output=True)


def _repo(tmp_path):
    origin, local = tmp_path / "origin.git", tmp_path / "local"
    _git(tmp_path, "init", "-q", "--bare", "-b", "main", str(origin))
    _git(tmp_path, "clone", "-q", str(origin), str(local))
    for k, v in (("user.email", "t@example.com"), ("user.name", "t"), ("commit.gpgsign", "false")):
        _git(local, "config", k, v)
    _git(local, "checkout", "-q", "-b", "main")
    _git(local, "commit", "-q", "--allow-empty", "-m", "base")
    _git(local, "push", "-q", "origin", "main")
    return local


def test_ahead_counts_work_and_scheduled_outputs_apart(tmp_path, monkeypatch):
    local = _repo(tmp_path)
    monkeypatch.setattr(config, "ROOT", local)
    assert "up to date" in gitsync.ahead_of_origin()
    _git(local, "commit", "-q", "--allow-empty", "-m", "Decision 9999: something")
    _git(local, "commit", "-q", "--allow-empty", "-m", f"Scheduled run outputs, Wed [automatic commit by the engine]")
    line = gitsync.ahead_of_origin()
    assert "2 commits ahead (1 work, 1 scheduled outputs)" in line


def test_no_origin_is_unknown_not_an_error(tmp_path, monkeypatch):
    plain = tmp_path / "plain"
    plain.mkdir()
    _git(plain, "init", "-q")
    monkeypatch.setattr(config, "ROOT", plain)
    assert gitsync.ahead_of_origin().startswith("GitHub copy: unknown")


def test_checks_markdown_carries_the_line_and_it_never_fails(monkeypatch):
    monkeypatch.setattr(gitsync, "ahead_of_origin", lambda: "GitHub copy: local main is 5 commits ahead (2 work, 3 scheduled outputs).")
    md = checks.markdown([("x", True, "fine")], datetime(2026, 12, 16, 20, tzinfo=timezone.utc), {})
    assert "Not a check: GitHub copy: local main is 5 commits ahead" in md
    assert "**All passing.**" in md
    assert checks.telegram_text([("x", True, "fine")]) is None
