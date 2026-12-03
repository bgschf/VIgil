from pathlib import Path

import pytest

from scanner.rules import load_rules

RULES_DIR = Path(__file__).resolve().parent.parent / "rules"

REQUIRED_IDS = {
    "LIC-NONE", "LIC-UNRECOGNIZED", "LIC-INFO",
    "DMCA-REPO", "DMCA-OWNER", "DMCA-PARENT",
    "ASSET-ROM", "ASSET-FIRMWARE", "ASSET-FONT", "ASSET-MEDIA", "ASSET-BINARY", "ASSET-GAMEDATA",
    "CIRC-KEYWORD", "CIRC-KEYFILE",
    "VENDOR-LICENSE", "VENDOR-COPYRIGHT",
    "KW-GLOBAL", "KW-REPO", "KW-PORTWATCH",
}

FORBIDDEN = ("infring", "illegal", "safe", "violation", "pirat", "stolen")

NEW_RULE = "\n  X-NEW:\n    category: {category}\n    title: t\n    description: d\n    rationale: r\n{extra}"


def copy_rules(tmp_path, *names):
    for name in names:
        (tmp_path / name).write_text((RULES_DIR / name).read_text(encoding="utf-8"), encoding="utf-8")


def test_load_rules_repo_rules_dir():
    rules = load_rules(RULES_DIR)
    assert REQUIRED_IDS <= set(rules.catalog)
    rom = next(r for r in rules.assets if r.id == "ASSET-ROM")
    assert (0, b"NES\x1a") in rom.magic
    assert ".nes" in rom.extensions
    assert rules.keyword_groups
    assert rules.circ_terms and rules.circ_keyfiles and rules.circ_key_formats


def test_load_rules_unknown_id_raises(tmp_path):
    copy_rules(tmp_path, "catalog.yml", "circumvention.yml", "keywords.yml")
    (tmp_path / "assets.yml").write_text("rules:\n  - id: ASSET-UNKNOWN\n    extensions: [.x]\n")
    with pytest.raises(ValueError):
        load_rules(tmp_path)


def test_catalog_unknown_category_raises(tmp_path):
    copy_rules(tmp_path, "assets.yml", "circumvention.yml", "keywords.yml")
    catalog = (RULES_DIR / "catalog.yml").read_text(encoding="utf-8")
    extra = NEW_RULE.format(category="nope", extra="    legal_basis: l\n")
    (tmp_path / "catalog.yml").write_text(catalog + extra, encoding="utf-8")
    with pytest.raises(ValueError):
        load_rules(tmp_path)


def test_missing_legal_basis_raises(tmp_path):
    copy_rules(tmp_path, "assets.yml", "circumvention.yml", "keywords.yml")
    catalog = (RULES_DIR / "catalog.yml").read_text(encoding="utf-8")
    (tmp_path / "catalog.yml").write_text(catalog + NEW_RULE.format(category="assets", extra=""), encoding="utf-8")
    with pytest.raises(ValueError):
        load_rules(tmp_path)


def test_every_rule_has_legal_basis():
    for rule in load_rules(RULES_DIR).catalog.values():
        assert rule.legal_basis.strip(), rule.id


def test_remediation_is_conditional_and_neutral():
    for rule in load_rules(RULES_DIR).catalog.values():
        for word in FORBIDDEN:
            assert word not in rule.legal_basis.lower(), (rule.id, word)
        if rule.remediation is None:
            continue
        assert rule.remediation.startswith("If "), rule.id
        for word in FORBIDDEN:
            assert word not in rule.remediation.lower(), (rule.id, word)


def test_keyword_groups_loaded():
    groups = dict(load_rules(RULES_DIR).keyword_groups)
    assert "GTA VI" in groups["KW-PORTWATCH"]
    assert "leaked" in groups["KW-GLOBAL"]


def test_keyword_group_unknown_rule_raises(tmp_path):
    copy_rules(tmp_path, "catalog.yml", "circumvention.yml", "assets.yml")
    (tmp_path / "keywords.yml").write_text("groups:\n  - rule: ASSET-ROM\n    keywords: [x]\n")
    with pytest.raises(ValueError):
        load_rules(tmp_path)


def test_gamedata_before_binary():
    ids = [r.id for r in load_rules(RULES_DIR).assets]
    assert ids.index("ASSET-GAMEDATA") < ids.index("ASSET-BINARY")


def test_legal_texts_reviewed_wording():
    catalog = load_rules(RULES_DIR).catalog
    assert "exemption" not in catalog["CIRC-KEYWORD"].remediation.lower()
    assert "act of circumvention" in catalog["CIRC-KEYWORD"].legal_basis
    assert "copyright owner" in catalog["LIC-NONE"].legal_basis
    assert "entirely" not in catalog["LIC-UNRECOGNIZED"].legal_basis
    assert "§1202" in catalog["VENDOR-LICENSE"].legal_basis


def test_lic_info_is_informational():
    catalog = load_rules(RULES_DIR).catalog
    assert catalog["LIC-INFO"].informational is True
    assert [r for r, doc in catalog.items() if doc.informational] == ["LIC-INFO"]


def test_v32_rules_present_and_counted():
    rules = load_rules(RULES_DIR)
    for rule_id in ("KW-OWNCOPY", "ASSET-SCREENSHOT"):
        assert rule_id in rules.catalog and not rules.catalog[rule_id].informational
    assert not rules.catalog["KW-PORTWATCH"].informational
    assert "2026-12-01" in rules.catalog["KW-PORTWATCH"].rationale
    assert "KW-OWNCOPY" in [rule for rule, _ in rules.keyword_groups]
