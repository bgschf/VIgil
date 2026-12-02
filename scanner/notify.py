"""One-time owner notification Issues. Disabled unless repos.yml sets notifications_enabled: true."""

from __future__ import annotations

import json
from pathlib import Path

from jinja2 import Environment, FileSystemLoader

from scanner.config import load_config
from scanner.fetch import GitHubError
from scanner.report import TEMPLATES_DIR

ISSUE_TITLE = "A VIgil report for this repository is available"


def _body(repo: str, site_url: str, project_repo: str) -> str:
    site = site_url.rstrip("/")
    env = Environment(loader=FileSystemLoader(TEMPLATES_DIR), keep_trailing_newline=True)
    return env.get_template("notify_issue.md.j2").render(
        project_url=f"https://github.com/{project_repo}",
        report_url=f"{site}/repos/{repo}.html",
        methodology_url=f"{site}/methodology.html",
        dispute_url=f"https://github.com/{project_repo}/issues/new?template=dispute-or-removal.yml",
    )


def _record(notified_at, issue_url, error) -> dict:
    return {"notified_at": notified_at, "issue_url": issue_url, "error": error}


def notify_owners(root: Path, client, site_url: str, project_repo: str, now: str) -> dict:
    root = Path(root)
    config = load_config(root / "repos.yml")
    status_path = root / "status.json"
    status = json.loads(status_path.read_text(encoding="utf-8")) if status_path.exists() else {}
    notifications = dict(status.get("notifications") or {})

    if not config.notifications_enabled:
        print("[VIgil] notifications disabled in repos.yml")
        return notifications
    if client is None:
        print("[VIgil] notification skipped: NOTIFY_TOKEN not set")
        return notifications

    for entry in config.repos:
        if not entry.notify or entry.repo in notifications:
            continue
        report_path = root / "reports" / entry.owner / f"{entry.name}.json"
        if not report_path.exists():
            continue
        if json.loads(report_path.read_text(encoding="utf-8")).get("status") != "analyzed":
            continue
        meta = client.get_repo(entry.repo)
        if meta is None:
            continue  # temporarily unavailable; try again on a later run
        if meta.archived:
            notifications[entry.repo] = _record(None, None, "repository is archived")
        elif not meta.has_issues:
            notifications[entry.repo] = _record(None, None, "issues are disabled")
        else:
            try:
                url = client.create_issue(entry.repo, ISSUE_TITLE, _body(entry.repo, site_url, project_repo))
                notifications[entry.repo] = _record(now, url, None)
            except GitHubError as exc:
                notifications[entry.repo] = _record(None, None, exc.reason)
        print(f"[VIgil] {entry.repo}: notification {'sent' if notifications[entry.repo]['issue_url'] else 'not delivered'}")

    status["notifications"] = notifications
    status_path.write_text(json.dumps(status, sort_keys=True, indent=2, ensure_ascii=False) + "\n",
                           encoding="utf-8", newline="\n")
    return notifications
