"""Static GitHub Pages site and the generated methodology document."""

from __future__ import annotations

import json
import shutil
from datetime import datetime
from pathlib import Path

from jinja2 import Environment, FileSystemLoader, select_autoescape

from scanner.models import CATEGORIES, NOT_EVALUATED, repo_url
from scanner.report import DISCLAIMER, TEMPLATES_DIR, summary_label, view_model
from scanner.rules import Rules, load_rules
from scanner.stats import compute_stats


def _env(autoescape: bool) -> Environment:
    env = Environment(loader=FileSystemLoader(TEMPLATES_DIR), trim_blocks=True, lstrip_blocks=True,
                      keep_trailing_newline=True,
                      autoescape=select_autoescape(["j2"]) if autoescape else False)
    env.globals.update(DISCLAIMER=DISCLAIMER, summary_label=summary_label, categories=CATEGORIES,
                       not_evaluated=NOT_EVALUATED, status_label=_status_label, repo_url=repo_url)
    return env


def _status_label(report: dict) -> str:
    return {"analyzed": "Analyzed", "unavailable": "Unavailable"}.get(report["status"], "Could not be analyzed")


def _groups(rules: Rules) -> list[dict]:
    return [{"title": title, "rules": [r for r in rules.catalog.values() if r.category == key]}
            for key, title in CATEGORIES]


def _format_run(ts: str | None) -> str | None:
    if not ts:
        return None
    return datetime.fromisoformat(ts.replace("Z", "+00:00")).strftime("%Y-%m-%d %H:%M UTC")


def write_methodology(rules: Rules, path: Path) -> None:
    text = _env(autoescape=False).get_template("methodology.md.j2").render(groups=_groups(rules))
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_text(text, encoding="utf-8", newline="\n")


def build_site(root: Path, out_dir: Path, project_repo: str) -> None:
    root, out_dir = Path(root), Path(out_dir)
    env = _env(autoescape=True)
    status_path = root / "status.json"
    status = json.loads(status_path.read_text(encoding="utf-8")) if status_path.exists() else {}
    notifications = status.get("notifications") or {}
    reports = sorted(
        (json.loads(p.read_text(encoding="utf-8")) for p in (root / "reports").rglob("*.json")),
        key=lambda r: r["repo"].lower(),
    ) if (root / "reports").exists() else []

    if out_dir.exists():
        shutil.rmtree(out_dir)
    out_dir.mkdir(parents=True)
    shutil.copyfile(TEMPLATES_DIR / "site" / "style.css", out_dir / "style.css")
    common = {"project_repo": project_repo}

    stats = compute_stats(reports)
    (out_dir / "stats.json").write_text(json.dumps(stats, sort_keys=True, indent=2) + "\n", encoding="utf-8")
    (out_dir / "index.html").write_text(env.get_template("site/index.html.j2").render(
        prefix="", reports=reports, stats=stats, last_run=_format_run(status.get("last_run")), **common),
        encoding="utf-8")
    for report in reports:
        target = out_dir / "repos" / f"{report['repo']}.html"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(env.get_template("site/repo.html.j2").render(
            prefix="../" * (report["repo"].count("/") + 1), notification=notifications.get(report["repo"]), **view_model(report), **common),
            encoding="utf-8")
    (out_dir / "methodology.html").write_text(env.get_template("site/methodology.html.j2").render(
        prefix="", groups=_groups(load_rules(root / "rules")), **common), encoding="utf-8")
