from scanner.detectors.vendor import detect
from tests.conftest import write


def rows(findings):
    return [(f.rule_id, f.path, f.line) for f in findings]


def test_nested_license(tmp_path, make_ctx):
    write(tmp_path, "vendor/lib/COPYING.txt", "GPL")
    findings = detect(make_ctx(tmp_path))
    assert rows(findings) == [("VENDOR-LICENSE", "vendor/lib/COPYING.txt", None)]
    assert findings[0].file_sha256


def test_root_license_ignored(tmp_path, make_ctx):
    write(tmp_path, "LICENSE", "MIT")
    write(tmp_path, "NOTICE", "notice")
    assert detect(make_ctx(tmp_path)) == []


def test_foreign_copyright(tmp_path, make_ctx):
    write(tmp_path, "src/x.c", "/*\n * Copyright (c) 2019-2021 Other Corp\n */\n")
    assert rows(detect(make_ctx(tmp_path))) == [("VENDOR-COPYRIGHT", "src/x.c", 2)]


def test_owner_copyright_ignored(tmp_path, make_ctx):
    # default meta owner is acme-dev
    write(tmp_path, "src/x.c", "// Copyright (c) 2024 Acme Dev\n")
    assert detect(make_ctx(tmp_path)) == []


def test_copyright_beyond_30_lines_ignored(tmp_path, make_ctx):
    write(tmp_path, "src/x.c", "\n" * 30 + "// Copyright 2020 Other Corp\n")
    assert detect(make_ctx(tmp_path)) == []


def test_one_finding_per_file(tmp_path, make_ctx):
    write(tmp_path, "a.py", "# Copyright 2020 Foo\n# Copyright 2021 Bar\n")
    assert rows(detect(make_ctx(tmp_path))) == [("VENDOR-COPYRIGHT", "a.py", 1)]


def test_holder_not_in_description(tmp_path, make_ctx):
    write(tmp_path, "a.py", "# Copyright 2020 SENTINEL Holder Inc\n")
    (f,) = detect(make_ctx(tmp_path))
    assert "SENTINEL" not in f.description
    assert f.description == "Copyright notice naming a holder other than the repository owner"


def test_prose_mention_of_copyright_ignored(tmp_path, make_ctx):
    write(tmp_path, "README.md", "Respect copyright law and other rules.\n")
    assert detect(make_ctx(tmp_path)) == []
