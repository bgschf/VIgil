import pytest

from scanner.fetch import GitHubClient, GitHubError


class Resp:
    def __init__(self, status, headers=None, body=None):
        self.status_code = status
        self.headers = headers or {}
        self._body = body or {}
        self.ok = 200 <= status < 300

    def json(self):
        return self._body

    def raise_for_status(self):
        if not self.ok:
            raise RuntimeError(self.status_code)


def client_returning(resp):
    c = GitHubClient(None)
    c.session.get = lambda *a, **k: resp
    return c


def test_404_is_unavailable():
    assert client_returning(Resp(404)).get_repo("a/b") is None


def test_rate_limited_403_raises():
    with pytest.raises(GitHubError):
        client_returning(Resp(403, {"X-RateLimit-Remaining": "0"})).get_repo("a/b")
    with pytest.raises(GitHubError):
        client_returning(Resp(403, body={"message": "You have exceeded a secondary rate limit"})).get_repo("a/b")
    with pytest.raises(GitHubError):
        client_returning(Resp(429)).get_repo("a/b")


def test_plain_403_is_unavailable():
    assert client_returning(Resp(403, {"X-RateLimit-Remaining": "40"}, {"message": "Repository access blocked"})).get_repo("a/b") is None


def test_find_open_issue_matches_own_issue_by_title():
    c = GitHubClient("t")
    calls = []

    def get(url, params=None, timeout=None):
        calls.append((url, params))
        if url.endswith("/user"):
            return Resp(200, body={"login": "vigil-bot"})
        return Resp(200, body=[
            {"title": "Other", "html_url": "u1"},
            {"title": "A VIgil report", "html_url": "u2", "pull_request": {}},
            {"title": "A VIgil report", "html_url": "u3"},
        ])

    c.session.get = get
    assert c.find_open_issue("a/b", "A VIgil report") == "u3"
    assert c.find_open_issue("a/b", "Missing") is None
    assert calls[1][1] == {"state": "open", "creator": "vigil-bot", "per_page": 100}
    assert sum(1 for url, _ in calls if url.endswith("/user")) == 1  # login looked up once


def test_find_open_issue_error_raises():
    c = GitHubClient("t")
    c.session.get = lambda url, params=None, timeout=None: (
        Resp(200, body={"login": "x"}) if url.endswith("/user") else Resp(500))
    with pytest.raises(GitHubError):
        c.find_open_issue("a/b", "t")
