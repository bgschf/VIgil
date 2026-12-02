# VIgil

**Verification & Integrity Guard for Intellectual Licensing**

VIgil publishes neutral, automated static-analysis reports about signals commonly associated with DMCA take-down
risk, for a small, curated list of public GitHub repositories. It is meant for the general public and for people who
depend on those projects and want to understand the risk of a repository disappearing because of a DMCA notice.

**Reports:** https://bgschf.github.io/VIgil/ · raw files in [`reports/`](reports/)

> Notice: automated static analysis. This report describes signals that were found; it is not a judgment about
> legality and not legal advice.

## What a report contains

For each repository, VIgil clones the current state of the default branch and records:

| Category | What is checked |
|---|---|
| Project license | The license GitHub detects, or its absence |
| DMCA notice history | Mentions of the repository, its owner or its parent (for forks) in GitHub's published [DMCA notices](https://github.com/github/dmca) |
| Commonly protected file types | ROMs and disc images, firmware, fonts, audio/video, executables |
| Circumvention-related indicators | Terms, key file names and key formats associated with bypassing protection measures |
| Embedded third-party code | License files in subdirectories and copyright notices naming other holders |
| Keyword matches | Configurable keywords (global and per repository) |

Not evaluated: copied snippets, dependency licenses, and anything that needs human judgment (fair use, ownership).

Reports list the rule, the file path and line, and a file hash where useful. **They never reproduce file contents.**
Each rule is described in the [methodology](docs/methodology.md).

Reports are only rewritten when findings or the analyzed commit change, so the git history of each file in
`reports/` is the history of that repository's report. Every report is also available as JSON for automation.

## Requesting inclusion, corrections or removal

- **Inclusion:** open an [inclusion request](../../issues/new?template=inclusion-request.yml). The maintainer
  reviews every request manually.
- **Corrections or removal:** open a [dispute or removal request](../../issues/new?template=dispute-or-removal.yml).

## For the maintainer

### Approving a repository

Add it to [`repos.yml`](repos.yml) and close the request linking the commit:

```yaml
repos:
  - repo: owner/name
    added: 2026-12-02
    issue: 12              # the inclusion request
    notify: true           # optional, default true
    keywords:              # optional, extra keywords for this repository
      - "Some Franchise Name"
    ignore:                # optional, public and justified exceptions
      - rule: ASSET-ROM
        path: tests/fixtures/
        reason: "Synthetic test files (see issue #15)"
```

Suppressed findings remain visible in the report, with the reason.

### Schedule

The workflow in [`.github/workflows/scan.yml`](.github/workflows/scan.yml) runs daily at 06:17 UTC and can be run
manually from the Actions tab. Each run commits `status.json`, which keeps the scheduled workflow active.

### Owner notifications

When enabled, VIgil opens a single, neutral Issue in each repository the first time its report is published. The
Issue contains only links (report, methodology, dispute form), never findings.

Notifications are **off** by default. To turn them on:

1. Create a classic personal access token with the `public_repo` scope, ideally from a dedicated bot account.
2. Save it as the repository secret `NOTIFY_TOKEN`.
3. Set `notifications_enabled: true` in `repos.yml`.

### Setup

- GitHub Pages: *Settings → Pages → Source: GitHub Actions*.
- Optional variable `SITE_URL` if the site is not served at `https://<owner>.github.io/<repo>`.

### Local development

```bash
pip install -r requirements-dev.txt
python -m pytest
python -m scanner scan --dmca-dir path/to/github-dmca-clone
python -m scanner site --out _site
```

Rules live in [`rules/`](rules/); after editing `rules/catalog.yml`, run `python -m scanner methodology`.
