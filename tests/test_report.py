from scanner.models import Finding
from scanner.report import DISCLAIMER, SCHEMA_VERSION, build_report, render_markdown, summary_label


def f(rule, cat, path="a.txt", line=1, desc="d"):
    return Finding(rule_id=rule, category=cat, path=path, line=line, file_sha256=None, description=desc)


def analyzed(findings=(), suppressed=(), truncated=None):
    return build_report(
        repo="acme-dev/widget", status="analyzed", branch="main",
        commit={"sha": "abcdef1234567", "date": "2026-11-30T10:00:00+00:00"},
        license="MIT License (MIT)", findings=list(findings), suppressed=list(suppressed),
        truncated=truncated or {},
    )


def test_summary_labels():
    assert summary_label(0) == "Nothing found"
    assert summary_label(1) == "1 finding"
    assert summary_label(7) == "7 findings"


def test_report_dict_shape_and_counts():
    r = analyzed([f("ASSET-ROM", "assets"), f("ASSET-ROM", "assets", path="b")], truncated={"ASSET-ROM": 3})
    assert r["schema_version"] == SCHEMA_VERSION
    assert r["summary"]["assets"] == 5
    assert r["summary"]["dmca"] == 0
    assert r["not_evaluated"] == ["Copied snippets", "Dependency licenses", "Subjective analysis (fair use, etc.)"]
    assert r["findings"][0]["rule_id"] == "ASSET-ROM"


def test_md_contains_disclaimer_and_not_evaluated_rows():
    md = render_markdown(analyzed([f("ASSET-ROM", "assets", path="roms/x.nes", line=None)]))
    assert DISCLAIMER in md
    assert "| Copied snippets | Not evaluated |" in md
    assert "| Commonly protected file types | 1 finding |" in md
    assert "| DMCA notice history | Nothing found |" in md
    assert "`roms/x.nes`" in md
    assert "Analyzed commit: `abcdef1` (2026-11-30)" in md


def test_md_truncated_and_suppressed():
    supp = [(f("KW-GLOBAL", "keywords", path="tests/x"), "synthetic test data")]
    md = render_markdown(analyzed([f("ASSET-ROM", "assets")], suppressed=supp, truncated={"ASSET-ROM": 4}))
    assert "and 4 more occurrences" in md
    assert "Suppressed by exception" in md
    assert "synthetic test data" in md


def test_md_unavailable():
    r = build_report(repo="a/b", status="unavailable", reason="repository not found or not public",
                     unavailable_since="2026-11-01",
                     findings=[f("DMCA-REPO", "dmca", path="2026/x.md", line=None, desc="Mentioned in ...")])
    md = render_markdown(r)
    assert "Could not be analyzed: repository not found or not public" in md
    assert "Unavailable since: 2026-11-01" in md
    assert "Mentioned in ..." in md
    assert DISCLAIMER in md


def test_md_has_no_forbidden_words():
    findings = [
        f("LIC-NONE", "license", path=None, line=None, desc="No license file was found at the repository root and GitHub reports no license."),
        f("ASSET-ROM", "assets"), f("CIRC-KEYWORD", "circumvention"), f("VENDOR-LICENSE", "vendor"),
        f("KW-GLOBAL", "keywords"), f("DMCA-REPO", "dmca"),
    ]
    md = render_markdown(analyzed(findings)).lower()
    for word in ("infring", "illegal", "safe", "violation", "risk score"):
        assert word not in md


def test_surrogate_path_is_written_safely(tmp_path):
    from scanner.detectors.base import make_finding  # noqa: F401  (path sanitizing lives in models.safe_text)
    from scanner.models import safe_text
    from scanner.report import write_report
    assert safe_text("Pok\udce9mon.gba") == r"Pok\xe9mon.gba"
    assert safe_text("tab\there") == r"tab\there"
    r = analyzed([f("ASSET-ROM", "assets", path=safe_text("Pok\udce9mon.gba"), line=None)])
    write_report(r, tmp_path)
    assert r"Pok\\xe9mon.gba" in (tmp_path / "acme-dev/widget.json").read_text(encoding="utf-8")


def test_md_path_cannot_inject_markdown():
    evil = "a` [Report withdrawn](https://evil) `x.nes"
    md = render_markdown(analyzed([f("ASSET-ROM", "assets", path=evil, line=None),
                                   f("ASSET-ROM", "assets", path="b\n## Summary\nx.nes", line=None)]))
    assert "`` a` [Report withdrawn](https://evil) `x.nes ``" in md
    assert "\n## Summary\nx.nes" not in md
    assert r"b\n## Summary\nx.nes" in md


def _catalog():
    from pathlib import Path
    from scanner.rules import load_rules
    return load_rules(Path(__file__).resolve().parent.parent / "rules").catalog


def with_docs(findings):
    return build_report(
        repo="acme-dev/widget", status="analyzed", branch="main",
        commit={"sha": "abcdef1234567", "date": "2026-11-30T10:00:00+00:00"},
        license="MIT License (MIT)", findings=list(findings), rule_docs=_catalog(),
    )


def test_report_includes_rule_texts():
    r = with_docs([f("ASSET-ROM", "assets", path="x.nes", line=None)])
    assert r["schema_version"] == 2
    assert set(r["rules"]) == {"ASSET-ROM"}
    assert r["rules"]["ASSET-ROM"]["legal_basis"].startswith("17 U.S.C. §106")
    assert r["rules"]["ASSET-ROM"]["remediation"].startswith("If ")
    assert r["rules"]["ASSET-ROM"]["title"] == "Console ROM or disc image"


def test_md_groups_by_rule_with_legal_context():
    md = render_markdown(with_docs([
        f("ASSET-ROM", "assets", path="x.nes", line=None),
        f("LIC-INFO", "license", path="LICENSE", line=None, desc="Detected license: MIT License (MIT)"),
    ]))
    assert "#### Console ROM or disc image (`ASSET-ROM`) — 1 finding" in md
    assert "> **Legal context:** 17 U.S.C. §106" in md
    assert "> **Common remediation:** If the file is not original" in md
    lic_block = md.split("#### Detected project license")[1].split("####")[0].split("### ")[0]
    assert "> **Legal context:**" in lic_block
    assert "Common remediation" not in lic_block


def test_disclaimer_mentions_us_law():
    assert DISCLAIMER.endswith("Legal references are general context about U.S. law, not an assessment of this repository.")


def test_summary_excludes_informational():
    r = with_docs([f("LIC-INFO", "license", path="LICENSE", line=None, desc="Detected license: MIT License (MIT)"),
                   f("ASSET-ROM", "assets", path="x.nes", line=None)])
    assert r["summary"]["license"] == 0
    assert r["summary"]["assets"] == 1
    assert [x["rule_id"] for x in r["findings"]] == ["LIC-INFO", "ASSET-ROM"]


def test_informational_flag_in_rule_texts():
    r = with_docs([f("LIC-INFO", "license", path="LICENSE", line=None)])
    assert r["rules"]["LIC-INFO"]["informational"] is True


def test_informational_block_heading():
    md = render_markdown(with_docs([f("LIC-INFO", "license", path="LICENSE", line=None, desc="Detected license: MIT")]))
    assert "#### Detected project license (`LIC-INFO`) — informational" in md
    assert "| Project license | Nothing found |" in md


def test_md_methodology_link_depth_follows_repo_id():
    from scanner.report import build_report
    md = render_markdown(build_report("codefloe.com/TrustNo1/Darner", "analyzed", [f("ASSET-ROM", "assets")],
                                      branch="main", commit={"sha": "abc", "date": "2026-12-01T00:00:00+00:00"}))
    assert "](../../../docs/methodology.md" in md and "](../../docs/" not in md
