from scanner.detectors.keywords import detect
from tests.conftest import write


def rows(findings):
    return [(f.rule_id, f.path, f.line, f.description) for f in findings]


def test_global_in_file_line(tmp_path, make_ctx):
    write(tmp_path, "docs/a.md", "intro\nThis build was LEAKED yesterday\n")
    assert rows(detect(make_ctx(tmp_path))) == [
        ("KW-GLOBAL", "docs/a.md", 2, 'Matched keyword "leaked"'),
    ]


def test_global_in_path(tmp_path, make_ctx):
    write(tmp_path, "confidential/readme.txt", "nothing")
    assert rows(detect(make_ctx(tmp_path))) == [
        ("KW-GLOBAL", "confidential/readme.txt", None, 'Matched keyword "confidential"'),
    ]


def test_repo_keyword_multiword_case_insensitive(tmp_path, make_ctx):
    write(tmp_path, "a.txt", "a some franchise remix\n")
    ctx = make_ctx(tmp_path, extra_keywords=("Some Franchise",))
    assert rows(detect(ctx)) == [("KW-REPO", "a.txt", 1, 'Matched keyword "Some Franchise"')]


def test_whole_word_only(tmp_path, make_ctx):
    write(tmp_path, "a.txt", "unleakedx proprietaryish\n")
    assert detect(make_ctx(tmp_path)) == []


def test_description_and_topics(tmp_path, make_ctx):
    ctx = make_ctx(tmp_path, {"description": "A leaked tool", "topics": ("proprietary", "cli")})
    assert rows(detect(ctx)) == [
        ("KW-GLOBAL", None, None, 'Matched keyword "leaked" in repository description'),
        ("KW-GLOBAL", None, None, 'Matched keyword "proprietary" in repository topics'),
    ]


def test_keyword_in_both_lists_reports_repo_only(tmp_path, make_ctx):
    write(tmp_path, "a.txt", "leaked\n")
    ctx = make_ctx(tmp_path, extra_keywords=("Leaked",))
    assert [f.rule_id for f in detect(ctx)] == ["KW-REPO"]


def test_no_surrounding_text(tmp_path, make_ctx):
    write(tmp_path, "a.txt", "leaked SENTINEL_KW\n")
    findings = detect(make_ctx(tmp_path))
    assert findings
    assert all("SENTINEL_KW" not in f.description for f in findings)


def test_portwatch_group_rule(tmp_path, make_ctx):
    write(tmp_path, "README.md", "Runs GTA VI on PC\n")
    assert rows(detect(make_ctx(tmp_path))) == [
        ("KW-PORTWATCH", "README.md", 1, 'Matched keyword "GTA VI"'),
    ]


def test_take_two_hyphen_whole_word(tmp_path, make_ctx):
    write(tmp_path, "a.txt", "notice from Take-Two\nTake-Twofold\n")
    assert [(f.line, f.description) for f in detect(make_ctx(tmp_path))] == [(1, 'Matched keyword "Take-Two"')]


def test_repo_keyword_overrides_group(tmp_path, make_ctx):
    write(tmp_path, "a.txt", "rockstar\n")
    ctx = make_ctx(tmp_path, extra_keywords=("Rockstar",))
    assert [f.rule_id for f in detect(ctx)] == ["KW-REPO"]


def test_commit_messages_one_finding_per_keyword(tmp_path, make_ctx):
    commits = (("a" * 40, "Run GTA VI from first boot\n\nmore"), ("b" * 40, "fix build"),
               ("c" * 40, "gta vi menu works"))
    found = rows(detect(make_ctx(tmp_path, commits=commits)))
    assert found == [("KW-PORTWATCH", None, None,
                      'Matched keyword "GTA VI" in 2 of the last 3 commit messages (latest aaaaaaa)')]


def test_commit_messages_repo_keyword(tmp_path, make_ctx):
    ctx = make_ctx(tmp_path, commits=(("d" * 40, "Some Franchise support"),), extra_keywords=("Some Franchise",))
    assert rows(detect(ctx)) == [("KW-REPO", None, None,
                                  'Matched keyword "Some Franchise" in 1 of the last 1 commit messages (latest ddddddd)')]


def test_own_copy_instruction(tmp_path, make_ctx):
    write(tmp_path, "README.md", "Quick start: bring your own game files.\nDump your own copy first.\n")
    assert rows(detect(make_ctx(tmp_path))) == [
        ("KW-OWNCOPY", "README.md", 1, 'Matched keyword "bring your own game"'),
        ("KW-OWNCOPY", "README.md", 2, 'Matched keyword "dump your own"'),
    ]
