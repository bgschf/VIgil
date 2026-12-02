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

SCHEMA_VERSION = 1
TEMPLATES_DIR = Path(__file__).resolve().parent.parent / "templates"
DISCLAIMER = (
    "Notice: automated static analysis. This report describes signals that were found; "
    "it is not a judgment about legality and not legal advice."
)


def summary_label(count: int) -> str:
    if count == 0:
        return "Nothing found"
    return "1 finding" if count == 1 else f"{count} findings"


def build_report(repo: str, status: str, findings: list[Finding], *, reason: str | None = None,
                 unavailable_since: str | None = None, branch: str | None = None,
                 commit: dict | None = None, license: str | None = None,
                 suppressed: list[tuple[Finding, str]] = (), truncated: dict[str, int] | None = None) -> dict:
    findings = sorted(findings, key=Finding.sort_key)
    truncated = dict(sorted((truncated or {}).items()))
    summary = {key: 0 for key in CATEGORY_KEYS}
    rule_category = {}
    for finding in findings:
        summary[finding.category] += 1
        rule_category[finding.rule_id] = finding.category
    for rule_id, extra in truncated.items():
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
    """Group a report's findings by category for templates (shared by the Markdown and the site)."""
    by_category = defaultdict(list)
    for finding in report["findings"]:
        by_category[finding["category"]].append(finding)
    truncated_by_category = defaultdict(list)
    for finding_rule, extra in report["truncated"].items():
        category = next(f["category"] for f in report["findings"] if f["rule_id"] == finding_rule)
        truncated_by_category[category].append((finding_rule, extra))
    sections = [
        {"key": key, "title": title, "findings": by_category[key], "truncated": truncated_by_category[key]}
        for key, title in CATEGORIES if by_category[key]
    ]
    return {"r": report, "categories": CATEGORIES, "sections": sections}


def render_markdown(report: dict) -> str:
    return _env().get_template("report.md.j2").render(**view_model(report))


def write_report(report: dict, reports_dir: Path) -> None:
    owner, name = report["repo"].split("/", 1)
    target = Path(reports_dir) / owner
    target.mkdir(parents=True, exist_ok=True)
    (target / f"{name}.json").write_text(
        json.dumps(report, sort_keys=True, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    (target / f"{name}.md").write_text(render_markdown(report), encoding="utf-8", newline="\n")
