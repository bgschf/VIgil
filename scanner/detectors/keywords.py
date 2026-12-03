"""Keyword detector (KW-*). Reports the configured keyword, never the surrounding text."""

from __future__ import annotations

import re

from scanner.detectors.base import ScanContext, make_finding
from scanner.files import is_text, iter_files, read_lines
from scanner.models import Finding


def _keywords(ctx: ScanContext) -> list[tuple[str, str, re.Pattern]]:
    taken = {k.lower() for k in ctx.extra_keywords}  # repository keywords win over every group
    entries = []
    for rule_id, group in ctx.rules.keyword_groups:
        for keyword in group:
            if keyword.lower() not in taken:  # a keyword in two groups reports under the first only
                taken.add(keyword.lower())
                entries.append((rule_id, keyword))
    entries += [("KW-REPO", k) for k in ctx.extra_keywords]
    return [(rule, kw, re.compile(rf"(?<!\w){re.escape(kw)}(?!\w)", re.IGNORECASE)) for rule, kw in entries]


def detect(ctx: ScanContext) -> list[Finding]:
    keywords = _keywords(ctx)
    findings: list[Finding] = []

    def check(text: str, path: str | None, line: int | None, suffix: str = ""):
        for rule, kw, rx in keywords:
            if rx.search(text):
                findings.append(make_finding(ctx, rule, path, line, None, f'Matched keyword "{kw}"{suffix}'))

    if ctx.meta is not None:
        check(ctx.meta.description or "", None, None, " in repository description")
        for rule, kw, rx in keywords:  # topics are checked one by one, reported once per keyword
            if any(rx.search(t) for t in ctx.meta.topics):
                findings.append(make_finding(ctx, rule, None, None, None,
                                             f'Matched keyword "{kw}" in repository topics'))
    for rule, kw, rx in keywords:  # one finding per keyword; message text is never published
        hits = [sha for sha, message in ctx.commits if rx.search(message)]
        if hits:
            findings.append(make_finding(
                ctx, rule, None, None, None,
                f'Matched keyword "{kw}" in {len(hits)} of the last {len(ctx.commits)} commit messages '
                f"(latest {hits[0][:7]})"))
    for f in iter_files(ctx.root):
        check(f.rel, f.rel, None)
        if is_text(f):
            for number, text in read_lines(f):
                check(text, f.rel, number)
    return findings
