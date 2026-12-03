"""Report data and its Markdown/JSON files.

Reports never contain the run timestamp, so they only change when findings or the analyzed commit change.
"""

from __future__ import annotations

import json
import re
from collections import defaultdict
from dataclasses import asdict
from pathlib import Path

from jinja2 import Environment, FileSystemLoader, StrictUndefined

from scanner.models import CATEGORIES, CATEGORY_KEYS, NOT_EVALUATED, Finding, safe_text

SCHEMA_VERSION = 2
TEMPLATES_DIR = Path(__file__).resolve().parent.parent / "templates"
DISCLAIMER = (
    "Notice: automated static analysis. This report describes signals that were found; "
    "it is not a judgment about legality and not legal advice. "
    "Legal references are general context about U.S. law, not an assessment of this repository."
)


def summary_label(count: int) -> str:
    if count == 0:
        return "Nothing found"
    return "1 finding" if count == 1 else f"{count} findings"


def build_report(repo: str, status: str, findings: list[Finding], *, reason: str | None = None,
                 unavailable_since: str | None = None, branch: str | None = None,
                 commit: dict | None = None, license: str | None = None,
                 suppressed: list[tuple[Finding, str]] = (), truncated: dict[str, int] | None = None,
                 rule_docs: dict | None = None) -> dict:
    findings = sorted(findings, key=Finding.sort_key)
    truncated = dict(sorted((truncated or {}).items()))
    rule_docs = rule_docs or {}
    informational = {rule_id for rule_id, doc in rule_docs.items() if doc.informational}
    summary = {key: 0 for key in CATEGORY_KEYS}
    rule_category = {}
    for finding in findings:
        rule_category[finding.rule_id] = finding.category
        if finding.rule_id not in informational:
            summary[finding.category] += 1
    for rule_id, extra in truncated.items():
        if rule_id not in informational:
            summary[rule_category[rule_id]] += extra
    return {
        "schema_version": SCHEMA_VERSION,
        "repo": repo,
        "status": status,
        "reason": reason,
        "unavailable_since": unavailable_since,
        "branch": branch,
        "analyzed_commit": commit,
        "license": license,
        "summary": summary,
        "not_evaluated": list(NOT_EVALUATED),
        "findings": [asdict(x) for x in findings],
        "suppressed": [{**asdict(x), "reason": why} for x, why in sorted(suppressed, key=lambda p: p[0].sort_key())],
        "truncated": truncated,
        "rules": _rule_texts(rule_docs, [f.rule_id for f in findings] + [f.rule_id for f, _ in suppressed]),
    }


def _rule_texts(rule_docs: dict, rule_ids: list[str]) -> dict:
    return {
        rule_id: {"title": doc.title, "legal_basis": doc.legal_basis, "remediation": doc.remediation,
                  "informational": doc.informational}
        for rule_id in sorted(set(rule_ids)) if (doc := rule_docs.get(rule_id)) is not None
    }


def md_code(text: str) -> str:
    """A Markdown code span that the text cannot break out of."""
    text = safe_text(text)
    longest = max((len(run) for run in re.findall(r"`+", text)), default=0)
    fence = "`" * (longest + 1)
    return f"{fence} {text} {fence}" if longest else f"{fence}{text}{fence}"


def _env() -> Environment:
    env = Environment(loader=FileSystemLoader(TEMPLATES_DIR), undefined=StrictUndefined,
                      keep_trailing_newline=True, trim_blocks=True, lstrip_blocks=True)
    env.globals.update(summary_label=summary_label, DISCLAIMER=DISCLAIMER)
    env.filters["md_code"] = md_code
    return env


def view_model(report: dict) -> dict:
    """Group a report's findings by category, then by rule (shared by the Markdown and the site)."""
    texts = report.get("rules") or {}
    by_rule: dict[str, list[dict]] = defaultdict(list)
    for finding in report["findings"]:
        by_rule[finding["rule_id"]].append(finding)
    sections = []
    for key, title in CATEGORIES:
        rules = []
        for rule_id, findings in by_rule.items():
            if findings[0]["category"] != key:
                continue
            doc = texts.get(rule_id, {})
            extra = report["truncated"].get(rule_id, 0)
            rules.append({
                "id": rule_id,
                "title": doc.get("title") or rule_id,
                "legal_basis": doc.get("legal_basis"),
                "remediation": doc.get("remediation"),
                "informational": doc.get("informational") is True,
                "count": len(findings) + extra,
                "findings": findings,
                "truncated": extra,
            })
        if rules:
            sections.append({"key": key, "title": title, "rules": rules})
    # Relative path from the report (or its page) back to the root: one level per part of the repository id.
    up = "../" * (report["repo"].count("/") + 1)
    return {"r": report, "categories": CATEGORIES, "sections": sections, "up": up}


def render_markdown(report: dict) -> str:
    return _env().get_template("report.md.j2").render(**view_model(report))


def report_path(reports_dir: Path, repo: str, suffix: str = ".json") -> Path:
    """reports/<owner>/<name> for GitHub, reports/<host>/<owner>/<name> for other hosts."""
    *dirs, name = repo.split("/")
    return Path(reports_dir).joinpath(*dirs, f"{name}{suffix}")


def write_report(report: dict, reports_dir: Path) -> None:
    target = report_path(reports_dir, report["repo"])
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(
        json.dumps(report, sort_keys=True, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    report_path(reports_dir, report["repo"], ".md").write_text(render_markdown(report), encoding="utf-8",
                                                               newline="\n")
