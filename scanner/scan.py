"""Scan orchestration: one report per listed repository, plus status.json."""

from __future__ import annotations

import json
import shutil
import stat
from collections import Counter
from pathlib import Path

from scanner import fetch
from scanner.config import load_config
from scanner.detectors import DETECTORS, UNAVAILABLE_DETECTORS
from scanner.detectors.base import ScanContext
from scanner.detectors.dmca import DmcaIndex
from scanner.models import Finding, IgnoreRule, RepoEntry
from scanner.report import build_report, report_path, write_report
from scanner.rules import Rules, load_rules

MAX_FINDINGS_PER_RULE = 50


def apply_ignores(findings: list[Finding], ignores: tuple[IgnoreRule, ...]
                  ) -> tuple[list[Finding], list[tuple[Finding, str]]]:
    kept, suppressed = [], []
    for finding in findings:
        match = next((i for i in ignores if i.rule == finding.rule_id and
                      (i.path is None or (finding.path or "").startswith(i.path))), None)
        if match:
            suppressed.append((finding, match.reason))
        else:
            kept.append(finding)
    return kept, suppressed


def cap_findings(findings: list[Finding]) -> tuple[list[Finding], dict[str, int]]:
    kept, per_rule, truncated = [], Counter(), Counter()
    for finding in sorted(findings, key=Finding.sort_key):
        per_rule[finding.rule_id] += 1
        if per_rule[finding.rule_id] <= MAX_FINDINGS_PER_RULE:
            kept.append(finding)
        else:
            truncated[finding.rule_id] += 1
    return kept, dict(truncated)


def _rmtree(path: Path) -> None:
    def make_writable(func, p, _exc):  # git pack files are read-only on Windows
        Path(p).chmod(stat.S_IWRITE)
        func(p)
    if path.exists():
        shutil.rmtree(path, onexc=make_writable)


def _run(detectors, ctx: ScanContext) -> list[Finding]:
    return [finding for detect in detectors for finding in detect(ctx)]


def scan_repo(entry: RepoEntry, client, rules: Rules, dmca: DmcaIndex | None, workdir: Path,
              max_size_mb: int, previous: dict | None, today: str) -> dict:
    meta = client.get_repo(entry.repo)
    if meta is None:
        since = (previous or {}).get("unavailable_since") if (previous or {}).get("status") == "unavailable" else None
        ctx = ScanContext(root=None, meta=None, repo=entry.repo, parent=None, extra_keywords=entry.keywords,
                          rules=rules, dmca=dmca)
        findings, _ = apply_ignores(_run(UNAVAILABLE_DETECTORS, ctx), entry.ignore)
        return build_report(entry.repo, "unavailable", findings, reason="repository not found or not public",
                            unavailable_since=since or today, rule_docs=rules.catalog)
    if meta.size_kb > max_size_mb * 1024:
        return build_report(entry.repo, "error", [], reason=f"exceeds size limit of {max_size_mb} MB")

    dest = Path(workdir) / entry.repo.replace("/", "__")
    _rmtree(dest)
    try:
        try:
            sha, date = fetch.clone(entry.repo, meta.default_branch, dest)
        except fetch.CloneError:
            return build_report(entry.repo, "error", [], reason="clone failed")
        ctx = ScanContext(root=dest, meta=meta, repo=entry.repo, parent=meta.parent,
                          extra_keywords=entry.keywords, rules=rules, dmca=dmca, network_root=meta.source,
                          commits=fetch.commit_messages(dest, fetch.HISTORY_DEPTH))
        findings, suppressed = apply_ignores(_run(DETECTORS, ctx), entry.ignore)
        findings, truncated = cap_findings(findings)
    finally:
        _rmtree(dest)
    license_text = f"{meta.license_name} ({meta.license_spdx})" if meta.license_spdx else None
    return build_report(entry.repo, "analyzed", findings, branch=meta.default_branch,
                        commit={"sha": sha, "date": date}, license=license_text,
                        suppressed=suppressed, truncated=truncated, rule_docs=rules.catalog)


def _read_json(path: Path) -> dict | None:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None


def _write_json(path: Path, data: dict) -> None:
    path.write_text(json.dumps(data, sort_keys=True, indent=2, ensure_ascii=False) + "\n",
                    encoding="utf-8", newline="\n")


def _remove_unlisted_reports(reports_dir: Path, listed: set[str]) -> None:
    if not reports_dir.exists():
        return
    for report in reports_dir.rglob("*.json"):
        repo = report.relative_to(reports_dir).as_posix()[:-len(".json")]
        if repo.lower() not in listed:
            report.unlink()
            report.with_suffix(".md").unlink(missing_ok=True)
    for folder in sorted((d for d in reports_dir.rglob("*") if d.is_dir()), key=lambda d: len(d.parts), reverse=True):
        if not any(folder.iterdir()):
            folder.rmdir()


def run_scan(root: Path, client, dmca_dir: Path | None, now: str) -> dict:
    root = Path(root)
    config = load_config(root / "repos.yml", root / "portwatch.yml")
    rules = load_rules(root / "rules")
    dmca = DmcaIndex.load(dmca_dir) if dmca_dir else None
    reports_dir = root / "reports"
    workdir = root / ".work" / "clones"
    workdir.mkdir(parents=True, exist_ok=True)
    status_path = root / "status.json"
    status = _read_json(status_path) or {}

    reports_dir.mkdir(exist_ok=True)
    (reports_dir / ".gitkeep").touch()
    results, errors = {}, {}
    for entry in config.repos:
        previous = _read_json(report_path(reports_dir, entry.repo))
        has_published = (previous or {}).get("status") in ("analyzed", "unavailable")
        try:  # one repository must never stop the run
            report = scan_repo(entry, client, rules, dmca, workdir, config.max_repo_size_mb, previous, now[:10])
            if report["status"] == "error":
                errors[entry.repo] = report["reason"]
            if report["status"] != "error" or not has_published:
                write_report(report, reports_dir)
            # else: keep the last published report; the error is recorded in status.json only
        except Exception as exc:
            print(f"[VIgil] {entry.repo}: unexpected error: {type(exc).__name__}")
            errors[entry.repo] = "unexpected error during analysis"
            if not has_published:
                write_report(build_report(entry.repo, "error", [], reason=errors[entry.repo]), reports_dir)
        results[entry.repo] = "error" if entry.repo in errors else report["status"]
        print(f"[VIgil] {entry.repo}: {results[entry.repo]}")

    listed = {e.repo.lower() for e in config.repos}
    _remove_unlisted_reports(reports_dir, listed)
    notifications = {k: v for k, v in (status.get("notifications") or {}).items() if k.lower() in listed}
    status = {"last_run": now, "results": results, "errors": errors, "notifications": notifications}
    _write_json(status_path, status)
    return status
