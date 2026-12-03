import json

import pytest
import yaml

from scanner.sync import (MAX_REPOS, SyncError, fetch_lab, fetch_tracker, pr_body, select_repos,
                          sync_portwatch)


def tracker(**overrides):
    data = {
        "efforts": [
            {"name": "Kelvaroq", "repo": "stellarr-studio/kelvaroq", "tier": "tracked"},
            {"name": "XCL", "repo": "ivall/xcl", "tier": "watchlist"},
            {"name": "No repo yet", "tier": "watchlist"},
        ],
        "tools": [{"name": "Rage Tools VI", "repo": "lynxnathan/rage-tools-vi", "kind": "Archive toolkit"}],
        "candidates": [{"repo": "cand/idate"}],
        "ignored": [{"repo": "ign/ored", "reason": "copy"}],
        "flagged": [{"id": "x", "members": []}],
    }
    data.update(overrides)
    return data


def test_selects_efforts_both_tiers_and_tools():
    selected, skipped, flagged = select_repos(tracker())
    assert selected == {
        "stellarr-studio/kelvaroq": {"portwatch": "effort/tracked", "name": "Kelvaroq"},
        "ivall/xcl": {"portwatch": "effort/watchlist", "name": "XCL"},
        "lynxnathan/rage-tools-vi": {"portwatch": "tool", "name": "Rage Tools VI"},
    }
    assert skipped == [] and flagged == []


def test_excludes_flagged_and_reports_them():
    data = tracker(flagged=[{"id": "m", "members": ["ivall/xcl", {"repo": "Lynxnathan/Rage-Tools-VI"}]}])
    selected, _, flagged = select_repos(data)
    assert list(selected) == ["stellarr-studio/kelvaroq"]
    assert flagged == ["ivall/xcl", "lynxnathan/rage-tools-vi"]


def test_explicit_listing_wins_over_ignored_and_candidates():
    # PortWatch shows these on its site (an effort that is also a scout candidate, a Lab build the scout ignored).
    data = tracker()
    data["efforts"].append({"name": "Ign", "repo": "ign/ored", "tier": "tracked"})
    data["tools"].append({"name": "Cand", "repo": "https://github.com/cand/idate"})
    selected, _, _ = select_repos(data)
    assert "ign/ored" in selected and "cand/idate" in selected
    # candidates and ignored are never a source on their own
    assert select_repos(tracker(efforts=[{"name": "K", "repo": "k/k", "tier": "tracked"}], tools=[]))[0] == {
        "k/k": {"portwatch": "effort/tracked", "name": "K"}}


def lab(**builds):
    return {"builds": builds}


def test_lab_builds_are_a_source():
    data = lab(foxy={"name": "Foxy", "repo": "lab/foxy", "status": "testing"},
               nowhere={"name": "No repo", "repo": None},
               other={"name": "Elsewhere", "repo": "codefloe.com/someone/thing"},
               dup={"name": "Dup of effort", "repo": "Stellarr-Studio/Kelvaroq"})
    selected, skipped, _ = select_repos(tracker(), data)
    assert selected["lab/foxy"] == {"portwatch": "lab", "name": "Foxy"}
    assert selected["stellarr-studio/kelvaroq"]["portwatch"] == "effort/tracked"  # efforts come first
    assert "Stellarr-Studio/Kelvaroq" not in selected
    assert skipped == ["codefloe.com/someone/thing"]


def test_flagged_lab_build_excluded():
    data = tracker(flagged=[{"id": "clones", "members": ["Lab/Foxy"]}])
    selected, _, flagged = select_repos(data, lab(foxy={"name": "Foxy", "repo": "lab/foxy"}))
    assert "lab/foxy" not in selected and flagged == ["lab/foxy"]


@pytest.mark.parametrize("bad", [{"builds": ["a/b"]}, {"builds": {"x": "a/b"}}, {"nope": {}}, []])
def test_lab_schema_drift_fails_closed(bad):
    with pytest.raises(SyncError):
        select_repos(tracker(), bad)


def test_normalizes_urls_and_skips_invalid():
    data = tracker(efforts=[
        {"name": "A", "repo": "https://github.com/a/b/tree/main", "tier": "tracked"},
        {"name": "C", "repo": "https://github.com/c/d.git", "tier": "tracked"},
        {"name": "Bad", "repo": "bad name", "tier": "tracked"},
        {"name": "Evil", "repo": "x/y`; rm -rf /", "tier": "tracked"},
    ], tools=[])
    selected, skipped, _ = select_repos(data)
    assert list(selected) == ["a/b", "c/d"]
    assert skipped == ["bad name", "x/y`; rm -rf /"]


def test_case_insensitive_dedupe():
    data = tracker(efforts=[{"name": "One", "repo": "Owner/Repo", "tier": "tracked"}],
                   tools=[{"name": "Two", "repo": "owner/repo"}])
    assert select_repos(data)[0] == {"Owner/Repo": {"portwatch": "effort/tracked", "name": "One"}}


def test_writes_sorted_and_preserves_added(tmp_path):
    (tmp_path / "portwatch.yml").write_text(
        "repos:\n  - {repo: ivall/xcl, added: 2026-11-01, portwatch: effort/watchlist}\n", encoding="utf-8")
    result = sync_portwatch(tmp_path, tracker(), "2026-12-02")
    data = yaml.safe_load((tmp_path / "portwatch.yml").read_text(encoding="utf-8"))
    assert [r["repo"] for r in data["repos"]] == ["ivall/xcl", "lynxnathan/rage-tools-vi", "stellarr-studio/kelvaroq"]
    assert str(data["repos"][0]["added"]) == "2026-11-01"
    assert str(data["repos"][1]["added"]) == "2026-12-02"
    assert data["repos"][2]["portwatch"] == "effort/tracked"
    assert result.changed is True
    assert [a[0] for a in result.added] == ["lynxnathan/rage-tools-vi", "stellarr-studio/kelvaroq"]
    assert (tmp_path / "portwatch.yml").read_text(encoding="utf-8").startswith("# Generated by `python -m scanner sync`")


def test_unchanged_produces_no_write(tmp_path):
    sync_portwatch(tmp_path, tracker(), "2026-12-02")
    before = (tmp_path / "portwatch.yml").read_bytes()
    result = sync_portwatch(tmp_path, tracker(), "2026-12-03")
    assert result.changed is False and result.added == [] and result.removed == []
    assert (tmp_path / "portwatch.yml").read_bytes() == before


def test_removal_listed(tmp_path):
    sync_portwatch(tmp_path, tracker(), "2026-12-02")
    data = tracker(tools=[])
    result = sync_portwatch(tmp_path, data, "2026-12-03")
    assert result.removed == ["lynxnathan/rage-tools-vi"]
    assert "rage-tools-vi" not in (tmp_path / "portwatch.yml").read_text(encoding="utf-8")


def test_zero_repos_raises_and_keeps_file(tmp_path):
    sync_portwatch(tmp_path, tracker(), "2026-12-02")
    before = (tmp_path / "portwatch.yml").read_bytes()
    with pytest.raises(SyncError):
        sync_portwatch(tmp_path, tracker(efforts=[], tools=[]), "2026-12-03")
    assert (tmp_path / "portwatch.yml").read_bytes() == before


def test_too_many_repos_raises(tmp_path):
    many = [{"name": f"n{i}", "repo": f"o/r{i}", "tier": "tracked"} for i in range(MAX_REPOS + 1)]
    with pytest.raises(SyncError):
        sync_portwatch(tmp_path, tracker(efforts=many, tools=[]), "2026-12-02")
    assert not (tmp_path / "portwatch.yml").exists()


class FakeResp:
    def __init__(self, status, text):
        self.status_code = status
        self.text = text

    def json(self):
        return json.loads(self.text)


class FakeSession:
    def __init__(self, resp=None, exc=None):
        self.resp, self.exc = resp, exc

    def get(self, url, timeout):
        if self.exc:
            raise self.exc
        return self.resp


@pytest.mark.parametrize("session", [
    FakeSession(FakeResp(500, "{}")),
    FakeSession(FakeResp(200, "not json")),
    FakeSession(FakeResp(200, json.dumps({"tools": []}))),
    FakeSession(exc=__import__("requests").ConnectionError("down")),
])
def test_fetch_tracker_errors(session):
    with pytest.raises(SyncError):
        fetch_tracker(session=session)


def test_fetch_tracker_ok():
    assert fetch_tracker(session=FakeSession(FakeResp(200, json.dumps(tracker()))))["efforts"]


@pytest.mark.parametrize("session", [
    FakeSession(FakeResp(404, "{}")),
    FakeSession(FakeResp(200, "not json")),
    FakeSession(FakeResp(200, json.dumps({"builds": []}))),
    FakeSession(exc=__import__("requests").ConnectionError("down")),
])
def test_fetch_lab_errors(session):
    with pytest.raises(SyncError):
        fetch_lab(session=session)


def test_fetch_lab_ok():
    builds = fetch_lab(session=FakeSession(FakeResp(200, json.dumps(lab(a={"repo": "a/b"})))))["builds"]
    assert builds == {"a": {"repo": "a/b"}}


def test_sync_with_lab_and_pr_body_lists_flagged(tmp_path):
    data = tracker(flagged=[{"id": "clones", "members": ["bad/clone"]}])
    result = sync_portwatch(tmp_path, data, "2026-12-02",
                            lab(a={"name": "A", "repo": "lab/a"}, b={"name": "B", "repo": "bad/clone"}))
    assert ("lab/a", "lab", "A") in result.added
    body = pr_body(result)
    assert "| `lab/a` | lab | A |" in body
    assert "### Not proposed (flagged by PortWatch VI)" in body and "- `bad/clone`" in body


def test_pr_body_lists_changes(tmp_path):
    data = tracker()
    data["efforts"].append({"name": "Bad", "repo": "bad name", "tier": "tracked"})
    data["efforts"].append({"name": "Pipe | `name` [x](y)", "repo": "p/q", "tier": "tracked"})
    result = sync_portwatch(tmp_path, data, "2026-12-02")
    body = pr_body(result)
    assert "| `stellarr-studio/kelvaroq` | effort/tracked | Kelvaroq |" in body
    assert "bad name" in body
    assert "Merging this pull request approves these changes to the list of scanned repositories." in body
    assert "[x](y)" not in body and "| `name`" not in body


def test_untrusted_tier_cannot_inject_yaml(tmp_path):
    data = tracker(efforts=[{"name": "T", "repo": "a/b", "tier": "tracked\nnotifications_enabled: true"}], tools=[])
    sync_portwatch(tmp_path, data, "2026-12-02")
    parsed = yaml.safe_load((tmp_path / "portwatch.yml").read_text(encoding="utf-8"))
    assert parsed["repos"] == [{"repo": "a/b", "added": parsed["repos"][0]["added"],
                                "portwatch": "effort/trackednotifications_enabledtrue"}]
    assert "notifications_enabled" not in parsed


def test_mass_removal_refused_and_file_kept(tmp_path):
    many = [{"name": f"n{i}", "repo": f"o/r{i}", "tier": "tracked"} for i in range(40)]
    sync_portwatch(tmp_path, tracker(efforts=many, tools=[]), "2026-12-02")
    before = (tmp_path / "portwatch.yml").read_bytes()
    with pytest.raises(SyncError):
        sync_portwatch(tmp_path, tracker(efforts=many[:20], tools=[]), "2026-12-03")
    assert (tmp_path / "portwatch.yml").read_bytes() == before


def test_small_removal_allowed(tmp_path):
    many = [{"name": f"n{i}", "repo": f"o/r{i}", "tier": "tracked"} for i in range(40)]
    sync_portwatch(tmp_path, tracker(efforts=many, tools=[]), "2026-12-02")
    assert len(sync_portwatch(tmp_path, tracker(efforts=many[:35], tools=[]), "2026-12-03").removed) == 5


def test_efforts_missing_repo_key_refused(tmp_path):
    data = tracker(efforts=[{"name": f"n{i}", "github": f"o/r{i}", "tier": "tracked"} for i in range(10)])
    with pytest.raises(SyncError):
        sync_portwatch(tmp_path, data, "2026-12-02")


@pytest.mark.parametrize("flagged", [{"x": {"members": ["a/b"]}}, ["a/b"], [{"id": "x", "members": "a/b"}]])
def test_flagged_schema_drift_fails_closed(tmp_path, flagged):
    with pytest.raises(SyncError):
        sync_portwatch(tmp_path, tracker(flagged=flagged), "2026-12-02")


def test_casing_change_keeps_existing_spelling(tmp_path):
    sync_portwatch(tmp_path, tracker(efforts=[{"name": "K", "repo": "Owner/Repo", "tier": "tracked"}]), "2026-12-02")
    result = sync_portwatch(tmp_path, tracker(efforts=[{"name": "K", "repo": "owner/repo", "tier": "tracked"}]),
                            "2026-12-03")
    assert result.changed is False
    assert "repo: Owner/Repo" in (tmp_path / "portwatch.yml").read_text(encoding="utf-8")
