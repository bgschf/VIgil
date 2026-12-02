from scanner.detectors.circumvention import detect
from tests.conftest import write


def test_keyfile_name(tmp_path, make_ctx):
    write(tmp_path, "switch/PROD.KEYS", "x")
    findings = [f for f in detect(make_ctx(tmp_path)) if f.rule_id == "CIRC-KEYFILE"]
    assert len(findings) == 1
    assert findings[0].path == "switch/PROD.KEYS"
    assert findings[0].file_sha256
    assert findings[0].description == 'Matched key file name pattern "prod.keys"'


def test_term_in_text_reports_line(tmp_path, make_ctx):
    write(tmp_path, "notes.txt", "first line\nuse the KeyGen here\n")
    findings = detect(make_ctx(tmp_path))
    assert [(f.rule_id, f.path, f.line, f.description) for f in findings] == [
        ("CIRC-KEYWORD", "notes.txt", 2, 'Matched pattern "keygen"')
    ]


def test_term_in_path(tmp_path, make_ctx):
    write(tmp_path, "tools/game-crack/readme.txt", "nothing")
    findings = detect(make_ctx(tmp_path))
    assert [(f.path, f.line) for f in findings] == [("tools/game-crack/readme.txt", None)]


def test_word_boundary(tmp_path, make_ctx):
    write(tmp_path, "a.txt", "crackers and crackle are snacks\n")
    assert detect(make_ctx(tmp_path)) == []


def test_key_format_line(tmp_path, make_ctx):
    write(tmp_path, "cfg.ini", "[x]\nprocessing_key = 0011\n")
    findings = detect(make_ctx(tmp_path))
    assert [(f.line, f.description) for f in findings] == [(2, 'Matched pattern "aacs-key-assignment"')]


def test_one_finding_per_line_and_pattern(tmp_path, make_ctx):
    write(tmp_path, "a.txt", "keygen keygen keygen\n")
    assert len(detect(make_ctx(tmp_path))) == 1


def test_binary_files_not_text_scanned(tmp_path, make_ctx):
    write(tmp_path, "blob.dat", b"\x00\x01keygen\x00")
    assert detect(make_ctx(tmp_path)) == []


def test_description_has_no_line_content(tmp_path, make_ctx):
    write(tmp_path, "a.txt", "keygen SENTINEL_XYZ\n")
    findings = detect(make_ctx(tmp_path))
    assert findings
    assert all("SENTINEL_XYZ" not in f.description for f in findings)
