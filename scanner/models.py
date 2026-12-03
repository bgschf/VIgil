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

# Forgejo/Gitea hosts whose repositories can be listed as host/owner/name (design 13). Fixed here so that list data
# can never point the scanner at an arbitrary host.
HOSTED = ("codefloe.com", "codeberg.org")


def split_repo(repo: str) -> tuple[str | None, str, str]:
    """(host or None for GitHub, owner, name)."""
    parts = repo.split("/")
    if len(parts) == 3:
        return parts[0], parts[1], parts[2]
    return None, parts[0], parts[1]


def repo_url(repo: str) -> str:
    host, owner, name = split_repo(repo)
    return f"https://{host or 'github.com'}/{owner}/{name}"


NOT_EVALUATED: list[str] = [
    "Copied snippets",
    "Dependency licenses",
    "Subjective analysis (fair use, etc.)",
]


def safe_text(text: str) -> str:
    """Make text from file names safe to publish: undecodable bytes and control characters become escapes."""
    out = []
    for ch in text:
        code = ord(ch)
        if 0xDC80 <= code <= 0xDCFF:  # byte that was not valid UTF-8 (surrogateescape)
            out.append(f"\\x{code - 0xDC00:02x}")
        elif ch.isprintable():
            out.append(ch)
        else:
            out.append(f"\\u{code:04x}" if 0xD800 <= code <= 0xDFFF else repr(ch)[1:-1])
    return "".join(out)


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
    def host(self) -> str | None:
        return split_repo(self.repo)[0]

    @property
    def owner(self) -> str:
        return split_repo(self.repo)[1]

    @property
    def name(self) -> str:
        return split_repo(self.repo)[2]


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
    source: str | None = None  # root of the fork network, when a fork
