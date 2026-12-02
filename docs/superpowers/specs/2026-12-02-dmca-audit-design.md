# VIgil — Design

**VIgil** = **V**erification & **I**ntegrity **G**uard for **I**ntellectual **L**icensing
(always written with capital "V" and "I").

Date: 2026-12-02
Status: approved
Repository: `bgschf/VIgil`

## 1. Intent

Publish, openly and continuously, **descriptive and neutral** reports on DMCA take-down risk signals
found in a small, curated set of GitHub repositories.

**Audience:** the general public and, above all, people who **depend** on these projects and want to
assess the risk of the repository disappearing one day because of a DMCA notice.

**What a report is:** a list of what automated static analysis found (which rule fired, in which file
and line, and what that rule looks for), plus an explicit list of what was **not** evaluated.

**What a report is not:** a legal judgment. It never states that a repository is legal, illegal, safe or
infringing. It is not legal advice.

## 2. Goals, non-goals, anti-goals

**Goals**
- Run unattended with no local machine or server: only GitHub Actions and GitHub Pages (free on public repositories).
- Periodic scan (daily or every 2 days, configurable) of every repository on the list.
- One report per repository in Markdown (readable on GitHub) and JSON (for dependents' automation).
- GitHub Pages site with an index and one page per repository.
- Auditable history through git: every change in findings is a commit.
- Inclusion requested via Issue and manually approved by the maintainer.
- The repository owner is notified, through an Issue in their repository, when the first report is available.
- Configurable keyword scanning for terms that may relate to third-party copyrighted material.
- Everything user-facing in English.

**Non-goals (v1)**
- On-demand scans or scans triggered by third parties.
- Subjective analysis (fair use, ownership, code similarity).
- Copied-snippet detection by similarity (SCANOSS and similar), dependency licenses (SBOM), secret scanning.
  These are future work and appear in reports as "not evaluated".
- Full commit-history analysis: only the current state of the default branch.

**Anti-goals (the project fails if it does this, even if it works)**
- Issuing verdicts: no score, traffic light, pass/fail, or words such as "infringes", "illegal" or "safe".
- Republishing material: no excerpt of analyzed file content goes into any report, log, JSON, site page or
  Issue. Only path, line, rule and, where useful, the file's SHA-256 hash.
- Becoming an attack tool: nobody but the maintainer adds a repository to the list.
- Accusatory notifications: the owner notification only says a report is available.

## 3. Constraints

- Standard GitHub Actions runner (4 vCPU, 16 GB RAM, ~14 GB disk, 6 h max job).
- GitHub Actions terms: moderate use, small list. Not mass scanning.
- Scheduled workflows in public repositories are disabled after 60 days without activity; the design must
  guarantee activity (see §6.6).
- The default `GITHUB_TOKEN` cannot open Issues in other repositories; notifications need a separate token (see §6.5).
- Simplicity over completeness.

## 4. Approaches considered

| | Approach | Trade-off |
|---|---|---|
| A | Python script + scheduled Actions, Markdown/JSON reports in the repo | Absolute minimum; no site |
| **B (chosen)** | **A + static site on GitHub Pages generated from the JSON files** | More approachable for the general public, at the cost of an HTML template and a deploy step |
| C | Off-the-shelf suite (ORT / full ScanCode) | More thorough on licenses, but heavy, slow, complex; contradicts simplicity |

The maintainer chose **B**.

## 5. Maintainer decisions

- Limited list; inclusion via Issue, **manually approved**.
- **Scheduled** runs, not on demand; frequency 1–2 days, to be decided (configurable).
- Neutral, impartial reports with no legal judgment and no republished material.
- Public reports in a git repository, plus a site (approach B).
- Audience: general public and dependents assessing risk.
- Owner is notified by an Issue in their repository when a report is ready, with no accusatory language.
- Everything in English.
- Keyword scanning for terms that may relate to copyrighted material.

## 6. Design

### 6.1 Repository layout

```
VIgil/
├── repos.yml                       # approved list (edited only by the maintainer)
├── scanner/                        # Python package
│   ├── __main__.py                 # entrypoint: python -m scanner {scan,site,notify}
│   ├── fetch.py                    # shallow clone + API metadata
│   ├── detectors/                  # one module per category
│   ├── report.py                   # writes .md and .json per repository
│   ├── notify.py                   # owner notification Issues
│   └── site.py                     # builds the static site from the .json files
├── rules/                          # patterns (extensions, names, regex, keywords) in YAML
├── templates/                      # Jinja2: .md report, HTML pages, notification Issue body
├── reports/<owner>/<repo>.md
├── reports/<owner>/<repo>.json
├── status.json                     # last run timestamp/outcome + notification log
├── docs/
│   ├── methodology.md              # what each rule looks for and why (public; generated from rules/)
│   └── superpowers/specs/          # this document
├── .github/
│   ├── ISSUE_TEMPLATE/inclusion-request.yml
│   ├── ISSUE_TEMPLATE/dispute-or-removal.yml
│   └── workflows/scan.yml
└── README.md                       # what it is, disclaimer, site link, how to request inclusion
```

### 6.2 Inclusion flow (manual, no automation)

1. Someone opens an Issue using the **"Inclusion request"** form (repository URL and reason).
2. The maintainer decides. Approval = add it to `repos.yml` and close the Issue linking the commit.
   Rejection = close with a comment.
3. Disputes/removal: **"Dispute or removal"** form, handled the same way.

`repos.yml` format (proposal):

```yaml
max_repo_size_mb: 1000
repos:
  - repo: owner/name
    added: 2026-12-02
    issue: 12              # originating Issue, for traceability
    notify: true           # default true; maintainer can turn off per repo
    keywords:              # optional, repo-specific extra keywords (see §6.4)
      - "Some Franchise Name"
    ignore:                # optional: public, justified exceptions
      - rule: ASSET-ROM
        path: tests/fixtures/
        reason: "Synthetic test files (see issue #15)"
```

Suppressed findings are shown in the report as "suppressed by exception: <reason>", never hidden.

### 6.3 Scheduled run (`scan.yml`)

- Triggers: `schedule` (cron, initially daily) and `workflow_dispatch` (maintainer testing only).
- Steps:
  1. Check out VIgil; set up Python 3.12; `pip install -r requirements.txt`.
  2. Shallow clone of `github/dmca` (used by the notice-history detector).
  3. For each listed repository: API metadata → `git clone --depth 1` of the default branch into a temp dir
     → run detectors → write `reports/<owner>/<repo>.{md,json}` → delete clone.
  4. Write `status.json`.
  5. Commit and push `reports/` and `status.json` using `GITHUB_TOKEN` (`contents: write`).
  6. Notify owners (§6.5). Runs after the push so the Issue links to a report that already exists.
  7. Build the site (`python -m scanner site`) and publish with `actions/upload-pages-artifact` +
     `actions/deploy-pages`. The HTML is not committed.
- A failure on one repository (deleted, made private, over size limit) does not fail the job. The report
  records "could not be analyzed: <reason>".
- A repository that no longer exists is relevant to dependents: record "unavailable since <date>" and, if a
  matching notice exists in github/dmca, link it.

### 6.4 Detectors (v1)

Each detector receives the cloned directory and metadata and returns findings:
`{rule_id, category, path, line|null, file_sha256|null, description}`. Never content.

| Category | Rule(s) | How |
|---|---|---|
| **Project license** | `LIC-NONE`, `LIC-UNRECOGNIZED`, `LIC-INFO` | GitHub API `license` field (powered by licensee) + presence of LICENSE/COPYING. Informational: records the detected license. |
| **DMCA notice history** | `DMCA-REPO`, `DMCA-OWNER`, `DMCA-PARENT` | Search `github/dmca` notices for mentions of the repository URL, its owner, and its parent repository (if a fork). Lists notice file, date and link. |
| **Commonly protected file types** | `ASSET-ROM`, `ASSET-FIRMWARE`, `ASSET-FONT`, `ASSET-MEDIA`, `ASSET-BINARY` | Extension + magic bytes (console ROMs, disc images, BIOS/firmware, fonts, audio/video, executables). Fonts accompanied by a recognized open font license (OFL etc.) in the same folder are recorded as informational. |
| **Circumvention-related indicators (§1201)** | `CIRC-KEYWORD`, `CIRC-KEYFILE` | Regex on file names and text: terms (keygen, crack, DRM bypass…), well-known key file names, key formats. Report shows only file, line and which pattern matched. |
| **Embedded third-party code** | `VENDOR-LICENSE`, `VENDOR-COPYRIGHT` | License files in subdirectories, and `Copyright (c) <holder>` headers whose holder differs from the repo owner. Informational: indicates third-party code, not infringement. |
| **Keyword matches** | `KW-GLOBAL`, `KW-REPO` | Case-insensitive, whole-word match of configured keywords against file paths, text file contents, README, repository description and topics. Global list in `rules/keywords.yml` (e.g. brand/franchise names, titles of well-known works, "leaked", "proprietary", "confidential", "internal use only"); per-repo extras in `repos.yml`. The report shows the matched **keyword** (maintainer-defined, safe to publish), path and line, never the surrounding text. |

Patterns live in `rules/*.yml` so the maintainer can tune them without touching code. Each rule has an id,
a plain-language description and a rationale; `docs/methodology.md` is generated from them.

Limits: skip `.git/`; skip files over N MB for text/regex/keyword matching (they still count for file-type
rules); cap at M findings per rule per repository (the rest becomes "and X more occurrences").

### 6.5 Owner notification

- **When:** once, the first time a report for that repository is published. Later report changes do not open
  new Issues (the report history is on the site and in git). Exception: if the maintainer removes and later
  re-adds a repository, it is notified again.
- **How:** open an Issue in the owner's repository with a fixed, neutral template, for example:

  > **Title:** A VIgil report for this repository is available
  >
  > Hello! This repository is included in [VIgil](<link>), a public project that publishes automated
  > static-analysis reports about signals commonly associated with DMCA take-down risk.
  >
  > Your report: <link to page>
  >
  > The report only describes what automated rules found; it makes no legal judgment and is not legal
  > advice. Methodology: <link>. If you believe something is wrong, or you would like this repository
  > removed from the list, please open an issue here: <link to dispute form>.
  >
  > No action is required. This is a one-time notice.

  The Issue body contains **no findings**, only the link.
- **Token:** the default `GITHUB_TOKEN` cannot write to other repositories. Use a classic PAT with
  `public_repo` scope stored as the secret `NOTIFY_TOKEN`, ideally from a dedicated bot account so Issues do
  not come from the maintainer's personal account. If the secret is missing, notification is skipped and
  logged; scanning still works.
- **Record:** `status.json` stores `{repo, notified_at, issue_url}` so the notification is never repeated.
- **If it can't be delivered** (Issues disabled, archived repo, API error): record the reason in `status.json`,
  don't retry daily, and show "owner notification: not delivered (<reason>)" on the report page.
- Per-repo `notify: false` lets the maintainer turn it off.
- **Global switch:** top-level `notifications_enabled` in `repos.yml`, default `false`. While false, no
  Issue is ever opened and nothing is recorded, so every repository is notified once the switch is turned
  on. It starts **off**; the maintainer turns it on only after the project is fully working.

### 6.6 Activity and history (60-day rule)

- Report `.md`/`.json` files do **not** contain the run timestamp, only the analyzed commit and its date.
  They change only when findings or the analyzed code change, so `git log` is a clean history.
- `status.json` holds the last run timestamp and is committed **every run**, keeping the repository active so
  the cron is never disabled.

### 6.7 Report content

Structure of each `reports/<owner>/<repo>.md` (and matching site page):

```
# owner/repo
Analyzed commit: abc1234 (2026-11-30) · Branch: main · Detected license: MIT

> Notice: automated static analysis. This report describes signals that were found; it is not a
> judgment about legality and not legal advice. Methodology: <link>

## Summary
| Category                               | Status          |
|----------------------------------------|-----------------|
| Project license                        | 1 finding       |
| DMCA notice history                    | Nothing found   |
| Commonly protected file types          | 3 findings      |
| Circumvention-related indicators       | Nothing found   |
| Embedded third-party code              | 2 findings      |
| Keyword matches                        | 1 finding       |
| Copied snippets                        | Not evaluated   |
| Dependency licenses                    | Not evaluated   |
| Subjective analysis (fair use, etc.)   | Not evaluated   |

## Details
### Commonly protected file types
- `ASSET-ROM` — roms/game.nes — Extension and signature of a console ROM. [about this rule]
...
```

Fixed, neutral vocabulary: "finding", "nothing found", "not evaluated", "could not be analyzed".
No alert colors.

The JSON carries the same data plus `schema_version`.

### 6.8 Site (GitHub Pages)

- Built with Jinja2 from the JSON files: index page with a table (repository, analyzed commit, findings
  count per category, link) + one page per repository + methodology page + disclaimer.
- Each page has a "history" link to the GitHub `git log` of that report file.
- Plain HTML/CSS, no JS framework.

### 6.9 Technology

Python 3.12; dependencies: `pyyaml`, `jinja2`, `requests`. No ScanCode or external tools in v1; `git` is
already on the runner.

## 7. Calls made by the designer (review)

- Public, justified per-repo exceptions (`ignore`) to handle false positives without hiding anything.
- Run timestamp isolated in `status.json` (clean history + cron always active).
- Default branch only, current state only.
- Snippets, dependencies and secrets out of v1, listed as "not evaluated".
- Initial cron: daily.
- Max repository size: 1 GB (configurable).
- Owner notified **once**, on the first report, with no findings in the Issue body.
- Notification via a classic PAT (ideally from a dedicated bot account) in secret `NOTIFY_TOKEN`.
- Keywords are whole-word, case-insensitive; matched keyword is shown, surrounding text never is.

## 8. Left to the builder

- Concrete extensions, magic bytes, regex and initial keyword list in `rules/` (tested with synthetic files).
- Search strategy over `github/dmca` (URL normalization, `github.com/owner/repo` variants).
- Site visual layout.
- Tests: each detector against a fixture directory; one end-to-end test against a small repository;
  notification tested against a mocked GitHub API.
