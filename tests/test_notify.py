import json
from dataclasses import replace

import pytest

from scanner.fetch import GitHubError
from scanner.notify import ISSUE_TITLE, notify_owners
from tests.conftest import DEFAULT_META, write

SITE = "https://bgschf.github.io/VIgil"
PROJECT = "bgschf/VIgil"
NOW = "2026-12-02T06:20:00Z"


class FakeClient:
    def __init__(self, metas=None, fail=None):
        self.metas = metas or {}
        self.fail = fail
        self.issues = []
        self.closed = set()  # issue URLs closed by the repository owner

    def get_repo(self, full_name):
        return self.metas.get(full_name, replace(DEFAULT_META, full_name=full_name))

    def find_open_issue(self, full_name, title):
        for i, (repo, issue_title, _) in enumerate(self.issues, start=1):
            url = f"https://github.com/{repo}/issues/{i}"
            if repo.lower() == full_name.lower() and issue_title == title and url not in self.closed:
                return url
        return None

    def create_issue(self, full_name, title, body):
        if self.fail:
            raise GitHubError(self.fail)
        self.issues.append((full_name, title, body))
        return f"https://github.com/{full_name}/issues/{len(self.issues)}"


def setup(root, repos_yaml, enabled=True, reports=None, status=None):
    write(root, "repos.yml", f"notifications_enabled: {str(enabled).lower()}\nrepos:\n{repos_yaml}")
    for name, report in (reports or {}).items():
        write(root, f"reports/{name}.json", json.dumps(report))
    if status is not None:
        write(root, "status.json", json.dumps(status))


ANALYZED = {"status": "analyzed", "findings": [{"rule_id": "ASSET-ROM"}]}
ONE = "  - {repo: acme-dev/widget, added: x}\n"


def status_of(root):
    return json.loads((root / "status.json").read_text())["notifications"]


def test_disabled_globally_creates_and_records_nothing(tmp_path):
    setup(tmp_path, ONE, enabled=False, reports={"acme-dev/widget": ANALYZED}, status={"notifications": {}})
    client = FakeClient()
    assert notify_owners(tmp_path, client, SITE, PROJECT, NOW) == {}
    assert client.issues == []
    assert status_of(tmp_path) == {}


def test_notifies_once(tmp_path):
    setup(tmp_path, ONE, reports={"acme-dev/widget": ANALYZED})
    client = FakeClient()
    notify_owners(tmp_path, client, SITE, PROJECT, NOW)
    notify_owners(tmp_path, client, SITE, PROJECT, "2026-12-03T00:00:00Z")
    assert len(client.issues) == 1
    assert client.issues[0][1] == ISSUE_TITLE
    assert status_of(tmp_path)["acme-dev/widget"] == {
        "notified_at": NOW, "issue_url": "https://github.com/acme-dev/widget/issues/1", "error": None}


def test_skips_without_client(tmp_path):
    setup(tmp_path, ONE, reports={"acme-dev/widget": ANALYZED})
    assert notify_owners(tmp_path, None, SITE, PROJECT, NOW) == {}


def test_archived_recorded_not_retried(tmp_path):
    setup(tmp_path, ONE, reports={"acme-dev/widget": ANALYZED})
    client = FakeClient({"acme-dev/widget": replace(DEFAULT_META, archived=True)})
    notify_owners(tmp_path, client, SITE, PROJECT, NOW)
    client.metas = {}
    notify_owners(tmp_path, client, SITE, PROJECT, NOW)
    assert client.issues == []
    assert status_of(tmp_path)["acme-dev/widget"]["error"] == "repository is archived"


def test_issues_disabled_recorded(tmp_path):
    setup(tmp_path, ONE, reports={"acme-dev/widget": ANALYZED})
    client = FakeClient({"acme-dev/widget": replace(DEFAULT_META, has_issues=False)})
    notify_owners(tmp_path, client, SITE, PROJECT, NOW)
    assert status_of(tmp_path)["acme-dev/widget"]["error"] == "issues are disabled"


def test_api_error_recorded(tmp_path):
    setup(tmp_path, ONE, reports={"acme-dev/widget": ANALYZED})
    notify_owners(tmp_path, FakeClient(fail="GitHub API returned 410"), SITE, PROJECT, NOW)
    rec = status_of(tmp_path)["acme-dev/widget"]
    assert rec == {"notified_at": None, "issue_url": None, "error": "GitHub API returned 410"}


def test_notify_false_skipped(tmp_path):
    setup(tmp_path, "  - {repo: acme-dev/widget, added: x, notify: false}\n", reports={"acme-dev/widget": ANALYZED})
    client = FakeClient()
    notify_owners(tmp_path, client, SITE, PROJECT, NOW)
    assert client.issues == []


def test_unavailable_report_not_notified(tmp_path):
    setup(tmp_path, ONE, reports={"acme-dev/widget": {"status": "unavailable", "findings": []}})
    client = FakeClient()
    notify_owners(tmp_path, client, SITE, PROJECT, NOW)
    assert client.issues == []


def test_body_has_links_and_no_findings(tmp_path):
    setup(tmp_path, ONE, reports={"acme-dev/widget": ANALYZED})
    client = FakeClient()
    notify_owners(tmp_path, client, SITE, PROJECT, NOW)
    body = client.issues[0][2]
    assert f"{SITE}/repos/acme-dev/widget.html" in body
    assert f"{SITE}/methodology.html" in body
    assert "https://github.com/bgschf/VIgil/issues/new?template=dispute-or-removal.yml" in body
    assert "not legal advice" in body
    assert "No action is required" in body
    assert "ASSET-ROM" not in body
    for word in ("infring", "illegal", "violation"):
        assert word not in body.lower()


def test_readded_repo_notified_again_once_earlier_issue_closed(tmp_path):
    setup(tmp_path, ONE, reports={"acme-dev/widget": ANALYZED})
    client = FakeClient()
    notify_owners(tmp_path, client, SITE, PROJECT, NOW)
    client.closed.add("https://github.com/acme-dev/widget/issues/1")
    # run_scan prunes the record when the repo is removed from repos.yml; simulate that
    write(tmp_path, "status.json", json.dumps({"notifications": {}}))
    notify_owners(tmp_path, client, SITE, PROJECT, NOW)
    assert len(client.issues) == 2


def test_open_issue_reused_never_duplicated(tmp_path):
    # The record was lost (re-added repo, or the log commit failed): the issue still open is not opened again.
    setup(tmp_path, ONE, reports={"acme-dev/widget": ANALYZED})
    client = FakeClient()
    notify_owners(tmp_path, client, SITE, PROJECT, NOW)
    for _ in range(3):  # three more daily scans
        write(tmp_path, "status.json", json.dumps({"notifications": {}}))
        notify_owners(tmp_path, client, SITE, PROJECT, "2026-12-03T15:00:00Z")
    assert len(client.issues) == 1
    assert status_of(tmp_path)["acme-dev/widget"] == {
        "notified_at": "2026-12-03T15:00:00Z", "issue_url": "https://github.com/acme-dev/widget/issues/1",
        "error": None}


def test_open_issue_lookup_failure_postpones(tmp_path):
    import requests
    setup(tmp_path, ONE, reports={"acme-dev/widget": ANALYZED})

    class Blind(FakeClient):
        def find_open_issue(self, full_name, title):
            raise requests.ConnectionError("boom")

    client = Blind()
    notify_owners(tmp_path, client, SITE, PROJECT, NOW)
    assert client.issues == [] and "acme-dev/widget" not in status_of(tmp_path)


def test_pauses_between_created_issues(tmp_path):
    setup(tmp_path, TWO, reports={"acme-dev/widget": ANALYZED, "other/repo": ANALYZED})
    pauses = []
    notify_owners(tmp_path, FakeClient(), SITE, PROJECT, NOW, pause=pauses.append)
    assert pauses == [2.0]  # between the two issues, not before the first


TWO = "  - {repo: acme-dev/widget, added: x}\n  - {repo: other/repo, added: x}\n"


def test_network_error_keeps_earlier_records(tmp_path):
    import requests
    setup(tmp_path, TWO, reports={"acme-dev/widget": ANALYZED, "other/repo": ANALYZED})

    class Flaky(FakeClient):
        def get_repo(self, full_name):
            if full_name == "other/repo":
                raise requests.ConnectionError("boom")
            return super().get_repo(full_name)

    client = Flaky()
    notify_owners(tmp_path, client, SITE, PROJECT, NOW)
    recs = status_of(tmp_path)
    assert recs["acme-dev/widget"]["issue_url"]
    assert "other/repo" not in recs  # retried on a later run
    notify_owners(tmp_path, client, SITE, PROJECT, NOW)
    assert len(client.issues) == 1


def test_create_issue_timeout_recorded_not_retried(tmp_path):
    import requests
    setup(tmp_path, ONE, reports={"acme-dev/widget": ANALYZED})

    class Slow(FakeClient):
        def create_issue(self, full_name, title, body):
            raise requests.Timeout("slow")

    notify_owners(tmp_path, Slow(), SITE, PROJECT, NOW)
    rec = status_of(tmp_path)["acme-dev/widget"]
    assert rec["issue_url"] is None and rec["error"] == "request failed (the issue may or may not have been created)"


def test_record_lookup_is_case_insensitive(tmp_path):
    setup(tmp_path, ONE, reports={"acme-dev/widget": ANALYZED},
          status={"notifications": {"Acme-Dev/Widget": {"notified_at": "x", "issue_url": "u", "error": None}}})
    client = FakeClient()
    notify_owners(tmp_path, client, SITE, PROJECT, NOW)
    assert client.issues == []
