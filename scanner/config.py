"""Loading and validation of repos.yml."""

from __future__ import annotations

import re
from pathlib import Path

import yaml

from scanner.models import HOSTED, Config, IgnoreRule, RepoEntry

# owner/name on GitHub, or host/owner/name on an allowlisted Forgejo/Gitea host.
REPO_RE = re.compile(r"^(?:(?:" + "|".join(re.escape(h) for h in HOSTED) + r")/[A-Za-z0-9_.-]+|[A-Za-z0-9-]+)"
                     r"/[A-Za-z0-9._-]+$")


class ConfigError(Exception):
    pass


def _bool(value, default: bool, what: str) -> bool:
    if value is None:
        return default
    if not isinstance(value, bool):
        raise ConfigError(f"{what} must be true or false (without quotes), got {value!r}")
    return value


def _ignore(raw: dict, repo: str) -> IgnoreRule:
    if not isinstance(raw, dict) or not raw.get("rule") or not raw.get("reason"):
        raise ConfigError(f"{repo}: every ignore entry needs 'rule' and 'reason'")
    return IgnoreRule(rule=str(raw["rule"]), path=raw.get("path"), reason=str(raw["reason"]))


def _entry(raw: dict) -> RepoEntry:
    if not isinstance(raw, dict):
        raise ConfigError(f"invalid repository entry: {raw!r}")
    repo = str(raw.get("repo", ""))
    if not REPO_RE.match(repo):
        raise ConfigError(f"invalid repository name: {repo!r} (expected owner/name or host/owner/name)")
    if raw.get("added") is None:
        raise ConfigError(f"{repo}: 'added' is required")
    return RepoEntry(
        repo=repo,
        added=str(raw["added"]),
        issue=raw.get("issue"),
        notify=_bool(raw.get("notify"), True, f"{repo}: notify"),
        keywords=tuple(str(k) for k in raw.get("keywords") or ()),
        ignore=tuple(_ignore(i, repo) for i in raw.get("ignore") or ()),
    )


def _load_entries(path: Path) -> tuple[dict, list[RepoEntry]]:
    data = yaml.safe_load(Path(path).read_text(encoding="utf-8")) or {}
    entries = [_entry(r) for r in data.get("repos") or ()]
    seen: set[str] = set()
    for entry in entries:
        key = entry.repo.lower()
        if key in seen:
            raise ConfigError(f"duplicate repository in {Path(path).name}: {entry.repo}")
        seen.add(key)
    return data, entries


def load_config(path: Path, portwatch_path: Path | None = None) -> Config:
    """repos.yml merged over the generated portwatch.yml; settings come from repos.yml only."""
    data, manual = _load_entries(path)
    merged: dict[str, RepoEntry] = {}
    if portwatch_path is not None and Path(portwatch_path).exists():
        for entry in _load_entries(portwatch_path)[1]:
            merged[entry.repo.lower()] = entry
    for entry in manual:  # a repos.yml entry replaces the PortWatch one in place
        merged[entry.repo.lower()] = entry
    return Config(
        max_repo_size_mb=int(data.get("max_repo_size_mb", 1000)),
        repos=tuple(merged.values()),
        notifications_enabled=_bool(data.get("notifications_enabled"), False, "notifications_enabled"),
    )
