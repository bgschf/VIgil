"""Loading of the rule files in rules/."""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

import yaml

from scanner.models import CATEGORY_KEYS


@dataclass(frozen=True)
class RuleDoc:
    id: str
    category: str
    title: str
    description: str
    rationale: str
    legal_basis: str
    remediation: str | None
    informational: bool = False  # listed in reports, never counted as a finding


@dataclass(frozen=True)
class AssetRule:
    id: str
    extensions: tuple[str, ...]
    names: tuple[str, ...]
    magic: tuple[tuple[int, bytes], ...]
    path_regex: re.Pattern | None = None  # matched against the lowercase relative path


@dataclass(frozen=True)
class NamedPattern:
    name: str
    regex: re.Pattern


@dataclass(frozen=True)
class Rules:
    catalog: dict[str, RuleDoc]
    assets: tuple[AssetRule, ...]
    circ_terms: tuple[NamedPattern, ...]
    circ_keyfiles: tuple[str, ...]
    circ_key_formats: tuple[NamedPattern, ...]
    keyword_groups: tuple[tuple[str, tuple[str, ...]], ...]


def _yaml(path: Path) -> dict:
    return yaml.safe_load(path.read_text(encoding="utf-8")) or {}


def _patterns(raw: list | None) -> tuple[NamedPattern, ...]:
    return tuple(NamedPattern(name=str(p["name"]), regex=re.compile(p["regex"], re.IGNORECASE)) for p in raw or ())


def load_rules(rules_dir: Path) -> Rules:
    rules_dir = Path(rules_dir)
    catalog: dict[str, RuleDoc] = {}
    for rule_id, raw in (_yaml(rules_dir / "catalog.yml").get("rules") or {}).items():
        if raw.get("category") not in CATEGORY_KEYS:
            raise ValueError(f"{rule_id}: unknown category {raw.get('category')!r}")
        if not str(raw.get("legal_basis") or "").strip():
            raise ValueError(f"{rule_id}: legal_basis is required")
        catalog[rule_id] = RuleDoc(
            id=rule_id,
            category=raw["category"],
            title=str(raw["title"]).strip(),
            description=str(raw["description"]).strip(),
            rationale=str(raw["rationale"]).strip(),
            legal_basis=str(raw["legal_basis"]).strip(),
            remediation=str(raw["remediation"]).strip() if raw.get("remediation") else None,
            informational=raw.get("informational") is True,
        )

    assets = []
    for raw in _yaml(rules_dir / "assets.yml").get("rules") or ():
        if raw["id"] not in catalog:
            raise ValueError(f"asset rule {raw['id']!r} is not in catalog.yml")
        assets.append(AssetRule(
            id=raw["id"],
            extensions=tuple(e.lower() for e in raw.get("extensions") or ()),
            names=tuple(n.lower() for n in raw.get("names") or ()),
            magic=tuple((int(m["offset"]), bytes.fromhex(m["hex"])) for m in raw.get("magic") or ()),
            path_regex=re.compile(raw["path_regex"]) if raw.get("path_regex") else None,
        ))

    circ = _yaml(rules_dir / "circumvention.yml")
    groups = []
    for raw in _yaml(rules_dir / "keywords.yml").get("groups") or ():
        rule_id = raw.get("rule")
        if rule_id not in catalog or catalog[rule_id].category != "keywords":
            raise ValueError(f"keyword group rule {rule_id!r} must be a 'keywords' rule in catalog.yml")
        groups.append((rule_id, tuple(str(k) for k in raw.get("keywords") or ())))
    return Rules(
        catalog=catalog,
        assets=tuple(assets),
        circ_terms=_patterns(circ.get("terms")),
        circ_keyfiles=tuple(k.lower() for k in circ.get("keyfiles") or ()),
        circ_key_formats=_patterns(circ.get("key_formats")),
        keyword_groups=tuple(groups),
    )
