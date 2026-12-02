"""Loading and validation of repos.yml."""

from __future__ import annotations

import re
from pathlib import Path

import yaml

from scanner.models import Config, IgnoreRule, RepoEntry

REPO_RE = re.compile(r"^[A-Za-z0-9-]+/[A-Za-z0-9._-]+$")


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
        raise ConfigError(f"invalid repository name: {repo!r} (expected owner/name)")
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


def load_config(path: Path) -> Config:
    data = yaml.safe_load(Path(path).read_text(encoding="utf-8")) or {}
    repos = tuple(_entry(r) for r in data.get("repos") or ())
    seen: set[str] = set()
    for entry in repos:
        key = entry.repo.lower()
        if key in seen:
            raise ConfigError(f"duplicate repository: {entry.repo}")
        seen.add(key)
    return Config(
        max_repo_size_mb=int(data.get("max_repo_size_mb", 1000)),
        repos=repos,
        notifications_enabled=_bool(data.get("notifications_enabled"), False, "notifications_enabled"),
    )
