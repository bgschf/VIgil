from pathlib import Path

import yaml

import scanner.__main__ as cli

ROOT = Path(__file__).resolve().parent.parent


def test_cli_scan_invokes_run_scan(monkeypatch):
    calls = {}
    monkeypatch.setattr(cli, "run_scan", lambda root, client, dmca_dir, now: calls.update(
        root=root, client=client, dmca_dir=dmca_dir, now=now) or {})
    monkeypatch.setenv("GITHUB_TOKEN", "t")
    cli.main(["scan", "--dmca-dir", "some/dmca"])
    assert calls["dmca_dir"] == Path("some/dmca")
    assert calls["client"] is not None
    assert calls["now"].endswith("Z") and len(calls["now"]) == 20


def test_cli_notify_without_token_passes_none(monkeypatch):
    calls = {}
    monkeypatch.setattr(cli, "notify_owners", lambda root, client, site_url, project_repo, now: calls.update(
        client=client, site_url=site_url, project_repo=project_repo) or {})
    monkeypatch.delenv("NOTIFY_TOKEN", raising=False)
    monkeypatch.setenv("SITE_URL", "https://example.test/VIgil")
    monkeypatch.setenv("GITHUB_REPOSITORY", "bgschf/VIgil")
    cli.main(["notify"])
    assert calls == {"client": None, "site_url": "https://example.test/VIgil", "project_repo": "bgschf/VIgil"}


def test_workflow_yaml_valid():
    wf = yaml.safe_load((ROOT / ".github/workflows/scan.yml").read_text(encoding="utf-8"))
    triggers = wf[True] if True in wf else wf["on"]  # PyYAML parses the key `on` as True
    assert "schedule" in triggers and "workflow_dispatch" in triggers
    text = (ROOT / ".github/workflows/scan.yml").read_text(encoding="utf-8")
    assert "secrets.NOTIFY_TOKEN" in text
    assert "actions/deploy-pages" in text
    assert "python -m scanner scan" in text


def test_issue_forms_valid_yaml():
    for name in ("inclusion-request.yml", "dispute-or-removal.yml", "config.yml"):
        data = yaml.safe_load((ROOT / ".github/ISSUE_TEMPLATE" / name).read_text(encoding="utf-8"))
        assert isinstance(data, dict)
    inclusion = yaml.safe_load((ROOT / ".github/ISSUE_TEMPLATE/inclusion-request.yml").read_text(encoding="utf-8"))
    assert inclusion["body"]


def test_site_url_derived_from_repository(monkeypatch):
    calls = {}
    monkeypatch.setattr(cli, "notify_owners", lambda root, client, site_url, project_repo, now: calls.update(
        site_url=site_url) or {})
    monkeypatch.delenv("SITE_URL", raising=False)
    monkeypatch.setenv("GITHUB_REPOSITORY", "bgschf/VIgil")
    cli.main(["notify"])
    assert calls["site_url"] == "https://bgschf.github.io/VIgil"


def test_workflow_rebases_before_push_and_always_commits_log():
    text = (ROOT / ".github/workflows/scan.yml").read_text(encoding="utf-8")
    assert text.count("git pull --rebase") >= 2
    wf = yaml.safe_load(text)
    steps = {s.get("name"): s for s in wf["jobs"]["scan"]["steps"]}
    assert steps["Commit notification log"].get("if") == "always()"
    assert "github.event.repository.name" not in text


def test_cli_sync_unchanged_writes_no_body(monkeypatch, tmp_path, capsys):
    from scanner.sync import SyncResult
    monkeypatch.setattr(cli, "fetch_tracker", lambda: {"efforts": []})
    monkeypatch.setattr(cli, "fetch_lab", lambda: {"builds": {}})
    monkeypatch.setattr(cli, "sync_portwatch", lambda root, tracker, today, lab: SyncResult())
    body = tmp_path / "body.md"
    cli.main(["sync", "--body-file", str(body)])
    assert not body.exists()
    assert "unchanged" in capsys.readouterr().out


def test_cli_sync_error_exits_nonzero(monkeypatch, tmp_path):
    import pytest
    from scanner.sync import SyncError

    def boom():
        raise SyncError("tracker unavailable")

    monkeypatch.setattr(cli, "fetch_tracker", boom)
    with pytest.raises(SystemExit) as exc:
        cli.main(["sync", "--body-file", str(tmp_path / "b.md")])
    assert exc.value.code == 1


def test_sync_workflow_valid():
    text = (ROOT / ".github/workflows/sync.yml").read_text(encoding="utf-8")
    wf = yaml.safe_load(text)
    triggers = wf[True] if True in wf else wf["on"]
    assert "schedule" in triggers and "workflow_dispatch" in triggers
    assert wf["permissions"]["pull-requests"] == "write"
    assert wf["permissions"]["contents"] == "write"
    for needle in ("python -m scanner sync", "gh pr create", "gh pr edit", "sync/portwatch"):
        assert needle in text


def test_sync_workflow_closes_stale_pr():
    text = (ROOT / ".github/workflows/sync.yml").read_text(encoding="utf-8")
    assert "gh pr close sync/portwatch" in text
