# VIgil Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** A GitHub-hosted bot that periodically statically scans a curated list of repositories for DMCA take-down risk signals, commits neutral Markdown/JSON reports, publishes a GitHub Pages site, and notifies each owner once via an Issue.

**Architecture:** A Python package `scanner` with a CLI (`python -m scanner scan|notify|site|methodology`). Independent detectors (`detect(ctx) -> list[Finding]`) run over a shallow clone. A report layer turns findings into deterministic `.md`/`.json`. A GitHub Actions cron workflow runs scan → commit → notify → site deploy.

**Tech Stack:** Python 3.12, pyyaml, jinja2, requests, pytest. GitHub Actions + GitHub Pages.

**Spec:** `docs/superpowers/specs/2026-12-02-VIgil-design.md`

## Global Constraints

- Product name is **VIgil** (capital V and I) = "Verification & Integrity Guard for Intellectual Licensing"; repository `bgschf/VIgil`. Python package stays `scanner`.
- Owner notifications ship **disabled** (`notifications_enabled: false` in `repos.yml`); nothing in this plan turns them on. README documents the switch.
- All user-facing text (reports, site, Issues, templates, README, methodology) in English.
- Never write analyzed file content into any output (report, JSON, site, Issue, log). Allowed: path, line, rule id, file SHA-256, matched keyword (maintainer-defined) or pattern *name*.
- Fixed vocabulary: "finding(s)", "Nothing found", "Not evaluated", "Could not be analyzed: <reason>". Never "infringes", "illegal", "safe", "violation", "risk score", pass/fail, or alert colors.
- Report files contain no run timestamp; only analyzed commit sha + commit date. Run timestamp lives only in `status.json`.
- Reports must be byte-identical across runs when findings and analyzed commit are unchanged (sorted findings, sorted JSON keys).
- Dependencies limited to `pyyaml`, `jinja2`, `requests` (+ `pytest` for dev). No ScanCode/external scanners.
- Defaults: `max_repo_size_mb: 1000`; text scanning skips files > 2 MB (`MAX_TEXT_BYTES = 2 * 1024 * 1024`); cap 50 findings per rule per repo (`MAX_FINDINGS_PER_RULE = 50`), excess reported as "and X more occurrences".
- Categories (key → title, in this order): `license` → "Project license", `dmca` → "DMCA notice history", `assets` → "Commonly protected file types", `circumvention` → "Circumvention-related indicators", `vendor` → "Embedded third-party code", `keywords` → "Keyword matches". Always-not-evaluated: "Copied snippets", "Dependency licenses", "Subjective analysis (fair use, etc.)".
- Disclaimer text (verbatim, every report and site page): "Notice: automated static analysis. This report describes signals that were found; it is not a judgment about legality and not legal advice."

## Review Focus

1. **Target repo deleted, made private, or 404** → report status `unavailable`, `unavailable_since` preserved from previous report, DMCA history still searched, job continues. (Task 9)
2. **Binary, non-UTF-8, or huge files in the target** → no crash; skipped for text rules, still counted for file-type rules. (Task 2)
3. **Content leakage** → a sentinel string placed in a fixture file that triggers every text rule never appears in `.md`, `.json` or site HTML. (Tasks 9, 11)
4. **Notification can't be delivered** (no `NOTIFY_TOKEN`, Issues disabled, archived, API error) → recorded in `status.json`, not retried, scan/commit unaffected; removed-then-re-added repo is notified again. (Task 10)
5. **Re-running on an unchanged repo** → byte-identical report files (no spurious commits). (Task 9)

---

## File Structure

```
requirements.txt, requirements-dev.txt, pytest.ini (or pyproject.toml [tool.pytest])
repos.yml                         # starts with `max_repo_size_mb: 1000` and `repos: []`
status.json                       # created by first run
rules/catalog.yml                 # every rule id: category, title, description, rationale
rules/assets.yml                  # extensions / magic bytes / file names per ASSET-* rule
rules/circumvention.yml           # named term regexes, key file names, named key-format regexes
rules/keywords.yml                # global keyword list
scanner/__init__.py
scanner/__main__.py               # CLI
scanner/models.py                 # dataclasses + category constants
scanner/config.py                 # repos.yml loading/validation
scanner/rules.py                  # rules/*.yml loading
scanner/files.py                  # file walking, text detection, hashing, line reading
scanner/fetch.py                  # GitHub API client + git clone
scanner/detectors/__init__.py     # DETECTORS list
scanner/detectors/license.py
scanner/detectors/assets.py
scanner/detectors/circumvention.py
scanner/detectors/vendor.py
scanner/detectors/keywords.py
scanner/detectors/dmca.py
scanner/scan.py                   # orchestration, ignores, caps, status
scanner/report.py                 # report dict + md/json writing
scanner/notify.py
scanner/site.py                   # site + methodology.md
templates/report.md.j2, templates/notify_issue.md.j2
templates/site/base.html.j2, index.html.j2, repo.html.j2, methodology.html.j2, style.css
docs/methodology.md               # generated
.github/workflows/scan.yml
.github/ISSUE_TEMPLATE/inclusion-request.yml, dispute-or-removal.yml, config.yml
README.md
tests/...                         # one test file per module; fixtures built in tmp_path (no binary fixtures committed)
```

---

### Task 1: Project scaffold, models, config loading

**Files:**
- Create: `requirements.txt`, `requirements-dev.txt`, `pyproject.toml` (pytest config only, `testpaths = ["tests"]`), `.gitignore` (`__pycache__/`, `.pytest_cache/`, `_site/`, `.work/`), `repos.yml` (`notifications_enabled: false`, `max_repo_size_mb: 1000`, `repos: []`), `scanner/__init__.py`, `scanner/models.py`, `scanner/config.py`
- Test: `tests/test_config.py`

**Interfaces:**
- Produces (`scanner/models.py`):
  - `CATEGORIES: list[tuple[str, str]]` (key, title) in Global Constraints order; `NOT_EVALUATED: list[str]`
  - `@dataclass(frozen=True) Finding(rule_id: str, category: str, path: str | None, line: int | None, file_sha256: str | None, description: str)`; `Finding.sort_key() -> tuple` = `(category index, rule_id, path or "", line or 0, description)`
  - `@dataclass(frozen=True) IgnoreRule(rule: str, path: str | None, reason: str)`
  - `@dataclass(frozen=True) RepoEntry(repo: str, added: str, issue: int | None = None, notify: bool = True, keywords: tuple[str, ...] = (), ignore: tuple[IgnoreRule, ...] = ())`; property `owner`, `name`
  - `@dataclass(frozen=True) Config(max_repo_size_mb: int, repos: tuple[RepoEntry, ...], notifications_enabled: bool = False)`
  - `@dataclass(frozen=True) RepoMeta(full_name: str, default_branch: str, description: str, topics: tuple[str, ...], license_spdx: str | None, license_name: str | None, parent: str | None, size_kb: int, archived: bool, has_issues: bool)`
- Produces (`scanner/config.py`): `class ConfigError(Exception)`; `load_config(path: Path) -> Config`

- [ ] **Step 1: Write failing tests** in `tests/test_config.py`:
  - `test_load_minimal`: yaml `repos: [{repo: a/b, added: 2026-12-02}]` → `max_repo_size_mb == 1000`, `notifications_enabled is False`, `repos[0].notify is True`, `repos[0].owner == "a"`, `added == "2026-12-02"` (string, even though YAML parses dates).
  - `test_load_full`: keywords and ignore (with and without `path`) parsed into tuples of the right types.
  - `test_empty_repos`: `repos: []` → `Config.repos == ()`.
  - `test_invalid_repo_name` (`"not-a-repo"`, `"a/b/c"`) → `ConfigError`.
  - `test_duplicate_repo_case_insensitive` (`A/b` and `a/B`) → `ConfigError`.
  - `test_ignore_requires_reason` → `ConfigError`.
- [ ] **Step 2: Run** `pytest tests/test_config.py -v` → FAIL (import error).
- [ ] **Step 3: Implement** models and `load_config` (yaml.safe_load; repo must match `^[A-Za-z0-9-]+/[A-Za-z0-9._-]+$`).
- [ ] **Step 4: Run** `pytest tests/test_config.py -v` → PASS.
- [ ] **Step 5: Commit** `feat: project scaffold, models and config loading`.

### Task 2: File utilities and rules loading

**Files:**
- Create: `scanner/files.py`, `scanner/rules.py`, `rules/catalog.yml`, `rules/assets.yml`, `rules/circumvention.yml`, `rules/keywords.yml`
- Test: `tests/test_files.py`, `tests/test_rules.py`

**Interfaces:**
- Produces (`scanner/files.py`):
  - `MAX_TEXT_BYTES = 2 * 1024 * 1024`
  - `@dataclass(frozen=True) RepoFile(rel: str, abs: Path, size: int)` — `rel` is POSIX-style relative path
  - `iter_files(root: Path) -> Iterator[RepoFile]` — sorted by `rel`, skips `.git/`, skips symlinks
  - `is_text(f: RepoFile) -> bool` — False if `size > MAX_TEXT_BYTES` or a NUL byte in first 8192 bytes
  - `read_lines(f: RepoFile) -> Iterator[tuple[int, str]]` — 1-based, `errors="replace"`
  - `read_head(f: RepoFile, n: int = 16) -> bytes`; `sha256(f: RepoFile) -> str`
- Produces (`scanner/rules.py`):
  - `@dataclass(frozen=True) RuleDoc(id: str, category: str, title: str, description: str, rationale: str)`
  - `@dataclass(frozen=True) AssetRule(id: str, extensions: tuple[str, ...], names: tuple[str, ...], magic: tuple[tuple[int, bytes], ...])` (names are fnmatch globs, case-insensitive)
  - `@dataclass(frozen=True) NamedPattern(name: str, regex: re.Pattern)`
  - `@dataclass(frozen=True) Rules(catalog: dict[str, RuleDoc], assets: tuple[AssetRule, ...], circ_terms: tuple[NamedPattern, ...], circ_keyfiles: tuple[str, ...], circ_key_formats: tuple[NamedPattern, ...], keywords: tuple[str, ...])`
  - `load_rules(rules_dir: Path) -> Rules`; raises `ValueError` if any rule id used in assets.yml is missing from catalog.yml, or a catalog category is not a `CATEGORIES` key.

Rule ids that must exist in `catalog.yml`: `LIC-NONE, LIC-UNRECOGNIZED, LIC-INFO, DMCA-REPO, DMCA-OWNER, DMCA-PARENT, ASSET-ROM, ASSET-FIRMWARE, ASSET-FONT, ASSET-MEDIA, ASSET-BINARY, CIRC-KEYWORD, CIRC-KEYFILE, VENDOR-LICENSE, VENDOR-COPYRIGHT, KW-GLOBAL, KW-REPO`. Descriptions plain-language and neutral (Global Constraints vocabulary).

Seed content (builder may extend):
- `ASSET-ROM`: `.nes .sfc .smc .gb .gbc .gba .n64 .z64 .v64 .nds .3ds .cia .xci .nsp .wbfs .iso .cue .chd .gcm`; magic `0: 4E45531A` (iNES).
- `ASSET-FIRMWARE`: names `bios*.bin`, `scph*.bin`, `*firmware*.bin`; exts `.bios` (key files belong to `CIRC-KEYFILE`, not here).
- `ASSET-FONT`: `.ttf .otf .woff .woff2`.
- `ASSET-MEDIA`: `.mp3 .flac .wav .ogg .m4a .mp4 .mkv .avi .mov .webm`.
- `ASSET-BINARY`: `.exe .dll .so .dylib .jar .apk .ipa`; magic `0: 4D5A` (MZ), `0: 7F454C46` (ELF).
- `circumvention.yml`: terms `keygen`, `crack(ed)?`, `serial[ _-]?generator`, `drm[ _-]?(bypass|removal|strip)`, `widevine[ _-]?(cdm|l3|key)`, `denuvo`; keyfiles `prod.keys`, `title.keys`, `keys.txt`, `*.vuk`; key formats named `aacs-key-assignment`: `(?i)\b(aacs|vuk|device[_ ]?key|processing[_ ]?key)\b\s*[:=]`.
- `keywords.yml`: `leaked`, `proprietary`, `confidential`, `internal use only`, `do not distribute`.

- [ ] **Step 1: Write failing tests**:
  - `test_iter_files_sorted_skips_git_and_symlinks`
  - `test_is_text_false_for_nul_and_oversize` (write a 2 MB + 1 byte text file → False)
  - `test_read_lines_non_utf8_does_not_raise` (bytes `b"ok\n\xff\xfe bad\n"` → 2 lines)
  - `test_load_rules_repo_rules_dir` loads the real `rules/` dir; every id above is in `catalog`; `ASSET-ROM` magic contains `(0, b"NES\x1a")`.
  - `test_load_rules_unknown_id_raises` (tmp rules dir with an asset rule id absent from catalog).
- [ ] **Step 2: Run** `pytest tests/test_files.py tests/test_rules.py -v` → FAIL.
- [ ] **Step 3: Implement** both modules and the four YAML files.
- [ ] **Step 4: Run** same → PASS.
- [ ] **Step 5: Commit** `feat: file utilities and rule catalog`.

### Task 3: Detector context + license detector

**Files:**
- Create: `scanner/detectors/__init__.py`, `scanner/detectors/base.py`, `scanner/detectors/license.py`
- Test: `tests/detectors/test_license.py`, `tests/conftest.py`

**Interfaces:**
- Produces (`scanner/detectors/base.py`): `@dataclass(frozen=True) ScanContext(root: Path | None, meta: RepoMeta | None, repo: str, parent: str | None, extra_keywords: tuple[str, ...], rules: Rules, dmca: "DmcaIndex | None")`. `root`/`meta` are None when the repo is unavailable (only the dmca detector runs then).
- Produces: each detector module exposes `detect(ctx: ScanContext) -> list[Finding]`; `scanner/detectors/__init__.py` exposes `DETECTORS: list[Callable[[ScanContext], list[Finding]]]` (filled as tasks land) and `UNAVAILABLE_DETECTORS` = `[dmca.detect]` (Task 8).
- `tests/conftest.py`: fixtures `rules` (load real `rules/`), `make_ctx(root, **overrides)` factory with a default `RepoMeta`.

License rules:
- `LIC-INFO` always when `meta.license_spdx` is set and not `"NOASSERTION"`: description `Detected license: <license_name> (<spdx>)`, path = first root file matching `LICENSE*|COPYING*|LICENCE*` (case-insensitive) or None.
- `LIC-UNRECOGNIZED` when spdx is `"NOASSERTION"` or (spdx None and a license file exists).
- `LIC-NONE` when spdx None and no license file at root.

- [ ] **Step 1: Failing tests**: `test_mit_detected_info`, `test_noassertion_unrecognized`, `test_file_but_no_spdx_unrecognized`, `test_no_license_none`.
- [ ] **Step 2: Run** → FAIL. **Step 3: Implement.** **Step 4: Run** → PASS.
- [ ] **Step 5: Commit** `feat: license detector`.

### Task 4: Protected file types detector

**Files:** Create `scanner/detectors/assets.py`; Test `tests/detectors/test_assets.py`

**Interfaces:** Consumes `iter_files`, `read_head`, `sha256`, `Rules.assets`. Produces `detect`.

Behavior: a file matches an `AssetRule` if its lowercased extension is in `extensions`, or its name fnmatches any of `names`, or any `(offset, bytes)` magic matches. First matching rule wins (rules in file order). Finding: `path=rel`, `line=None`, `file_sha256=sha256(f)`, description from catalog `title` plus `" (matched by extension)"`/`" (matched by name)"`/`" (matched by file signature)"`. For `ASSET-FONT`: if any file in the same directory is text and contains `SIL Open Font License` (or is named `OFL.txt`), append `" — an open font license file is present in the same folder"`.

- [ ] **Step 1: Failing tests**: `test_rom_by_extension`, `test_rom_by_magic_without_extension` (file `data.bin` starting `NES\x1a`), `test_elf_binary_by_magic`, `test_font_with_ofl_annotated`, `test_plain_text_no_finding`, `test_sha256_set`.
- [ ] **Steps 2–4:** run FAIL → implement → run PASS.
- [ ] **Step 5: Commit** `feat: protected file types detector`.

### Task 5: Circumvention indicators detector

**Files:** Create `scanner/detectors/circumvention.py`; Test `tests/detectors/test_circumvention.py`

Behavior:
- `CIRC-KEYFILE`: file name fnmatches any `circ_keyfiles` (case-insensitive) → path, sha256, description `Matched key file name pattern "<glob>"`.
- `CIRC-KEYWORD`: for each `circ_terms` pattern, wrapped as `(?<![A-Za-z0-9])(?:<regex>)(?![A-Za-z0-9])` case-insensitive, search the file path (line None) and every line of text files; also every `circ_key_formats` pattern on lines. Description `Matched pattern "<name>"`. At most one finding per (file, line, pattern).

- [ ] **Step 1: Failing tests**: `test_keyfile_name`, `test_term_in_text_reports_line`, `test_term_in_path`, `test_word_boundary` (`"crackers"` and `"crackle"` do not match `crack(ed)?`), `test_key_format_line`, `test_description_has_no_line_content` (fixture line `keygen SENTINEL_XYZ` → no finding description contains `SENTINEL_XYZ`).
- [ ] **Steps 2–4:** FAIL → implement → PASS.
- [ ] **Step 5: Commit** `feat: circumvention indicators detector`.

### Task 6: Embedded third-party code detector

**Files:** Create `scanner/detectors/vendor.py`; Test `tests/detectors/test_vendor.py`

Behavior:
- `VENDOR-LICENSE`: files not at repo root whose name matches `LICENSE*|LICENCE*|COPYING*|NOTICE*` (case-insensitive) → path, sha256, description `License file in a subdirectory (suggests bundled third-party code)`.
- `VENDOR-COPYRIGHT`: in the first 30 lines of each text file, regex `(?i)copyright\s*(?:\(c\)|©)?\s*(?:\d{4}(?:\s*[-,]\s*\d{4})*)?\s*,?\s*(?P<holder>[^\n<>]{2,80})`. Normalize holder and repo owner (lowercase, keep `[a-z0-9]`). Finding if normalized owner is not a substring of normalized holder. One finding per file (first matching line), description `Copyright notice naming a holder other than the repository owner` — the holder is **not** included.
- Skip root license files (handled by license detector).

- [ ] **Step 1: Failing tests**: `test_nested_license`, `test_root_license_ignored`, `test_foreign_copyright`, `test_owner_copyright_ignored` (owner `acme-dev`, header `Copyright (c) 2024 Acme Dev`), `test_one_finding_per_file`, `test_holder_not_in_description`.
- [ ] **Steps 2–4:** FAIL → implement → PASS.
- [ ] **Step 5: Commit** `feat: embedded third-party code detector`.

### Task 7: Keyword detector

**Files:** Create `scanner/detectors/keywords.py`; Test `tests/detectors/test_keywords.py`

Behavior: global `rules.keywords` → `KW-GLOBAL`, `ctx.extra_keywords` → `KW-REPO` (a keyword in both lists reports as `KW-REPO` only). Match: `(?<!\w)<re.escape(kw)>(?!\w)`, IGNORECASE. Targets: each file path (line None), each line of text files, `meta.description` (path None, description suffix `" in repository description"`), each topic (suffix `" in repository topics"`). Description `Matched keyword "<kw as configured>"` + suffix. One finding per (rule, kw, path, line).

- [ ] **Step 1: Failing tests**: `test_global_in_file_line`, `test_repo_keyword_multiword_case_insensitive` (`"Some Franchise"` matches `some franchise remix`), `test_whole_word_only` (`leaked` not in `unleakedx`), `test_description_and_topics`, `test_keyword_in_both_lists_reports_repo_only`, `test_no_surrounding_text` (sentinel).
- [ ] **Steps 2–4:** FAIL → implement → PASS.
- [ ] **Step 5: Commit** `feat: keyword detector`.

### Task 8: DMCA notice history detector

**Files:** Create `scanner/detectors/dmca.py`; Test `tests/detectors/test_dmca.py`

**Interfaces:**
- Produces: `@dataclass DmcaNotice(rel: str, date: str | None, text: str)` (text lowercased); `class DmcaIndex` with `DmcaIndex.load(dmca_dir: Path) -> DmcaIndex` (all `*.md` except root `README.md`; date from filename prefix `YYYY-MM-DD` else None) and `notices: list[DmcaNotice]`; `detect(ctx)`.
- Link base constant: `DMCA_BLOB = "https://github.com/github/dmca/blob/master/"`.

Behavior (`ctx.dmca` None → `[]`):
- repo pattern: `github\.com/<owner>/<name>(?![A-Za-z0-9_.-])` (escaped, lowercased; also tolerate `.git` suffix) → `DMCA-REPO`.
- owner pattern: `github\.com/<owner>(?![A-Za-z0-9_-])` → `DMCA-OWNER` only if the notice did not match `DMCA-REPO`.
- `ctx.parent` set: parent repo pattern → `DMCA-PARENT`.
- Finding: `path=notice.rel`, `line=None`, description `Mentioned in GitHub DMCA notice dated <date or "unknown date">: <DMCA_BLOB + rel>`.
- Works when `ctx.root`/`ctx.meta` are None.

- [ ] **Step 1: Failing tests** (build a tiny fake dmca dir in tmp_path): `test_repo_mention`, `test_owner_only_mention`, `test_repo_mention_not_double_counted_as_owner`, `test_prefix_name_not_matched` (`owner/repo-extra` does not match `owner/repo`), `test_parent_mention`, `test_date_from_filename`, `test_works_without_clone`.
- [ ] **Steps 2–4:** FAIL → implement (append to `DETECTORS`, set `UNAVAILABLE_DETECTORS`) → PASS.
- [ ] **Step 5: Commit** `feat: DMCA notice history detector`.

### Task 9: Fetch, scan orchestration, reports

**Files:**
- Create: `scanner/fetch.py`, `scanner/scan.py`, `scanner/report.py`, `templates/report.md.j2`
- Test: `tests/test_scan.py`, `tests/test_report.py`

**Interfaces:**
- Produces (`scanner/fetch.py`):
  - `class GitHubClient(token: str | None)`: `get_repo(full_name) -> RepoMeta | None` (None on 404/451/403-private), `create_issue(full_name, title, body) -> str` (html_url; raises `GitHubError(reason: str)` on non-2xx). Uses `requests` against `https://api.github.com`, headers `Accept: application/vnd.github+json`, `X-GitHub-Api-Version: 2022-11-28`.
  - `clone(full_name: str, branch: str, dest: Path) -> tuple[str, str]` → `(sha, commit_date_iso)` via `git clone --depth 1 --branch <branch> --single-branch https://github.com/<full_name>.git` then `git log -1 --format=%H%n%cI`. Raises `CloneError`.
- Produces (`scanner/scan.py`):
  - `MAX_FINDINGS_PER_RULE = 50`
  - `apply_ignores(findings, ignores: tuple[IgnoreRule, ...]) -> tuple[list[Finding], list[tuple[Finding, str]]]` (path prefix match on POSIX path; `path=None` ignore matches all findings of that rule)
  - `cap_findings(findings) -> tuple[list[Finding], dict[str, int]]` (sorted by `sort_key`, keep first 50 per rule, return excess counts)
  - `scan_repo(entry: RepoEntry, client, rules: Rules, dmca: DmcaIndex | None, workdir: Path, max_size_mb: int, previous: dict | None, today: str) -> dict` — returns a report dict (below). Never raises for per-repo problems.
  - `run_scan(root: Path, client, dmca_dir: Path | None, now: str) -> dict` — loads `repos.yml`, `rules/`, previous reports and `status.json`; writes each report; deletes report files for repos no longer listed; prunes their `status.notifications` entry; writes `status.json` `{"last_run": now, "results": {repo: status}, "notifications": {...}}`; returns status dict.
- Produces (`scanner/report.py`):
  - `SCHEMA_VERSION = 1`
  - report dict keys: `schema_version, repo, status ("analyzed"|"unavailable"|"error"), reason (str|None), unavailable_since (str|None), branch, analyzed_commit {sha, date} | None, license (str|None), summary {category_key: int} , not_evaluated [str], findings [finding dict], suppressed [{finding..., reason}], truncated {rule_id: int}`. Finding dict = dataclass fields.
  - `write_report(report: dict, reports_dir: Path) -> None` writes `<owner>/<repo>.json` (`json.dumps(sort_keys=True, indent=2, ensure_ascii=False) + "\n"`) and `.md` from `templates/report.md.j2`.
  - `summary_label(count: int) -> str`: 0 → `Nothing found`, 1 → `1 finding`, n → `n findings`.

Status rules in `scan_repo`:
- `get_repo` None → `unavailable`; `unavailable_since` = previous report's value if previous status was `unavailable`, else `today`. Still run `UNAVAILABLE_DETECTORS`.
- `meta.size_kb > max_size_mb * 1024` → `error`, reason `exceeds size limit of <n> MB`, no clone.
- `CloneError` → `error`, reason `clone failed`.
- Otherwise run all `DETECTORS`, apply ignores, cap, sort. The clone dir is removed in `finally`.

The report `.md` follows spec §6.7 exactly (header line, disclaimer quote with methodology link `../../methodology.md` relative or site URL, Summary table incl. Not evaluated rows, Details grouped by category title, Suppressed section, "and X more occurrences" lines). For `unavailable`/`error`: header + disclaimer + `Could not be analyzed: <reason>` (+ "unavailable since") + DMCA details if any.

- [ ] **Step 1: Failing tests** (`tests/test_scan.py`, with a `FakeClient` and monkeypatched `clone` that copies a fixture dir):
  - `test_apply_ignores_prefix_and_rule_wide`
  - `test_cap_findings_counts_excess` (60 findings same rule → 50 kept, `{"ASSET-MEDIA": 10}`)
  - `test_scan_repo_analyzed_end_to_end` (fixture with a `.nes` file and `keygen` line → findings in both categories, summary counts match)
  - `test_unavailable_keeps_since_and_runs_dmca` (previous report `unavailable_since: "2026-11-01"` → preserved; dmca finding present)
  - `test_size_limit_error_no_clone` (clone mock asserts not called)
  - `test_one_repo_failure_does_not_stop_run` (`run_scan` with 2 repos, first clone raises → second still analyzed, status has both)
  - `test_removed_repo_report_deleted_and_notification_pruned`
  - `test_rerun_byte_identical` (run twice, compare file bytes)
  - `test_no_content_leak` (fixture where a line `keygen leaked SENTINEL_9f3a` and a file `Copyright (c) SENTINEL_9f3a Corp`; assert `SENTINEL_9f3a` absent from `.md` and `.json`)
  - `tests/test_report.py`: `test_summary_labels`, `test_md_contains_disclaimer_and_not_evaluated_rows`, `test_md_has_no_forbidden_words` (assert none of `infring`, `illegal`, `safe`, `violation` in rendered md for a full fixture).
- [ ] **Step 2: Run** `pytest tests/test_scan.py tests/test_report.py -v` → FAIL.
- [ ] **Step 3: Implement** `fetch.py`, `report.py` + template, `scan.py`.
- [ ] **Step 4: Run** full suite `pytest -v` → PASS.
- [ ] **Step 5: Commit** `feat: scan orchestration and report generation`.

### Task 10: Owner notification

**Files:** Create `scanner/notify.py`, `templates/notify_issue.md.j2`; Test `tests/test_notify.py`

**Interfaces:**
- Consumes: `load_config`, `GitHubClient.get_repo/create_issue`, `GitHubError`, report JSON files.
- Produces: `ISSUE_TITLE = "A VIgil report for this repository is available"`; `notify_owners(root: Path, client: GitHubClient | None, site_url: str, project_repo: str, now: str) -> dict` — reads/updates/writes `status.json["notifications"]`, returns it.

Behavior:
- Candidates: entries with `notify: true`, report `status == "analyzed"`, no existing `notifications[repo]` record.
- `config.notifications_enabled is False` → log `notifications disabled in repos.yml`, create nothing, record nothing, return unchanged. Checked first.
- `client is None` (no `NOTIFY_TOKEN`) → log `notification skipped: NOTIFY_TOKEN not set`, record nothing (so it is sent once a token exists).
- `meta.archived` → record `{"notified_at": None, "issue_url": None, "error": "repository is archived"}`; `not meta.has_issues` → error `issues are disabled`; `GitHubError` → error `<reason>`. Error records are never retried.
- Success → `{"notified_at": now, "issue_url": url, "error": None}`.
- Body = spec §6.5 text verbatim with links: report page `<site_url>/repos/<owner>/<repo>.html`, project `https://github.com/<project_repo>`, methodology `<site_url>/methodology.html`, dispute form `https://github.com/<project_repo>/issues/new?template=dispute-or-removal.yml`. Body contains no findings.
- Report page shows "Owner notification: not delivered (<error>)" when an error record exists: `site.py` reads `status.json` (Task 11).

- [ ] **Step 1: Failing tests** (FakeClient; all except the first set `notifications_enabled: true`): `test_disabled_globally_creates_and_records_nothing`, `test_notifies_once` (second call creates no issue), `test_skips_without_client`, `test_archived_recorded_not_retried`, `test_issues_disabled_recorded`, `test_api_error_recorded`, `test_notify_false_skipped`, `test_unavailable_report_not_notified`, `test_body_has_links_and_no_findings` (rule ids from report absent from body), `test_readded_repo_notified_again` (record pruned by run_scan → notified again).
- [ ] **Steps 2–4:** FAIL → implement → PASS.
- [ ] **Step 5: Commit** `feat: one-time owner notification`.

### Task 11: Static site and methodology

**Files:** Create `scanner/site.py`, `templates/site/*.j2`, `templates/site/style.css`, `docs/methodology.md` (generated); Test `tests/test_site.py`

**Interfaces:**
- Produces: `build_site(root: Path, out_dir: Path, project_repo: str) -> None` → `index.html`, `repos/<owner>/<repo>.html`, `methodology.html`, `style.css`; `write_methodology(rules: Rules, path: Path) -> None`.

Behavior:
- Index: table sorted by repo — repo, status, analyzed commit (short sha + date), one count column per category (or "—" for not analyzed), link. Disclaimer at top, last run time from `status.json`. Link to inclusion-request form.
- Repo page: same content as report md (rendered from the JSON, not by converting Markdown), plus "History" link `https://github.com/<project_repo>/commits/main/reports/<owner>/<repo>.json`, owner notification line if error record exists.
- Methodology: every catalog rule grouped by category: id, title, description, rationale; plus the Not evaluated list and disclaimer. `write_methodology` emits the same content as Markdown to `docs/methodology.md`.
- Jinja2 autoescape on for HTML. Plain CSS, readable in light and dark (`prefers-color-scheme`), no alert colors, no JS.

- [ ] **Step 1: Failing tests**: `test_index_lists_repos_and_disclaimer`, `test_repo_page_has_history_link`, `test_methodology_lists_all_rule_ids`, `test_html_escapes_paths` (a finding path `a<b>.txt` rendered escaped), `test_no_content_leak_in_html` (reuse Task 9 sentinel fixture through `run_scan` then `build_site`).
- [ ] **Steps 2–4:** FAIL → implement → PASS.
- [ ] **Step 5: Commit** `feat: static site and methodology`.

### Task 12: CLI, workflow, Issue templates, README

**Files:** Create `scanner/__main__.py`, `.github/workflows/scan.yml`, `.github/ISSUE_TEMPLATE/inclusion-request.yml`, `.github/ISSUE_TEMPLATE/dispute-or-removal.yml`, `.github/ISSUE_TEMPLATE/config.yml` (`blank_issues_enabled: false`), `README.md`; Test `tests/test_cli.py`

**Interfaces:** CLI subcommands (argparse), all operating on cwd as `root`:
- `scan [--dmca-dir PATH]` → `run_scan(root, GitHubClient(env GITHUB_TOKEN), dmca_dir, now=UTC ISO seconds)`
- `notify` → `notify_owners(root, GitHubClient(env NOTIFY_TOKEN) if set else None, env SITE_URL, env GITHUB_REPOSITORY, now)`
- `site --out PATH` → `build_site(root, out, env GITHUB_REPOSITORY)`
- `methodology` → `write_methodology(load_rules(root/"rules"), root/"docs/methodology.md")`

Workflow `scan.yml`:
- `on: schedule: - cron: "17 6 * * *"` (daily; comment explaining how to switch to every 2 days: `"17 6 */2 * *"`) and `workflow_dispatch`.
- `permissions: contents: write, pages: write, id-token: write`; `concurrency: group: scan, cancel-in-progress: false`.
- Job `scan` (ubuntu-latest, `timeout-minutes: 300`): checkout → setup-python 3.12 → `pip install -r requirements.txt` → `git clone --depth 1 https://github.com/github/dmca.git .work/dmca` → `python -m scanner scan --dmca-dir .work/dmca` → `python -m scanner methodology` → commit & push `reports/ status.json docs/methodology.md` as `vigil-bot` (commit message `chore: scan <date>`; `status.json` always changes) → `python -m scanner notify` with `NOTIFY_TOKEN: ${{ secrets.NOTIFY_TOKEN }}`, `SITE_URL: ${{ vars.SITE_URL }}` → commit & push `status.json` if changed → `python -m scanner site --out _site` → `actions/upload-pages-artifact@v3` (`path: _site`).
- Job `deploy` (needs scan, `environment: github-pages`): `actions/deploy-pages@v4`.

Issue forms (English): inclusion-request fields — repository URL (required), reason (required), relationship to the repo (dropdown: owner / maintainer / dependent user / other), acknowledgement checkbox "I understand reports are public and describe automated findings only". Dispute-or-removal — repository, type (dropdown: report correction / removal request / other), details.

README: what it is, disclaimer, site link (`SITE_URL` placeholder), how inclusion works (Issue → manual approval → `repos.yml`), what is and is not evaluated, how notifications work, setup for maintainers (enable Pages with "GitHub Actions" source, set `vars.SITE_URL`, optional `secrets.NOTIFY_TOKEN` classic PAT `public_repo` from a bot account), how to edit `repos.yml` incl. `notify`, `keywords`, `ignore`.

- [ ] **Step 1: Failing tests**: `test_cli_scan_invokes_run_scan` (monkeypatch), `test_cli_notify_without_token_passes_none`, `test_workflow_yaml_valid` (yaml loads; has `schedule`, `workflow_dispatch`, `deploy-pages` step; scan job references `secrets.NOTIFY_TOKEN`), `test_issue_forms_valid_yaml`.
- [ ] **Steps 2–4:** FAIL → implement → PASS.
- [ ] **Step 5: Local smoke run** (needs network): add a small public repo to a temp copy of `repos.yml`, run `python -m scanner scan --dmca-dir <shallow dmca clone>` and `python -m scanner site --out _site`; open `_site/index.html`; confirm report renders and no content excerpts. Do not run `notify`.
- [ ] **Step 6: Commit** `feat: CLI, scheduled workflow, issue forms and README`.
