"""Core data types shared by every part of the scanner."""

from __future__ import annotations

from dataclasses import dataclass

CATEGORIES: list[tuple[str, str]] = [
    ("license", "Project license"),
    ("dmca", "DMCA notice history"),
    ("assets", "Commonly protected file types"),
    ("circumvention", "Circumvention-related indicators"),
    ("vendor", "Embedded third-party code"),
    ("keywords", "Keyword matches"),
]

CATEGORY_KEYS: list[str] = [key for key, _ in CATEGORIES]
CATEGORY_TITLES: dict[str, str] = dict(CATEGORIES)

NOT_EVALUATED: list[str] = [
    "Copied snippets",
    "Dependency licenses",
    "Subjective analysis (fair use, etc.)",
]


@dataclass(frozen=True)
class Finding:
    rule_id: str
    category: str
    path: str | None
    line: int | None
    file_sha256: str | None
    description: str

    def sort_key(self) -> tuple:
        return (
            CATEGORY_KEYS.index(self.category),
            self.rule_id,
            self.path or "",
            self.line or 0,
            self.description,
        )


@dataclass(frozen=True)
class IgnoreRule:
    rule: str
    path: str | None
    reason: str


@dataclass(frozen=True)
class RepoEntry:
    repo: str
    added: str
    issue: int | None = None
    notify: bool = True
    keywords: tuple[str, ...] = ()
    ignore: tuple[IgnoreRule, ...] = ()

    @property
    def owner(self) -> str:
        return self.repo.split("/", 1)[0]

    @property
    def name(self) -> str:
        return self.repo.split("/", 1)[1]


@dataclass(frozen=True)
class Config:
    max_repo_size_mb: int
    repos: tuple[RepoEntry, ...]
    notifications_enabled: bool = False


@dataclass(frozen=True)
class RepoMeta:
    full_name: str
    default_branch: str
    description: str
    topics: tuple[str, ...]
    license_spdx: str | None
    license_name: str | None
    parent: str | None
    size_kb: int
    archived: bool
    has_issues: bool
