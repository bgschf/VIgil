import pytest

from scanner.detectors.dmca import DMCA_BLOB, DmcaIndex, detect
from tests.conftest import write


@pytest.fixture
def dmca_dir(tmp_path):
    d = tmp_path / "dmca"
    write(d, "README.md", "github.com/acme-dev/widget is mentioned in the readme only")
    write(d, "2023/05/2023-05-10-bigco.md", "Infringing: https://github.com/Acme-Dev/Widget\n")
    write(d, "2024/01/2024-01-02-other.md", "See https://github.com/acme-dev and https://github.com/acme-dev/other-thing\n")
    write(d, "2024/02/2024-02-03-prefix.md", "https://github.com/acme-dev/widget-extra only\n")
    write(d, "2022/03/2022-03-04-upstream.md", "https://github.com/upstream/widget.git\n")
    write(d, "misc/undated.md", "https://github.com/acme-dev/widget/blob/main/x\n")
    return d


def rows(findings):
    return sorted((f.rule_id, f.path) for f in findings)


def test_repo_mention(tmp_path, make_ctx, dmca_dir):
    ctx = make_ctx(None, dmca=DmcaIndex.load(dmca_dir))
    found = rows(detect(ctx))
    assert ("DMCA-REPO", "2023/05/2023-05-10-bigco.md") in found
    assert ("DMCA-REPO", "misc/undated.md") in found


def test_readme_excluded(tmp_path, make_ctx, dmca_dir):
    ctx = make_ctx(None, dmca=DmcaIndex.load(dmca_dir))
    assert all(path != "README.md" for _, path in rows(detect(ctx)))


def test_owner_only_mention(tmp_path, make_ctx, dmca_dir):
    ctx = make_ctx(None, dmca=DmcaIndex.load(dmca_dir))
    found = rows(detect(ctx))
    assert ("DMCA-OWNER", "2024/01/2024-01-02-other.md") in found
    assert ("DMCA-OWNER", "2024/02/2024-02-03-prefix.md") in found


def test_repo_mention_not_double_counted_as_owner(tmp_path, make_ctx, dmca_dir):
    ctx = make_ctx(None, dmca=DmcaIndex.load(dmca_dir))
    found = rows(detect(ctx))
    assert ("DMCA-OWNER", "2023/05/2023-05-10-bigco.md") not in found


def test_prefix_name_not_matched(tmp_path, make_ctx, dmca_dir):
    ctx = make_ctx(None, dmca=DmcaIndex.load(dmca_dir))
    assert ("DMCA-REPO", "2024/02/2024-02-03-prefix.md") not in rows(detect(ctx))


def test_parent_mention(tmp_path, make_ctx, dmca_dir):
    ctx = make_ctx(None, dmca=DmcaIndex.load(dmca_dir), parent="upstream/widget")
    assert ("DMCA-PARENT", "2022/03/2022-03-04-upstream.md") in rows(detect(ctx))


def test_date_from_filename_and_link(tmp_path, make_ctx, dmca_dir):
    ctx = make_ctx(None, dmca=DmcaIndex.load(dmca_dir))
    by_path = {f.path: f for f in detect(ctx)}
    assert by_path["2023/05/2023-05-10-bigco.md"].description == (
        "Mentioned in GitHub DMCA notice dated 2023-05-10: "
        + DMCA_BLOB + "2023/05/2023-05-10-bigco.md"
    )
    assert "unknown date" in by_path["misc/undated.md"].description


def test_works_without_clone_or_meta(tmp_path, rules, dmca_dir):
    from scanner.detectors.base import ScanContext
    ctx = ScanContext(root=None, meta=None, repo="acme-dev/widget", parent=None,
                      extra_keywords=(), rules=rules, dmca=DmcaIndex.load(dmca_dir))
    assert detect(ctx)


def test_no_index_returns_empty(tmp_path, make_ctx):
    assert detect(make_ctx(tmp_path)) == []


def test_network_root_mention(tmp_path, make_ctx, dmca_dir):
    ctx = make_ctx(None, {"parent": "middle/widget"}, parent="middle/widget", network_root="upstream/widget",
                   dmca=DmcaIndex.load(dmca_dir))
    found = [(f.rule_id, f.path, f.description) for f in detect(ctx)]
    assert ("DMCA-PARENT", "2022/03/2022-03-04-upstream.md",
            "Fork network root upstream/widget mentioned in GitHub DMCA notice dated 2022-03-04: "
            f"{DMCA_BLOB}2022/03/2022-03-04-upstream.md") in found


def test_network_root_same_as_parent_reported_once(tmp_path, make_ctx, dmca_dir):
    ctx = make_ctx(None, parent="upstream/widget", network_root="upstream/widget", dmca=DmcaIndex.load(dmca_dir))
    assert [f.rule_id for f in detect(ctx)].count("DMCA-PARENT") == 1
