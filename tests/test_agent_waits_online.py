"""Dec 3: the 8:15 NFL research run failed on a half-woken Mac (no DNS) and sent a FAILED line; it now waits for internet."""
from engine import poll
from engine.odds.espn import SourceError
from engine.picks import agent

DNS = SourceError("ESPN request failed after 3 tries: https://site.api.espn.com/x (<urlopen error [Errno 8] nodename nor servname provided, or not known>)")


def test_dns_failure_counts_as_network():
    assert poll._network_error(DNS)
    assert not poll._network_error(SourceError("ESPN returned junk: no events"))


def test_wait_online_waits_then_gives_up(monkeypatch):
    calls = iter([False, False, True])
    monkeypatch.setattr(poll, "online", lambda: next(calls))
    slept = []
    assert agent.wait_online(max_seconds=900, step=30, sleep=slept.append) is True
    assert slept == [30, 30]
    monkeypatch.setattr(poll, "online", lambda: False)
    slept.clear()
    assert agent.wait_online(max_seconds=60, step=30, sleep=slept.append) is False
    assert slept == [30, 30]


def test_build_sheet_retries_after_network_comes_back(monkeypatch):
    tries = []

    def build(sport):
        tries.append(sport)
        if len(tries) == 1:
            raise DNS
        return {"games": []}
    monkeypatch.setattr(agent.slate, "build", build)
    monkeypatch.setattr(agent, "wait_online", lambda: True)
    assert agent._build_sheet("NFL") == {"games": []}
    assert tries == ["NFL", "NFL"]


def test_build_sheet_does_not_retry_bad_data(monkeypatch):
    def build(sport):
        raise SourceError("ESPN returned junk: no events")
    monkeypatch.setattr(agent.slate, "build", build)
    monkeypatch.setattr(agent, "wait_online", lambda: (_ for _ in ()).throw(AssertionError("should not wait")))
    try:
        agent._build_sheet("NFL")
        raise AssertionError("should raise")
    except SourceError:
        pass
