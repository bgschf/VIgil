"""Commonly protected file types detector (ASSET-*)."""

from __future__ import annotations

import fnmatch
import posixpath

from scanner.detectors.base import ScanContext, make_finding
from scanner.files import RepoFile, is_text, iter_files, read_head, sha256
from scanner.models import Finding
from scanner.rules import AssetRule

_OFL_MARKER = "sil open font license"
_OFL_NAMES = {"ofl.txt", "ofl.md"}


def _match(rule: AssetRule, f: RepoFile, head: bytes) -> str | None:
    name = posixpath.basename(f.rel).lower()
    if posixpath.splitext(name)[1] in rule.extensions:
        return "extension"
    if any(fnmatch.fnmatch(name, g) for g in rule.names):
        return "name"
    if any(head[off:off + len(sig)] == sig for off, sig in rule.magic):
        return "file signature"
    if rule.path_regex is not None and rule.path_regex.search(f.rel.lower()):
        return "path"
    return None


def _ofl_dirs(files: list[RepoFile]) -> set[str]:
    dirs = set()
    for f in files:
        name = posixpath.basename(f.rel).lower()
        if name in _OFL_NAMES:
            dirs.add(posixpath.dirname(f.rel))
        elif name.startswith(("license", "licence", "copying")) and is_text(f):
            if _OFL_MARKER in f.abs.read_text(encoding="utf-8", errors="replace").lower():
                dirs.add(posixpath.dirname(f.rel))
    return dirs


def detect(ctx: ScanContext) -> list[Finding]:
    files = list(iter_files(ctx.root))
    ofl_dirs: set[str] | None = None
    findings = []
    for f in files:
        head = read_head(f, 64)
        for rule in ctx.rules.assets:
            how = _match(rule, f, head)
            if how is None:
                continue
            description = f"{ctx.rules.catalog[rule.id].title} (matched by {how})"
            if rule.id == "ASSET-FONT":
                if ofl_dirs is None:
                    ofl_dirs = _ofl_dirs(files)
                if posixpath.dirname(f.rel) in ofl_dirs:
                    description += " — an open font license file is present in the same folder"
            findings.append(make_finding(ctx, rule.id, f.rel, None, sha256(f), description))
            break
    return findings
