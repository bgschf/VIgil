import os

import pytest

from scanner.files import MAX_TEXT_BYTES, RepoFile, is_text, iter_files, read_lines, sha256


def test_iter_files_sorted_skips_git_and_symlinks(tmp_path):
    (tmp_path / "b.txt").write_text("b")
    (tmp_path / "a").mkdir()
    (tmp_path / "a" / "z.txt").write_text("z")
    (tmp_path / ".git").mkdir()
    (tmp_path / ".git" / "config").write_text("x")
    try:
        os.symlink(tmp_path / "b.txt", tmp_path / "link.txt")
        has_link = True
    except OSError:
        has_link = False
    rels = [f.rel for f in iter_files(tmp_path)]
    assert rels == ["a/z.txt", "b.txt"]
    if not has_link:
        pytest.skip("symlinks not supported here; ordering and .git checked")


def test_is_text_false_for_nul_and_oversize(tmp_path):
    text = tmp_path / "t.txt"
    text.write_text("hello\n")
    nul = tmp_path / "n.bin"
    nul.write_bytes(b"ab\x00cd")
    big = tmp_path / "big.txt"
    big.write_bytes(b"a" * (MAX_TEXT_BYTES + 1))
    files = {f.rel: f for f in iter_files(tmp_path)}
    assert is_text(files["t.txt"]) is True
    assert is_text(files["n.bin"]) is False
    assert is_text(files["big.txt"]) is False


def test_read_lines_non_utf8_does_not_raise(tmp_path):
    p = tmp_path / "x.txt"
    p.write_bytes(b"ok\n\xff\xfe bad\n")
    f = RepoFile(rel="x.txt", abs=p, size=p.stat().st_size)
    lines = list(read_lines(f))
    assert [n for n, _ in lines] == [1, 2]
    assert lines[0][1] == "ok"


def test_sha256(tmp_path):
    p = tmp_path / "x"
    p.write_bytes(b"abc")
    f = RepoFile(rel="x", abs=p, size=3)
    assert sha256(f) == "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"
