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


def test_get_repo_reads_fork_network_root():
    body = {"full_name": "a/b", "default_branch": "main", "parent": {"full_name": "m/b"},
            "source": {"full_name": "root/b"}}
    meta = client_returning(Resp(200, body=body)).get_repo("a/b")
    assert (meta.parent, meta.source) == ("m/b", "root/b")


def test_clone_fetches_history_without_old_blobs(monkeypatch, tmp_path):
    import subprocess
    from scanner import fetch
    calls = []

    class Done:
        stdout = "abc\n2026-12-01T00:00:00+00:00\n"

    monkeypatch.setattr(subprocess, "run", lambda args, **kw: calls.append(args) or Done())
    fetch.clone("a/b", "main", tmp_path / "d")
    assert calls[0][:2] == ["git", "clone"]
    assert "--filter=blob:none" in calls[0] and calls[0][calls[0].index("--depth") + 1] == "100"


def test_commit_messages_from_real_repository(tmp_path):
    import subprocess
    from scanner.fetch import commit_messages
    repo = tmp_path / "r"
    repo.mkdir()
    git = ["git", "-C", str(repo), "-c", "user.name=t", "-c", "user.email=t@example.com"]
    subprocess.run(["git", "init", "-q", str(repo)], check=True)
    for message in ("first\n\nbody line", "second"):
        subprocess.run(git + ["commit", "-q", "--allow-empty", "-m", message], check=True)
    found = commit_messages(repo)
    assert [m for _, m in found] == ["second", "first\n\nbody line"]
    assert all(len(sha) == 40 for sha, _ in found)
    assert commit_messages(tmp_path / "not-a-repo") == ()
