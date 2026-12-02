from pathlib import Path

import pytest

from scanner.rules import load_rules

RULES_DIR = Path(__file__).resolve().parent.parent / "rules"

REQUIRED_IDS = {
    "LIC-NONE", "LIC-UNRECOGNIZED", "LIC-INFO",
    "DMCA-REPO", "DMCA-OWNER", "DMCA-PARENT",
    "ASSET-ROM", "ASSET-FIRMWARE", "ASSET-FONT", "ASSET-MEDIA", "ASSET-BINARY",
    "CIRC-KEYWORD", "CIRC-KEYFILE",
    "VENDOR-LICENSE", "VENDOR-COPYRIGHT",
    "KW-GLOBAL", "KW-REPO",
}


def test_load_rules_repo_rules_dir():
    rules = load_rules(RULES_DIR)
    assert REQUIRED_IDS <= set(rules.catalog)
    rom = next(r for r in rules.assets if r.id == "ASSET-ROM")
    assert (0, b"NES\x1a") in rom.magic
    assert ".nes" in rom.extensions
    assert rules.keywords
    assert rules.circ_terms and rules.circ_keyfiles and rules.circ_key_formats


def test_load_rules_unknown_id_raises(tmp_path):
    for name in ("catalog.yml", "circumvention.yml", "keywords.yml"):
        (tmp_path / name).write_text((RULES_DIR / name).read_text(encoding="utf-8"), encoding="utf-8")
    (tmp_path / "assets.yml").write_text("rules:\n  - id: ASSET-UNKNOWN\n    extensions: [.x]\n")
    with pytest.raises(ValueError):
        load_rules(tmp_path)


def test_catalog_unknown_category_raises(tmp_path):
    for name in ("assets.yml", "circumvention.yml", "keywords.yml"):
        (tmp_path / name).write_text((RULES_DIR / name).read_text(encoding="utf-8"), encoding="utf-8")
    catalog = (RULES_DIR / "catalog.yml").read_text(encoding="utf-8")
    (tmp_path / "catalog.yml").write_text(
        catalog + "\n  X-NEW:\n    category: nope\n    title: t\n    description: d\n    rationale: r\n",
        encoding="utf-8",
    )
    with pytest.raises(ValueError):
        load_rules(tmp_path)
