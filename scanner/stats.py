"""Aggregate numbers across all reports, for the site overview and stats.json."""

from __future__ import annotations

from scanner.models import CATEGORY_KEYS

_NOTICE_RULES = {"DMCA-REPO", "DMCA-PARENT"}  # an owner-only mention does not name this repository's content


def _mentions_notice(report: dict) -> bool:
    return any(f.get("rule_id") in _NOTICE_RULES for f in report.get("findings") or ())


def compute_stats(reports: list[dict]) -> dict:
    analyzed = [r for r in reports if r.get("status") == "analyzed"]
    unavailable = [r for r in reports if r.get("status") == "unavailable"]
    # summary counts already exclude informational rules (see report.build_report)
    with_findings = [r for r in analyzed if any((r.get("summary") or {}).values())]
    return {
        "total": len(reports),
        "analyzed": len(analyzed),
        "unavailable": len(unavailable),
        "error": len(reports) - len(analyzed) - len(unavailable),
        "no_findings": len(analyzed) - len(with_findings),
        "with_findings": len(with_findings),
        "by_category": {key: sum(1 for r in analyzed if (r.get("summary") or {}).get(key, 0) > 0)
                        for key in CATEGORY_KEYS},
        "dmca_mentioned": sum(1 for r in reports if _mentions_notice(r)),
        "unavailable_with_dmca": sum(1 for r in unavailable if _mentions_notice(r)),
    }
