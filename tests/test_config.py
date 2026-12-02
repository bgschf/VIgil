from pathlib import Path

import pytest

from scanner.config import ConfigError, load_config
from scanner.models import IgnoreRule


def write(tmp_path: Path, text: str) -> Path:
    p = tmp_path / "repos.yml"
    p.write_text(text, encoding="utf-8")
    return p


def test_load_minimal(tmp_path):
    cfg = load_config(write(tmp_path, "repos:\n  - repo: a/b\n    added: 2026-12-02\n"))
    assert cfg.max_repo_size_mb == 1000
    assert cfg.notifications_enabled is False
    entry = cfg.repos[0]
    assert entry.notify is True
    assert entry.owner == "a"
    assert entry.name == "b"
    assert entry.added == "2026-12-02"


def test_load_full(tmp_path):
    cfg = load_config(write(tmp_path, """
notifications_enabled: true
max_repo_size_mb: 200
repos:
  - repo: owner/name
    added: 2026-12-02
    issue: 12
    notify: false
    keywords: ["Some Franchise"]
    ignore:
      - rule: ASSET-ROM
        path: tests/fixtures/
        reason: synthetic
      - rule: KW-GLOBAL
        reason: noisy
"""))
    assert cfg.notifications_enabled is True
    assert cfg.max_repo_size_mb == 200
    e = cfg.repos[0]
    assert e.issue == 12
    assert e.notify is False
    assert e.keywords == ("Some Franchise",)
    assert e.ignore == (
        IgnoreRule(rule="ASSET-ROM", path="tests/fixtures/", reason="synthetic"),
        IgnoreRule(rule="KW-GLOBAL", path=None, reason="noisy"),
    )


def test_empty_repos(tmp_path):
    assert load_config(write(tmp_path, "repos: []\n")).repos == ()


@pytest.mark.parametrize("name", ["not-a-repo", "a/b/c"])
def test_invalid_repo_name(tmp_path, name):
    with pytest.raises(ConfigError):
        load_config(write(tmp_path, f"repos:\n  - repo: {name}\n    added: 2026-12-02\n"))


def test_duplicate_repo_case_insensitive(tmp_path):
    with pytest.raises(ConfigError):
        load_config(write(tmp_path, "repos:\n  - {repo: A/b, added: x}\n  - {repo: a/B, added: y}\n"))


def test_ignore_requires_reason(tmp_path):
    with pytest.raises(ConfigError):
        load_config(write(tmp_path, "repos:\n  - repo: a/b\n    added: x\n    ignore:\n      - rule: ASSET-ROM\n"))


def test_quoted_boolean_rejected(tmp_path):
    with pytest.raises(ConfigError):
        load_config(write(tmp_path, 'notifications_enabled: "false"\nrepos: []\n'))
    with pytest.raises(ConfigError):
        load_config(write(tmp_path, 'repos:\n  - {repo: a/b, added: x, notify: "no"}\n'))
