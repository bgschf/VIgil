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

Each rule in a report carries a short **legal context** (the relevant provision of U.S. copyright law, such as
17 U.S.C. §512, §1201 or §1202) and, where it makes sense, a **common remediation** phrased conditionally
("If …"). These are the same for every repository and are general context, not an assessment of the repository.

## Where the list comes from

The repositories are the projects, tools and Lab builds listed by [PortWatch VI](https://portwatch-vi.xyz/). Every
day a workflow reads PortWatch VI's public data and, if the list changed, opens (or updates) a pull request that
updates [`portwatch.yml`](portwatch.yml). **Nothing is added or removed until the maintainer merges that pull
request.**

- Included: tracked and watchlist projects, toolkit repositories, and the PortWatch Lab builds shown on its home
  page (category `lab`).
- Not included on their own: scout candidates and ignored repositories. A repository PortWatch VI lists as a
  project, tool or Lab build is included even if it also appears in one of those queues.
- Never included: repositories PortWatch VI flags as malware or clones, even when they are also listed elsewhere
  (the sync pull request names them).
- Repositories on GitHub, and on the Forgejo hosts `codefloe.com` and `codeberg.org` (listed as
  `host/owner/name`). Reports for those are under `reports/<host>/`.
- `portwatch.yml` is generated; do not edit it by hand. To tune a PortWatch repository (keywords, exceptions,
  notifications), add an entry for it in `repos.yml`, which takes precedence.

Reports list the rule, the file path and line, and a file hash where useful. **They never reproduce file contents.**
Each rule is described in the [methodology](docs/methodology.md).

Reports are only rewritten when findings or the analyzed commit change, so the git history of each file in
`reports/` is the history of that repository's report. Every report is also available as JSON for automation.

## Notice to repository owners

When the first report for a repository is published, VIgil opens one issue in that repository with a link to the
report, the methodology and the dispute form. The issue contains no findings. It is not repeated on later scans,
and VIgil never opens a second one while an earlier VIgil issue is still open there. Repositories outside GitHub
do not receive this notice.

## Requesting inclusion, corrections or removal

- **Inclusion:** projects tracked by PortWatch VI are added through the sync pull request. For other
  repositories, open an [inclusion request](../../issues/new?template=inclusion-request.yml); the maintainer
  reviews every request manually.
- **Corrections or removal:** open a [dispute or removal request](../../issues/new?template=dispute-or-removal.yml).
