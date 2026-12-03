"""Project license detector (LIC-*)."""

from __future__ import annotations

import fnmatch

from scanner.detectors.base import ScanContext, make_finding
from scanner.models import Finding, split_repo

_LICENSE_GLOBS = ("license*", "licence*", "copying*")


def _root_license_file(ctx: ScanContext) -> str | None:
    names = sorted(p.name for p in ctx.root.iterdir() if p.is_file())
    for name in names:
        if any(fnmatch.fnmatch(name.lower(), g) for g in _LICENSE_GLOBS):
            return name
    return None


def detect(ctx: ScanContext) -> list[Finding]:
    spdx = ctx.meta.license_spdx
    path = _root_license_file(ctx)
    host = split_repo(ctx.repo)[0]
    if host and path:  # Forgejo/Gitea do not identify licenses, so "not recognized" would not be true
        return [make_finding(ctx, "LIC-INFO", path, None, None,
                             f"License file present; {host} does not report which license it is")]
    if spdx and spdx != "NOASSERTION":
        return [make_finding(ctx, "LIC-INFO", path, None, None,
                             f"Detected license: {ctx.meta.license_name} ({spdx})")]
    if spdx == "NOASSERTION" or path:
        return [make_finding(ctx, "LIC-UNRECOGNIZED", path, None, None,
                             ctx.rules.catalog["LIC-UNRECOGNIZED"].description)]
    return [make_finding(ctx, "LIC-NONE", None, None, None, ctx.rules.catalog["LIC-NONE"].description)]
