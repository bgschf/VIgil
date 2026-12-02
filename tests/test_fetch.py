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
