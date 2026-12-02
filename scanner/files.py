"""Walking a cloned repository and reading its files safely."""

from __future__ import annotations

import hashlib
import os
from dataclasses import dataclass
from pathlib import Path
from typing import Iterator

MAX_TEXT_BYTES = 2 * 1024 * 1024
_SNIFF_BYTES = 8192


@dataclass(frozen=True)
class RepoFile:
    rel: str
    abs: Path
    size: int


def iter_files(root: Path) -> Iterator[RepoFile]:
    """Yield regular files under root, sorted by POSIX relative path, skipping .git and symlinks."""
    root = Path(root)
    found: list[RepoFile] = []
    for dirpath, dirnames, filenames in os.walk(root, followlinks=False):
        dirnames[:] = [d for d in dirnames if d != ".git" and not os.path.islink(os.path.join(dirpath, d))]
        for name in filenames:
            full = Path(dirpath) / name
            if full.is_symlink() or not full.is_file():
                continue
            rel = full.relative_to(root).as_posix()
            found.append(RepoFile(rel=rel, abs=full, size=full.stat().st_size))
    yield from sorted(found, key=lambda f: f.rel)


def read_head(f: RepoFile, n: int = 16) -> bytes:
    with open(f.abs, "rb") as fh:
        return fh.read(n)


def is_text(f: RepoFile) -> bool:
    if f.size > MAX_TEXT_BYTES:
        return False
    return b"\x00" not in read_head(f, _SNIFF_BYTES)


def read_lines(f: RepoFile) -> Iterator[tuple[int, str]]:
    with open(f.abs, "r", encoding="utf-8", errors="replace", newline=None) as fh:
        for number, line in enumerate(fh, start=1):
            yield number, line.rstrip("\n")


def sha256(f: RepoFile) -> str:
    digest = hashlib.sha256()
    with open(f.abs, "rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()
