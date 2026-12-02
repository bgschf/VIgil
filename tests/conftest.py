from dataclasses import replace
from pathlib import Path

import pytest

from scanner.detectors.base import ScanContext
from scanner.models import RepoMeta
from scanner.rules import load_rules

RULES_DIR = Path(__file__).resolve().parent.parent / "rules"


@pytest.fixture(scope="session")
def rules():
    return load_rules(RULES_DIR)


DEFAULT_META = RepoMeta(
    full_name="acme-dev/widget",
    default_branch="main",
    description="",
    topics=(),
    license_spdx="MIT",
    license_name="MIT License",
    parent=None,
    size_kb=10,
    archived=False,
    has_issues=True,
)


@pytest.fixture
def make_ctx(rules):
    def _make(root, meta_overrides=None, **overrides):
        meta = replace(DEFAULT_META, **(meta_overrides or {}))
        fields = dict(
            root=root,
            meta=meta,
            repo=meta.full_name,
            parent=meta.parent,
            extra_keywords=(),
            rules=rules,
            dmca=None,
        )
        fields.update(overrides)
        return ScanContext(**fields)

    return _make


def write(root: Path, rel: str, data: str | bytes) -> Path:
    p = root / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    if isinstance(data, bytes):
        p.write_bytes(data)
    else:
        p.write_text(data, encoding="utf-8")
    return p
