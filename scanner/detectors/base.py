"""Shared input passed to every detector."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import TYPE_CHECKING

from scanner.models import Finding, RepoMeta, safe_text
from scanner.rules import Rules

if TYPE_CHECKING:
    from scanner.detectors.dmca import DmcaIndex


@dataclass(frozen=True)
class ScanContext:
    root: Path | None  # None when the repository could not be cloned
    meta: RepoMeta | None  # None when the repository is unavailable
    repo: str
    parent: str | None
    extra_keywords: tuple[str, ...]
    rules: Rules
    dmca: "DmcaIndex | None"
    network_root: str | None = None  # root of the fork network, when a fork
    commits: tuple[tuple[str, str], ...] = ()  # (sha, message) of the latest commits, newest first


def make_finding(ctx: ScanContext, rule_id: str, path: str | None, line: int | None,
                 file_sha256: str | None, description: str) -> Finding:
    """Build a Finding whose category comes from the rule catalog."""
    return Finding(
        rule_id=rule_id,
        category=ctx.rules.catalog[rule_id].category,
        path=safe_text(path) if path is not None else None,
        line=line,
        file_sha256=file_sha256,
        description=safe_text(description),
    )
