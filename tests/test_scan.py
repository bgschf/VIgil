import json
import shutil
from dataclasses import replace
from pathlib import Path

import pytest

from scanner import fetch
from scanner.fetch import CloneError
from scanner.models import Finding, IgnoreRule
from scanner.scan import MAX_FINDINGS_PER_RULE, apply_ignores, cap_findings, run_scan
from tests.conftest import DEFAULT_META, write

RULES_DIR = Path(__file__).resolve().parent.parent / "rules"
SENTINEL = "SENTINEL_9f3a"


def f(rule, cat, path, line=None):
    return Finding(rule_id=rule, category=cat, path=path, line=line, file_sha256=None, description="d")


class FakeClient:
    def __init__(self, metas):
        self.metas = metas  # full_name -> RepoMeta | None

    def get_repo(self, full_name):
        return self.metas.get(full_name)


@pytest.fixture
def project(tmp_path):
    """A VIgil project root with real rules and a fake dmca dir."""
    root = tmp_path / "project"
    shutil.copytree(RULES_DIR, root / "rules")
    dmca = tmp_path / "dmca"
    write(dmca, "2025/01/2025-01-01-x.md", "https://github.com/gone/away\n")
    return root, dmca


def set_repos(root, yaml_repos: str):
    (root / "repos.yml").write_text("max_repo_size_mb: 1\nrepos:\n" + yaml_repos, encoding="utf-8")


@pytest.fixture
def fixture_sources(tmp_path):
    """Directories that the fake clone copies from, keyed by repo full name."""
    return {}


@pytest.fixture(autouse=True)
def fake_clone(monkeypatch, fixture_sources):
    calls = []

    def _clone(full_name, branch, dest):
        calls.append(full_name)
        src = fixture_sources.get(full_name)
        if src is None:
            raise CloneError("clone failed")
        shutil.copytree(src, dest)
        return "abcdef1234567890", "2026-11-30T10:00:00+00:00"

    monkeypatch.setattr(fetch, "clone", _clone)
    return calls


def meta(name, **kw):
    return replace(DEFAULT_META, full_name=name, **kw)


def read_report(root, name):
    return json.loads((root / "reports" / f"{name}.json").read_text(encoding="utf-8"))


def test_apply_ignores_prefix_and_rule_wide():
    findings = [f("ASSET-ROM", "assets", "tests/fixtures/a.nes"), f("ASSET-ROM", "assets", "roms/b.nes"),
                f("KW-GLOBAL", "keywords", None)]
    ignores = (IgnoreRule("ASSET-ROM", "tests/fixtures/", "synthetic"), IgnoreRule("KW-GLOBAL", None, "noisy"))
    kept, suppressed = apply_ignores(findings, ignores)
    assert [x.path for x in kept] == ["roms/b.nes"]
    assert [(x.path, reason) for x, reason in suppressed] == [("tests/fixtures/a.nes", "synthetic"), (None, "noisy")]


def test_cap_findings_counts_excess():
    findings = [f("ASSET-MEDIA", "assets", f"m{i:03}.mp3") for i in range(60)]
    kept, truncated = cap_findings(findings)
    assert len(kept) == MAX_FINDINGS_PER_RULE == 50
    assert truncated == {"ASSET-MEDIA": 10}
    assert kept[0].path == "m000.mp3"


def test_scan_repo_analyzed_end_to_end(project, fixture_sources, tmp_path):
    root, dmca = project
    src = tmp_path / "src"
    write(src, "LICENSE", "MIT")
    write(src, "roms/game.nes", b"NES\x1a")
    write(src, "tool.txt", "a keygen\n")
    fixture_sources["acme-dev/widget"] = src
    set_repos(root, "  - {repo: acme-dev/widget, added: 2026-12-02}\n")
    status = run_scan(root, FakeClient({"acme-dev/widget": meta("acme-dev/widget")}), dmca, now="2026-12-02T06:17:00Z")
    r = read_report(root, "acme-dev/widget")
    assert r["status"] == "analyzed"
    assert r["summary"]["assets"] == 1
    assert r["summary"]["circumvention"] == 1
    assert r["analyzed_commit"] == {"sha": "abcdef1234567890", "date": "2026-11-30T10:00:00+00:00"}
    assert (root / "reports/acme-dev/widget.md").exists()
    assert status["results"] == {"acme-dev/widget": "analyzed"}
    assert json.loads((root / "status.json").read_text())["last_run"] == "2026-12-02T06:17:00Z"
    assert not any((root / ".work").rglob("game.nes")), "clone dir must be removed"


def test_unavailable_keeps_since_and_runs_dmca(project):
    root, dmca = project
    set_repos(root, "  - {repo: gone/away, added: 2026-12-02}\n")
    prev = {"status": "unavailable", "unavailable_since": "2026-11-01"}
    write(root, "reports/gone/away.json", json.dumps(prev))
    run_scan(root, FakeClient({}), dmca, now="2026-12-02T06:17:00Z")
    r = read_report(root, "gone/away")
    assert r["status"] == "unavailable"
    assert r["unavailable_since"] == "2026-11-01"
    assert [x["rule_id"] for x in r["findings"]] == ["DMCA-REPO"]


def test_unavailable_since_today_when_newly_gone(project):
    root, dmca = project
    set_repos(root, "  - {repo: gone/away, added: 2026-12-02}\n")
    run_scan(root, FakeClient({}), dmca, now="2026-12-02T06:17:00Z")
    assert read_report(root, "gone/away")["unavailable_since"] == "2026-12-02"


def test_size_limit_error_no_clone(project, fake_clone):
    root, dmca = project
    set_repos(root, "  - {repo: big/repo, added: 2026-12-02}\n")
    run_scan(root, FakeClient({"big/repo": meta("big/repo", size_kb=2048)}), dmca, now="2026-12-02T00:00:00Z")
    r = read_report(root, "big/repo")
    assert r["status"] == "error"
    assert r["reason"] == "exceeds size limit of 1 MB"
    assert fake_clone == []


def test_one_repo_failure_does_not_stop_run(project, fixture_sources, tmp_path):
    root, dmca = project
    src = tmp_path / "src"
    write(src, "README.md", "hi")
    fixture_sources["ok/two"] = src
    set_repos(root, "  - {repo: bad/one, added: x}\n  - {repo: ok/two, added: x}\n")
    client = FakeClient({"bad/one": meta("bad/one"), "ok/two": meta("ok/two")})
    status = run_scan(root, client, dmca, now="2026-12-02T00:00:00Z")
    assert status["results"] == {"bad/one": "error", "ok/two": "analyzed"}
    assert read_report(root, "bad/one")["reason"] == "clone failed"


def test_removed_repo_report_deleted_and_notification_pruned(project):
    root, dmca = project
    write(root, "reports/old/repo.json", "{}")
    write(root, "reports/old/repo.md", "x")
    write(root, "status.json", json.dumps({"notifications": {"old/repo": {"notified_at": "x"},
                                                              "gone/away": {"notified_at": "y"}}}))
    set_repos(root, "  - {repo: gone/away, added: x}\n")
    status = run_scan(root, FakeClient({}), dmca, now="2026-12-02T00:00:00Z")
    assert not (root / "reports/old").exists()
    assert status["notifications"] == {"gone/away": {"notified_at": "y"}}


def test_rerun_byte_identical(project, fixture_sources, tmp_path):
    root, dmca = project
    src = tmp_path / "src"
    write(src, "a.mp3", b"x")
    write(src, "b.txt", "leaked\n")
    fixture_sources["acme-dev/widget"] = src
    set_repos(root, "  - {repo: acme-dev/widget, added: x}\n")
    client = FakeClient({"acme-dev/widget": meta("acme-dev/widget")})
    run_scan(root, client, dmca, now="2026-12-02T00:00:00Z")
    first = {p: p.read_bytes() for p in (root / "reports").rglob("*.*")}
    run_scan(root, client, dmca, now="2026-12-03T00:00:00Z")
    second = {p: p.read_bytes() for p in (root / "reports").rglob("*.*")}
    assert first == second


def test_no_content_leak(project, fixture_sources, tmp_path):
    root, dmca = project
    src = tmp_path / "src"
    write(src, "notes.txt", f"keygen leaked {SENTINEL}\nprocessing_key = {SENTINEL}\n")
    write(src, "lib/x.c", f"// Copyright (c) 2020 {SENTINEL} Corp\n")
    fixture_sources["acme-dev/widget"] = src
    set_repos(root, "  - {repo: acme-dev/widget, added: x}\n")
    run_scan(root, FakeClient({"acme-dev/widget": meta("acme-dev/widget")}), dmca, now="2026-12-02T00:00:00Z")
    r = read_report(root, "acme-dev/widget")
    assert r["summary"]["circumvention"] >= 1 and r["summary"]["vendor"] >= 1 and r["summary"]["keywords"] >= 1
    for p in (root / "reports").rglob("*.*"):
        assert SENTINEL not in p.read_text(encoding="utf-8")


def test_empty_list_creates_reports_dir(project):
    root, dmca = project
    set_repos(root, "  []\n".replace("  []\n", ""))
    (root / "repos.yml").write_text("repos: []\n", encoding="utf-8")
    run_scan(root, FakeClient({}), dmca, now="2026-12-02T00:00:00Z")
    assert (root / "reports/.gitkeep").exists()


def test_error_keeps_previous_report_file(project, fixture_sources, tmp_path):
    root, dmca = project
    src = tmp_path / "src"
    write(src, "a.mp3", b"x")
    fixture_sources["acme-dev/widget"] = src
    set_repos(root, "  - {repo: acme-dev/widget, added: x}\n")
    client = FakeClient({"acme-dev/widget": meta("acme-dev/widget")})
    run_scan(root, client, dmca, now="2026-12-02T00:00:00Z")
    before = (root / "reports/acme-dev/widget.json").read_bytes()
    del fixture_sources["acme-dev/widget"]  # clone now fails
    status = run_scan(root, client, dmca, now="2026-12-03T00:00:00Z")
    assert (root / "reports/acme-dev/widget.json").read_bytes() == before
    assert status["results"]["acme-dev/widget"] == "error"
    assert status["errors"] == {"acme-dev/widget": "clone failed"}


def test_write_failure_does_not_stop_run(project, fixture_sources, tmp_path, monkeypatch):
    import scanner.scan as scan_mod
    root, dmca = project
    src = tmp_path / "src"
    write(src, "README.md", "hi")
    fixture_sources["a/one"] = src
    fixture_sources["b/two"] = src
    set_repos(root, "  - {repo: a/one, added: x}\n  - {repo: b/two, added: x}\n")
    real = scan_mod.write_report

    def flaky(report, reports_dir):
        if report["repo"] == "a/one" and report["status"] == "analyzed":
            raise UnicodeEncodeError("utf-8", "x", 0, 1, "surrogates not allowed")
        real(report, reports_dir)

    monkeypatch.setattr(scan_mod, "write_report", flaky)
    status = run_scan(root, FakeClient({"a/one": meta("a/one"), "b/two": meta("b/two")}), dmca, now="2026-12-02T00:00:00Z")
    assert status["results"]["b/two"] == "analyzed"
    assert status["results"]["a/one"] == "error"


def test_run_scan_uses_portwatch_list(project, fixture_sources, tmp_path):
    root, dmca = project
    src = tmp_path / "src"
    write(src, "README.md", "hi")
    fixture_sources["pw/one"] = src
    (root / "repos.yml").write_text("repos: []\n", encoding="utf-8")
    (root / "portwatch.yml").write_text("repos:\n  - {repo: pw/one, added: x}\n", encoding="utf-8")
    status = run_scan(root, FakeClient({"pw/one": meta("pw/one")}), dmca, now="2026-12-02T00:00:00Z")
    assert status["results"] == {"pw/one": "analyzed"}


def test_commit_messages_reach_keyword_rules(project, fixture_sources, tmp_path, monkeypatch):
    root, dmca = project
    src = tmp_path / "src"
    write(src, "LICENSE", "MIT")
    fixture_sources["acme-dev/widget"] = src
    seen = []

    def messages(dest, limit=100):
        seen.append(limit)
        return (("f" * 40, "Run GTA VI from first boot"),)

    monkeypatch.setattr(fetch, "commit_messages", messages)
    set_repos(root, "  - {repo: acme-dev/widget, added: 2026-12-02}\n")
    run_scan(root, FakeClient({"acme-dev/widget": meta("acme-dev/widget")}), dmca, now="2026-12-02T06:17:00Z")
    descriptions = [x["description"] for x in read_report(root, "acme-dev/widget")["findings"]]
    assert 'Matched keyword "GTA VI" in 1 of the last 1 commit messages (latest fffffff)' in descriptions
    assert seen == [100]


def test_hosted_repo_scanned_and_stale_hosted_report_removed(project, fixture_sources, tmp_path):
    root, dmca = project
    src = tmp_path / "src"
    write(src, "LICENSE", "MIT")
    fixture_sources["codefloe.com/TrustNo1/Darner"] = src
    write(root, "reports/codeberg.org/old/gone.json", "{}")
    set_repos(root, "  - {repo: codefloe.com/TrustNo1/Darner, added: 2026-12-02}\n")
    client = FakeClient({"codefloe.com/TrustNo1/Darner": meta("codefloe.com/TrustNo1/Darner")})
    status = run_scan(root, client, dmca, now="2026-12-02T06:17:00Z")
    assert status["results"] == {"codefloe.com/TrustNo1/Darner": "analyzed"}
    assert read_report(root, "codefloe.com/TrustNo1/Darner")["status"] == "analyzed"
    assert not (root / "reports" / "codeberg.org").exists()
