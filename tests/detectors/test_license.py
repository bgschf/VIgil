from scanner.detectors.license import detect
from tests.conftest import write


def ids(findings):
    return [f.rule_id for f in findings]


def test_mit_detected_info(tmp_path, make_ctx):
    write(tmp_path, "LICENSE", "MIT text")
    findings = detect(make_ctx(tmp_path))
    assert ids(findings) == ["LIC-INFO"]
    assert findings[0].path == "LICENSE"
    assert findings[0].description == "Detected license: MIT License (MIT)"
    assert findings[0].category == "license"


def test_noassertion_unrecognized(tmp_path, make_ctx):
    write(tmp_path, "LICENSE.md", "custom")
    ctx = make_ctx(tmp_path, {"license_spdx": "NOASSERTION", "license_name": "Other"})
    assert ids(detect(ctx)) == ["LIC-UNRECOGNIZED"]


def test_file_but_no_spdx_unrecognized(tmp_path, make_ctx):
    write(tmp_path, "copying", "custom")
    ctx = make_ctx(tmp_path, {"license_spdx": None, "license_name": None})
    findings = detect(ctx)
    assert ids(findings) == ["LIC-UNRECOGNIZED"]
    assert findings[0].path == "copying"


def test_no_license_none(tmp_path, make_ctx):
    write(tmp_path, "README.md", "hi")
    write(tmp_path, "sub/LICENSE", "nested does not count")
    ctx = make_ctx(tmp_path, {"license_spdx": None, "license_name": None})
    findings = detect(ctx)
    assert ids(findings) == ["LIC-NONE"]
    assert findings[0].path is None
