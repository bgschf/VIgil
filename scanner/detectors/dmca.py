"""DMCA notice history detector (DMCA-*), searching a local clone of github/dmca."""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

from scanner.detectors.base import ScanContext, make_finding
from scanner.models import Finding, split_repo

DMCA_BLOB = "https://github.com/github/dmca/blob/master/"
_DATE_RE = re.compile(r"^(\d{4}-\d{2}-\d{2})")
# After a name, allow "/", whitespace, punctuation; a "." only when it does not continue the name.
_NAME_END = r"(?![A-Za-z0-9_-]|\.[A-Za-z0-9_-])"


@dataclass
class DmcaNotice:
    rel: str
    date: str | None
    text: str  # lowercased


class DmcaIndex:
    def __init__(self, notices: list[DmcaNotice]):
        self.notices = notices

    @classmethod
    def load(cls, dmca_dir: Path) -> "DmcaIndex":
        dmca_dir = Path(dmca_dir)
        notices = []
        for path in sorted(dmca_dir.rglob("*.md")):
            rel = path.relative_to(dmca_dir).as_posix()
            if rel.lower() == "readme.md" or rel.startswith(".git/"):
                continue
            m = _DATE_RE.match(path.name)
            text = path.read_text(encoding="utf-8", errors="replace").lower()
            notices.append(DmcaNotice(rel=rel, date=m.group(1) if m else None, text=text))
        return cls(notices)


def _repo_re(full_name: str) -> re.Pattern:
    """URL of the repository: github.com/owner/name, or host/owner/name for other hosts."""
    url = full_name.lower() if split_repo(full_name)[0] else f"github.com/{full_name.lower()}"
    return re.compile(re.escape(url) + r"(?:\.git)?" + _NAME_END)


def detect(ctx: ScanContext) -> list[Finding]:
    if ctx.dmca is None:
        return []
    host, owner, _ = split_repo(ctx.repo)
    owner = owner.lower()
    owner_needle = f"{host or 'github.com'}/{owner}"
    repo_rx = _repo_re(ctx.repo)
    owner_rx = re.compile(re.escape(owner_needle) + r"(?![A-Za-z0-9_-])")
    parent_rx = _repo_re(ctx.parent) if ctx.parent else None
    root = ctx.network_root if ctx.network_root and ctx.network_root.lower() != (ctx.parent or "").lower() else None
    root_rx = _repo_re(root) if root else None

    findings: list[Finding] = []
    for notice in ctx.dmca.notices:
        description = (f"Mentioned in GitHub DMCA notice dated {notice.date or 'unknown date'}: "
                       f"{DMCA_BLOB}{notice.rel}")
        if owner_needle in notice.text:
            if repo_rx.search(notice.text):
                findings.append(make_finding(ctx, "DMCA-REPO", notice.rel, None, None, description))
            elif owner_rx.search(notice.text):
                findings.append(make_finding(ctx, "DMCA-OWNER", notice.rel, None, None, description))
        if parent_rx and parent_rx.search(notice.text):
            findings.append(make_finding(ctx, "DMCA-PARENT", notice.rel, None, None, description))
        elif root_rx and root_rx.search(notice.text):
            findings.append(make_finding(ctx, "DMCA-PARENT", notice.rel, None, None,
                                         f"Fork network root {root} mentioned in GitHub DMCA notice dated "
                                         f"{notice.date or 'unknown date'}: {DMCA_BLOB}{notice.rel}"))
    return findings
