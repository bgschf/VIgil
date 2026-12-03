"""VIgil command line: python -m scanner {scan,notify,site,methodology}."""

from __future__ import annotations

import argparse
import os
import sys
from datetime import datetime, timezone
from pathlib import Path

from scanner.fetch import GitHubClient
from scanner.notify import notify_owners
from scanner.rules import load_rules
from scanner.scan import run_scan
from scanner.site import build_site, write_methodology
from scanner.sync import SyncError, fetch_lab, fetch_tracker, sync_portwatch, pr_body


def _now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _site_url(project_repo: str) -> str:
    """SITE_URL if set, otherwise the default GitHub Pages URL of the project repository."""
    if os.environ.get("SITE_URL"):
        return os.environ["SITE_URL"]
    owner, _, name = project_repo.partition("/")
    return f"https://{owner.lower()}.github.io/{name}"


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(prog="python -m scanner", description="VIgil scanner")
    sub = parser.add_subparsers(dest="command", required=True)
    scan = sub.add_parser("scan", help="scan every repository in repos.yml and write reports")
    scan.add_argument("--dmca-dir", type=Path, help="local clone of github/dmca")
    sub.add_parser("notify", help="open one-time owner notification Issues (if enabled)")
    site = sub.add_parser("site", help="build the static site")
    site.add_argument("--out", type=Path, default=Path("_site"))
    sub.add_parser("methodology", help="regenerate docs/methodology.md")
    sync = sub.add_parser("sync", help="update portwatch.yml from PortWatch VI (tracker and Lab builds)")
    sync.add_argument("--body-file", type=Path, required=True, help="where to write the pull request body")
    args = parser.parse_args(argv)

    root = Path.cwd()
    if args.command == "scan":
        run_scan(root, GitHubClient(os.environ.get("GITHUB_TOKEN")), args.dmca_dir, _now())
    elif args.command == "notify":
        token = os.environ.get("NOTIFY_TOKEN")
        project_repo = os.environ.get("GITHUB_REPOSITORY", "")
        notify_owners(root, GitHubClient(token) if token else None, _site_url(project_repo), project_repo, _now())
    elif args.command == "site":
        build_site(root, args.out, os.environ.get("GITHUB_REPOSITORY", ""))
    elif args.command == "sync":
        try:
            result = sync_portwatch(root, fetch_tracker(), _now()[:10], fetch_lab())
        except SyncError as exc:
            print(f"[VIgil] sync failed: {exc}")
            sys.exit(1)
        if result.changed:
            args.body_file.write_text(pr_body(result), encoding="utf-8")
            print(f"[VIgil] portwatch.yml changed: +{len(result.added)} -{len(result.removed)}")
        else:
            print("[VIgil] portwatch.yml unchanged")
    elif args.command == "methodology":
        write_methodology(load_rules(root / "rules"), root / "docs" / "methodology.md")


if __name__ == "__main__":
    main()
