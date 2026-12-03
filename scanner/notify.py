"""One-time owner notification Issues. Disabled unless repos.yml sets notifications_enabled: true.

A repository never gets a second VIgil issue while one is open, even if the local record is lost.
"""

from __future__ import annotations

import json
import time
from pathlib import Path

import requests
from jinja2 import Environment, FileSystemLoader

from scanner.config import load_config
from scanner.fetch import GitHubError
from scanner.report import TEMPLATES_DIR, report_path

ISSUE_TITLE = "A VIgil report for this repository is available"
# Seconds between created issues: GitHub asks clients to space out content-creating requests.
PAUSE_BETWEEN_ISSUES = 2.0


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


def notify_owners(root: Path, client, site_url: str, project_repo: str, now: str, pause=time.sleep) -> dict:
    root = Path(root)
    config = load_config(root / "repos.yml", root / "portwatch.yml")
    status_path = root / "status.json"
    status = json.loads(status_path.read_text(encoding="utf-8")) if status_path.exists() else {}
    notifications = dict(status.get("notifications") or {})

    if not config.notifications_enabled:
        print("[VIgil] notifications disabled in repos.yml")
        return notifications
    if client is None:
        print("[VIgil] notification skipped: NOTIFY_TOKEN not set")
        return notifications

    def save() -> None:  # after every record, so a later failure cannot cause a repeated notice
        status["notifications"] = notifications
        status_path.write_text(json.dumps(status, sort_keys=True, indent=2, ensure_ascii=False) + "\n",
                               encoding="utf-8", newline="\n")

    created = 0
    for entry in config.repos:
        if not entry.notify or entry.repo.lower() in {k.lower() for k in notifications}:
            continue
        path = report_path(root / "reports", entry.repo)
        if not path.exists():
            continue
        if json.loads(path.read_text(encoding="utf-8")).get("status") != "analyzed":
            continue
        if entry.host:  # issues are opened through the GitHub API only
            notifications[entry.repo] = _record(None, None, "owner notification is only available for GitHub repositories")
            save()
            continue
        try:
            meta = client.get_repo(entry.repo)
        except (GitHubError, requests.RequestException):
            meta = None
        if meta is None:
            print(f"[VIgil] {entry.repo}: notification postponed (repository metadata unavailable)")
            continue  # nothing was sent; try again on a later run
        if meta.archived:
            notifications[entry.repo] = _record(None, None, "repository is archived")
        elif not meta.has_issues:
            notifications[entry.repo] = _record(None, None, "issues are disabled")
        else:
            try:
                existing = client.find_open_issue(entry.repo, ISSUE_TITLE)
            except (GitHubError, requests.RequestException):
                print(f"[VIgil] {entry.repo}: notification postponed (could not check for an open VIgil issue)")
                continue  # never risk a duplicate; try again on a later run
            if existing:
                notifications[entry.repo] = _record(now, existing, None)
                save()
                print(f"[VIgil] {entry.repo}: VIgil issue already open, not opening another")
                continue
            if created:
                pause(PAUSE_BETWEEN_ISSUES)
            created += 1
            try:
                url = client.create_issue(entry.repo, ISSUE_TITLE, _body(entry.repo, site_url, project_repo))
                notifications[entry.repo] = _record(now, url, None)
            except GitHubError as exc:
                notifications[entry.repo] = _record(None, None, exc.reason)
            except requests.RequestException:
                notifications[entry.repo] = _record(
                    None, None, "request failed (the issue may or may not have been created)")
        save()
        print(f"[VIgil] {entry.repo}: notification {'sent' if notifications[entry.repo]['issue_url'] else 'not delivered'}")

    save()
    return notifications
