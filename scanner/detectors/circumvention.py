"""Circumvention-related indicators detector (CIRC-*).

Only pattern names are reported, never the matched text.
"""

from __future__ import annotations

import fnmatch
import posixpath
import re

from scanner.detectors.base import ScanContext, make_finding
from scanner.files import is_text, iter_files, read_lines, sha256
from scanner.models import Finding


def _bounded(regex: re.Pattern) -> re.Pattern:
    return re.compile(rf"(?<![A-Za-z0-9])(?:{regex.pattern})(?![A-Za-z0-9])", re.IGNORECASE)


def detect(ctx: ScanContext) -> list[Finding]:
    terms = [(p.name, _bounded(p.regex)) for p in ctx.rules.circ_terms]
    line_patterns = terms + [(p.name, p.regex) for p in ctx.rules.circ_key_formats]
    findings: list[Finding] = []
    seen: set[tuple] = set()

    def add(rule_id, path, line, digest, description):
        key = (rule_id, path, line, description)
        if key not in seen:
            seen.add(key)
            findings.append(make_finding(ctx, rule_id, path, line, digest, description))

    for f in iter_files(ctx.root):
        name = posixpath.basename(f.rel).lower()
        for glob in ctx.rules.circ_keyfiles:
            if fnmatch.fnmatch(name, glob):
                add("CIRC-KEYFILE", f.rel, None, sha256(f), f'Matched key file name pattern "{glob}"')
                break
        for pname, rx in terms:
            if rx.search(f.rel):
                add("CIRC-KEYWORD", f.rel, None, None, f'Matched pattern "{pname}"')
        if not is_text(f):
            continue
        for number, text in read_lines(f):
            for pname, rx in line_patterns:
                if rx.search(text):
                    add("CIRC-KEYWORD", f.rel, number, None, f'Matched pattern "{pname}"')
    return findings
