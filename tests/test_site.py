import json
import shutil
from pathlib import Path

from scanner.models import Finding
from scanner.report import DISCLAIMER, build_report, write_report
from scanner.rules import load_rules
from scanner.site import build_site, write_methodology
from tests.conftest import write

RULES_DIR = Path(__file__).resolve().parent.parent / "rules"
PROJECT = "bgschf/VIgil"


def project(tmp_path, findings=(), status_extra=None):
    root = tmp_path / "project"
    shutil.copytree(RULES_DIR, root / "rules")
    report = build_report("acme-dev/widget", "analyzed", list(findings), branch="main",
                          commit={"sha": "abcdef1234567", "date": "2026-11-30T10:00:00+00:00"},
                          license="MIT License (MIT)")
    write_report(report, root / "reports")
    write_report(build_report("gone/away", "unavailable", [], reason="repository not found or not public",
                              unavailable_since="2026-11-01"), root / "reports")
    status = {"last_run": "2026-12-02T06:17:00Z", "results": {}, "notifications": {}}
    status.update(status_extra or {})
    write(root, "status.json", json.dumps(status))
    return root


def F(path="a.txt"):
    return Finding("ASSET-ROM", "assets", path, None, None, "Console ROM or disc image (matched by extension)")


def test_index_lists_repos_and_disclaimer(tmp_path):
    root = project(tmp_path, [F()])
    out = tmp_path / "_site"
    build_site(root, out, PROJECT)
    index = (out / "index.html").read_text(encoding="utf-8")
    assert DISCLAIMER in index
    assert "acme-dev/widget" in index and "gone/away" in index
    assert 'href="repos/acme-dev/widget.html"' in index
    assert "2026-12-02 06:17 UTC" in index
    assert "issues/new?template=inclusion-request.yml" in index
    assert (out / "style.css").exists()


def test_repo_page_has_history_link(tmp_path):
    root = project(tmp_path, [F()])
    out = tmp_path / "_site"
    build_site(root, out, PROJECT)
    page = (out / "repos/acme-dev/widget.html").read_text(encoding="utf-8")
    assert "https://github.com/bgschf/VIgil/commits/main/reports/acme-dev/widget.json" in page
    assert DISCLAIMER in page
    assert "Not evaluated" in page
    assert '../../methodology.html#asset-rom' in page
    gone = (out / "repos/gone/away.html").read_text(encoding="utf-8")
    assert "Could not be analyzed: repository not found or not public" in gone


def test_repo_page_shows_undelivered_notification(tmp_path):
    root = project(tmp_path, [F()], {"notifications": {"acme-dev/widget": {
        "notified_at": None, "issue_url": None, "error": "issues are disabled"}}})
    out = tmp_path / "_site"
    build_site(root, out, PROJECT)
    page = (out / "repos/acme-dev/widget.html").read_text(encoding="utf-8")
    assert "Owner notification: not delivered (issues are disabled)" in page


def test_methodology_lists_all_rule_ids(tmp_path):
    root = project(tmp_path)
    out = tmp_path / "_site"
    build_site(root, out, PROJECT)
    html = (out / "methodology.html").read_text(encoding="utf-8")
    rules = load_rules(RULES_DIR)
    for rule_id in rules.catalog:
        assert f'id="{rule_id.lower()}"' in html
    md_path = tmp_path / "methodology.md"
    write_methodology(rules, md_path)
    md = md_path.read_text(encoding="utf-8")
    for rule_id in rules.catalog:
        assert f'<a id="{rule_id.lower()}"></a>' in md
    assert DISCLAIMER in md and "Not evaluated" in md


def test_html_escapes_paths(tmp_path):
    root = project(tmp_path, [F("a<b>.txt")])
    out = tmp_path / "_site"
    build_site(root, out, PROJECT)
    page = (out / "repos/acme-dev/widget.html").read_text(encoding="utf-8")
    assert "a&lt;b&gt;.txt" in page
    assert "a<b>.txt" not in page


def test_no_content_leak_in_html(tmp_path, monkeypatch):
    from scanner import fetch
    from scanner.scan import run_scan
    from tests.conftest import DEFAULT_META

    root = tmp_path / "project"
    shutil.copytree(RULES_DIR, root / "rules")
    src = tmp_path / "src"
    write(src, "notes.txt", "keygen leaked SENTINEL_9f3a\n")
    write(src, "lib/x.c", "// Copyright (c) 2020 SENTINEL_9f3a Corp\n")
    write(root, "repos.yml", "repos:\n  - {repo: acme-dev/widget, added: x}\n")

    def _clone(full_name, branch, dest):
        shutil.copytree(src, dest)
        return "abc", "2026-11-30T10:00:00+00:00"

    class Client:
        def get_repo(self, name):
            return DEFAULT_META

    monkeypatch.setattr(fetch, "clone", _clone)
    run_scan(root, Client(), None, now="2026-12-02T00:00:00Z")
    out = tmp_path / "_site"
    build_site(root, out, PROJECT)
    for page in out.rglob("*.html"):
        assert "SENTINEL_9f3a" not in page.read_text(encoding="utf-8")


def test_site_repo_page_shows_legal_context(tmp_path):
    root = tmp_path / "project"
    shutil.copytree(RULES_DIR, root / "rules")
    report = build_report("acme-dev/widget", "analyzed", [F()], branch="main",
                          commit={"sha": "abcdef1234567", "date": "2026-11-30T10:00:00+00:00"},
                          license=None, rule_docs=load_rules(RULES_DIR).catalog)
    write_report(report, root / "reports")
    out = tmp_path / "_site"
    build_site(root, out, PROJECT)
    page = (out / "repos/acme-dev/widget.html").read_text(encoding="utf-8")
    assert "Legal context" in page and "17 U.S.C. §106" in page
    assert "Common remediation" in page
    legal = page.split('<aside class="note note-legal"')[1].split("</aside>")[0]
    assert "Legal context" in legal and "17 U.S.C. §106" in legal
    fix = page.split('<aside class="note note-remediation"')[1].split("</aside>")[0]
    assert "Common remediation" in fix and "If the file is not original" in fix


def test_methodology_lists_legal_basis(tmp_path):
    root = project(tmp_path)
    out = tmp_path / "_site"
    build_site(root, out, PROJECT)
    html = (out / "methodology.html").read_text(encoding="utf-8")
    assert "§1201(a)(2)" in html and "§1202" in html
    md_path = tmp_path / "m.md"
    write_methodology(load_rules(RULES_DIR), md_path)
    md = md_path.read_text(encoding="utf-8")
    assert "> **Legal context:**" in md and "> **Common remediation:**" in md
    assert '<aside class="note note-legal"' in html and '<aside class="note note-remediation"' in html


def test_index_shows_overview_and_note(tmp_path):
    root = project(tmp_path, [F()])
    out = tmp_path / "_site"
    build_site(root, out, PROJECT)
    import re
    index = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", (out / "index.html").read_text(encoding="utf-8")))
    assert "Overview" in index
    assert "2 repositories" in index
    assert "1 analyzed" in index and "1 unavailable" in index
    assert "1 with one or more findings" in index and "0 with no findings" in index
    assert ("“No findings” means these rules found no signals; it is not a statement that a repository is "
            "lawful or free of issues.") in index


def test_index_overview_with_no_reports(tmp_path):
    root = tmp_path / "project"
    shutil.copytree(RULES_DIR, root / "rules")
    out = tmp_path / "_site"
    build_site(root, out, PROJECT)
    assert "0 repositories" in (out / "index.html").read_text(encoding="utf-8")
    assert json.loads((out / "stats.json").read_text(encoding="utf-8"))["total"] == 0


def test_stats_json_written(tmp_path):
    root = project(tmp_path, [F()])
    out = tmp_path / "_site"
    build_site(root, out, PROJECT)
    stats = json.loads((out / "stats.json").read_text(encoding="utf-8"))
    assert stats["total"] == 2 and stats["by_category"]["assets"] == 1
