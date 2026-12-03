"""Embedded third-party code detector (VENDOR-*). Holder names are never reported."""

from __future__ import annotations

import fnmatch
import posixpath
import re

from scanner.detectors.base import ScanContext, make_finding
from scanner.files import is_text, iter_files, read_lines, sha256
from scanner.models import Finding, split_repo

_LICENSE_GLOBS = ("license*", "licence*", "copying*", "notice*")
_HEADER_LINES = 30
# A notice must carry "(c)", "©" or a year, so prose like "copyright law" is not counted.
_COPYRIGHT_RE = re.compile(
    r"copyright\s*(?:(?:\(c\)|©)\s*(?:\d{4}(?:\s*[-,]\s*\d{4})*)?|\d{4}(?:\s*[-,]\s*\d{4})*)"
    r"\s*,?\s*(?P<holder>[^\n<>]{2,80})",
    re.IGNORECASE,
)


def _norm(text: str) -> str:
    return re.sub(r"[^a-z0-9]", "", text.lower())


def detect(ctx: ScanContext) -> list[Finding]:
    owner = _norm(split_repo(ctx.repo)[1])
    findings: list[Finding] = []
    for f in iter_files(ctx.root):
        name = posixpath.basename(f.rel).lower()
        is_license_file = any(fnmatch.fnmatch(name, g) for g in _LICENSE_GLOBS)
        at_root = "/" not in f.rel
        if is_license_file:
            if not at_root:
                findings.append(make_finding(ctx, "VENDOR-LICENSE", f.rel, None, sha256(f),
                                             ctx.rules.catalog["VENDOR-LICENSE"].description))
            continue
        if not is_text(f):
            continue
        for number, text in read_lines(f):
            if number > _HEADER_LINES:
                break
            m = _COPYRIGHT_RE.search(text)
            if m and owner not in _norm(m.group("holder")):
                findings.append(make_finding(ctx, "VENDOR-COPYRIGHT", f.rel, number, None,
                                             "Copyright notice naming a holder other than the repository owner"))
                break
    return findings
