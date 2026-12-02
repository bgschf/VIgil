"""VIgil command line: python -m scanner {scan,notify,site,methodology}."""

from __future__ import annotations

import argparse
import os
from datetime import datetime, timezone
from pathlib import Path

from scanner.fetch import GitHubClient
from scanner.notify import notify_owners
from scanner.rules import load_rules
from scanner.scan import run_scan
from scanner.site import build_site, write_methodology


def _now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(prog="python -m scanner", description="VIgil scanner")
    sub = parser.add_subparsers(dest="command", required=True)
    scan = sub.add_parser("scan", help="scan every repository in repos.yml and write reports")
    scan.add_argument("--dmca-dir", type=Path, help="local clone of github/dmca")
    sub.add_parser("notify", help="open one-time owner notification Issues (if enabled)")
    site = sub.add_parser("site", help="build the static site")
    site.add_argument("--out", type=Path, default=Path("_site"))
    sub.add_parser("methodology", help="regenerate docs/methodology.md")
    args = parser.parse_args(argv)

    root = Path.cwd()
    if args.command == "scan":
        run_scan(root, GitHubClient(os.environ.get("GITHUB_TOKEN")), args.dmca_dir, _now())
    elif args.command == "notify":
        token = os.environ.get("NOTIFY_TOKEN")
        notify_owners(root, GitHubClient(token) if token else None, os.environ.get("SITE_URL", ""),
                      os.environ.get("GITHUB_REPOSITORY", ""), _now())
    elif args.command == "site":
        build_site(root, args.out, os.environ.get("GITHUB_REPOSITORY", ""))
    elif args.command == "methodology":
        write_methodology(load_rules(root / "rules"), root / "docs" / "methodology.md")


if __name__ == "__main__":
    main()
