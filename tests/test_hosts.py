"""Repositories on allowlisted Forgejo/Gitea hosts (design §13)."""

import json
import shutil
from pathlib import Path

import pytest

from scanner import fetch
from scanner.config import REPO_RE, ConfigError, load_config
from scanner.fetch import GitHubClient
from scanner.models import repo_url, split_repo
from scanner.notify import notify_owners
from scanner.report import build_report, write_report
from scanner.site import build_site
from scanner.sync import select_repos
from tests.conftest import write

DARNER = "codefloe.com/TrustNo1/Darner"


def test_split_and_url():
    assert split_repo(DARNER) == ("codefloe.com", "TrustNo1", "Darner")
    assert split_repo("acme-dev/widget") == (None, "acme-dev", "widget")
    assert repo_url(DARNER) == "https://codefloe.com/TrustNo1/Darner"
    assert repo_url("acme-dev/widget") == "https://github.com/acme-dev/widget"


@pytest.mark.parametrize("name", [DARNER, "codeberg.org/TrustNo1-Coder/Darner", "codeberg.org/a.b_c/d"])
def test_allowed_hosts(name):
    assert REPO_RE.match(name)


@pytest.mark.parametrize("name", ["evil.example/a/b", "gitlab.com/a/b", "CODEFLOE.COM/a/b", "codefloe.com/a",
                                  "codefloe.com/a/b/c", "a.b/c"])
def test_other_hosts_rejected(name):
    assert not REPO_RE.match(name)


def test_config_accepts_hosted(tmp_path):
    write(tmp_path, "repos.yml", f"repos:\n  - {{repo: {DARNER}, added: 2026-12-02}}\n")
    assert [e.repo for e in load_config(tmp_path / "repos.yml").repos] == [DARNER]
    write(tmp_path, "repos.yml", "repos:\n  - {repo: evil.example/a/b, added: 2026-12-02}\n")
    with pytest.raises(ConfigError):
        load_config(tmp_path / "repos.yml")


def test_sync_accepts_hosted_ids_and_urls():
    tracker = {"efforts": [{"name": "K", "repo": "k/k", "tier": "tracked"}], "tools": [], "flagged": []}
    lab = {"builds": {"d": {"name": "Darner", "repo": DARNER},
                      "c": {"name": "Upstream", "repo": "https://Codeberg.org/TrustNo1-Coder/Darner.git"},
                      "x": {"name": "Elsewhere", "repo": "https://gitlab.com/a/b"}}}
    selected, skipped, _ = select_repos(tracker, lab)
    assert selected[DARNER] == {"portwatch": "lab", "name": "Darner"}
    assert "codeberg.org/TrustNo1-Coder/Darner" in selected
    assert skipped == ["https://gitlab.com/a/b"]


class Resp:
    def __init__(self, status, body):
        self.status_code, self._body, self.ok, self.headers = status, body, 200 <= status < 300, {}

    def json(self):
        return self._body

    def raise_for_status(self):
        pass


def test_hosted_metadata_without_github_token():
    client = GitHubClient("secret-github-token")
    seen = []

    class Session:
        headers = {}

        def get(self, url, timeout=None):
            seen.append(url)
            return Resp(200, {"full_name": "TrustNo1/Darner", "default_branch": "main", "description": "Emu",
                              "topics": ["xbox"], "size": 59532, "archived": False, "has_issues": True,
                              "parent": {"full_name": "Up/Darner"}})

    client.hosted_session = Session()
    client.session.get = lambda *a, **k: pytest.fail("GitHub session used for a hosted repository")
    meta = client.get_repo(DARNER)
    assert seen == ["https://codefloe.com/api/v1/repos/TrustNo1/Darner"]
    assert "Authorization" not in GitHubClient(None).hosted_session.headers
    assert (meta.full_name, meta.parent, meta.license_spdx, meta.topics, meta.size_kb) == (
        DARNER, "codefloe.com/Up/Darner", None, ("xbox",), 59532)


def test_hosted_missing_is_unavailable():
    client = GitHubClient(None)
    client.hosted_session.get = lambda url, timeout=None: Resp(404, {})
    assert client.get_repo(DARNER) is None


def test_clone_url_for_hosted(monkeypatch, tmp_path):
    import subprocess
    calls = []

    class Done:
        stdout = "abc\n2026-12-01T00:00:00+00:00\n"

    monkeypatch.setattr(subprocess, "run", lambda args, **kw: calls.append(args) or Done())
    fetch.clone(DARNER, "main", tmp_path / "d")
    assert "https://codefloe.com/TrustNo1/Darner.git" in calls[0]


def test_hosted_report_paths_and_site(tmp_path):
    root = tmp_path / "project"
    shutil.copytree(Path(__file__).resolve().parent.parent / "rules", root / "rules")
    write_report(build_report(DARNER, "analyzed", [], branch="main",
                              commit={"sha": "abc", "date": "2026-12-01T00:00:00+00:00"}), root / "reports")
    assert (root / "reports" / "codefloe.com" / "TrustNo1" / "Darner.json").exists()
    out = tmp_path / "_site"
    build_site(root, out, "bgschf/VIgil")
    page = (out / "repos" / "codefloe.com" / "TrustNo1" / "Darner.html").read_text(encoding="utf-8")
    assert 'href="https://codefloe.com/TrustNo1/Darner"' in page
    assert 'href="../../../style.css"' in page
    assert f'href="repos/{DARNER}.html"' in (out / "index.html").read_text(encoding="utf-8")


def test_hosted_owner_notification_recorded_not_sent(tmp_path):
    write(tmp_path, "repos.yml", f"notifications_enabled: true\nrepos:\n  - {{repo: {DARNER}, added: x}}\n")
    write(tmp_path, f"reports/{DARNER}.json", json.dumps({"status": "analyzed"}))

    class NoCalls:
        def __getattr__(self, name):
            pytest.fail(f"client.{name} called for a hosted repository")

    records = notify_owners(tmp_path, NoCalls(), "https://x", "bgschf/VIgil", "2026-12-02T00:00:00Z",
                            pause=lambda s: None)
    assert records[DARNER] == {"notified_at": None, "issue_url": None,
                               "error": "owner notification is only available for GitHub repositories"}


def test_hosted_license_file_is_informational(tmp_path, make_ctx):
    from scanner.detectors.license import detect
    write(tmp_path, "LICENSE", "Some license text")
    ctx = make_ctx(tmp_path, {"full_name": DARNER, "license_spdx": None, "license_name": None}, repo=DARNER)
    assert [(f.rule_id, f.path, f.description) for f in detect(ctx)] == [
        ("LIC-INFO", "LICENSE", "License file present; codefloe.com does not report which license it is")]
    (tmp_path / "LICENSE").unlink()
    assert [f.rule_id for f in detect(ctx)] == ["LIC-NONE"]


def test_hosted_page_links_methodology_at_right_depth(tmp_path):
    root = tmp_path / "project"
    shutil.copytree(Path(__file__).resolve().parent.parent / "rules", root / "rules")
    from scanner.models import Finding
    from scanner.rules import load_rules
    finding = Finding("ASSET-ROM", "assets", "a.nes", None, None, "Console ROM")
    write_report(build_report(DARNER, "analyzed", [finding], branch="main",
                              commit={"sha": "abc", "date": "2026-12-01T00:00:00+00:00"},
                              rule_docs=load_rules(root / "rules").catalog), root / "reports")
    build_site(root, tmp_path / "_site", "bgschf/VIgil")
    page = (tmp_path / "_site/repos/codefloe.com/TrustNo1/Darner.html").read_text(encoding="utf-8")
    assert 'href="../../../methodology.html#asset-rom"' in page
