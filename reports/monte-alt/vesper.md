# monte-alt/vesper

Analyzed commit: `eeb066d` (2026-12-02) · Branch: `main` · Detected license: GNU General Public License v3.0 (GPL-3.0)

> Notice: automated static analysis. This report describes signals that were found; it is not a judgment about legality and not legal advice. Legal references are general context about U.S. law, not an assessment of this repository.
> Methodology: [docs/methodology.md](../../docs/methodology.md)

## Summary

| Category | Status |
|---|---|
| Project license | Nothing found |
| DMCA notice history | Nothing found |
| Commonly protected file types | 4 findings |
| Circumvention-related indicators | Nothing found |
| Embedded third-party code | 3 findings |
| Keyword matches | 27 findings |
| Copied snippets | Not evaluated |
| Dependency licenses | Not evaluated |
| Subjective analysis (fair use, etc.) | Not evaluated |

## Details

### Project license

#### Detected project license (`LIC-INFO`) — informational

> **Legal context:** 17 U.S.C. §106 gives the copyright holder exclusive rights; a license grants others permission to use the work under stated terms.

[About this rule](../../docs/methodology.md#lic-info)

- `LICENSE` — Detected license: GNU General Public License v3.0 (GPL-3.0)

### Commonly protected file types

#### Font file (`ASSET-FONT`) — 4 findings

> **Legal context:** 17 U.S.C. §106 gives copyright holders exclusive rights to reproduce and distribute their works; on GitHub these rights are usually enforced through §512(c) notices.

> **Common remediation:** If the font is not openly licensed, replace it with an openly licensed font or remove it; otherwise keep its license file next to it.

[About this rule](../../docs/methodology.md#asset-font)

- `crates/vesper-gpu/assets/fonts/Montserrat-Bold.ttf` — Font file (matched by extension) — an open font license file is present in the same folder
- `crates/vesper-gpu/assets/fonts/Montserrat-Medium.ttf` — Font file (matched by extension) — an open font license file is present in the same folder
- `crates/vesper-gpu/assets/fonts/Montserrat-Regular.ttf` — Font file (matched by extension) — an open font license file is present in the same folder
- `crates/vesper-gpu/assets/fonts/Montserrat-SemiBold.ttf` — Font file (matched by extension) — an open font license file is present in the same folder

### Embedded third-party code

#### Copyright notice naming another holder (`VENDOR-COPYRIGHT`) — 3 findings

> **Legal context:** 17 U.S.C. §1202 protects the integrity of copyright management information, such as copyright notices, against removal or alteration.

> **Common remediation:** If the file came from another project, keep its original notice intact and include that project's license text.

[About this rule](../../docs/methodology.md#vendor-copyright)

- `crates/vesper-formats/src/texture.rs`:19 — Copyright notice naming a holder other than the repository owner
- `crates/vesper-gpu/assets/fonts/OFL.txt`:1 — Copyright notice naming a holder other than the repository owner
- `crates/vesper-shader/src/gfx10/opcodes.rs`:4 — Copyright notice naming a holder other than the repository owner

### Keyword matches

#### Keyword match (global list) (`KW-GLOBAL`) — 26 findings

> **Legal context:** No specific DMCA provision; such terms can accompany material distributed without the right holder's permission, which 17 U.S.C. §106 reserves to the holder.

> **Common remediation:** If the referenced material belongs to someone else, confirm that it is distributed with permission.

[About this rule](../../docs/methodology.md#kw-global)

- `.cursor/rules/vesper.mdc`:14 — Matched keyword "proprietary"
- `.github/ISSUE_TEMPLATE/bug_launcher.yml`:60 — Matched keyword "proprietary"
- `.github/ISSUE_TEMPLATE/bug_runtime.yml`:13 — Matched keyword "proprietary"
- `.github/ISSUE_TEMPLATE/bug_runtime.yml`:26 — Matched keyword "proprietary"
- `.github/ISSUE_TEMPLATE/telemetry_report.yml`:13 — Matched keyword "proprietary"
- `.github/ISSUE_TEMPLATE/telemetry_report.yml`:24 — Matched keyword "proprietary"
- `.github/PULL_REQUEST_TEMPLATE.md`:31 — Matched keyword "proprietary"
- `.github/copilot-instructions.md`:7 — Matched keyword "proprietary"
- `.gitignore`:2 — Matched keyword "proprietary"
- `AGENTS.md`:36 — Matched keyword "leaked executable"
- `AGENTS.md`:36 — Matched keyword "leaked"
- `CLAUDE.md`:9 — Matched keyword "proprietary"
- `CONTRIBUTING.md`:42 — Matched keyword "proprietary"
- `LICENSE`:65 — Matched keyword "proprietary"
- `LICENSE`:670 — Matched keyword "proprietary"
- `LICENSE`:671 — Matched keyword "proprietary"
- `README.md`:26 — Matched keyword "proprietary"
- `crates/vesper-gpu/src/ambient.rs`:825 — Matched keyword "leaked"
- `crates/vesper-gpu/src/port_descriptors.rs`:178 — Matched keyword "leaked"
- `crates/vesper-gpu/src/port_descriptors.rs`:561 — Matched keyword "leaked"
- `crates/vesper-gpu/src/shadow.rs`:8834 — Matched keyword "leaked"
- `crates/vesper-gpu/src/shadow.rs`:8842 — Matched keyword "leaked"
- `crates/vesper-loader/src/thunks.rs`:37 — Matched keyword "leaked"
- `crates/vesper-loader/src/thunks.rs`:134 — Matched keyword "leaked"
- `crates/vesper-loader/src/tls.rs`:141 — Matched keyword "leaked"
- `docs/asset-policy.md`:5 — Matched keyword "proprietary"

#### Keyword match (supply-your-own-copy instructions) (`KW-OWNCOPY`) — 1 finding

> **Legal context:** 17 U.S.C. §106 (reproduction and distribution of the game files) and §512(c) notice-and-takedown, as applied by GitHub's DMCA Takedown Policy.

> **Common remediation:** If the project only works with one specific copyrighted game build, documenting where its files come from is commonly reviewed together with the rest of the README.

[About this rule](../../docs/methodology.md#kw-owncopy)

- `vesper.example.toml`:7 — Matched keyword "your own dump"

---
Generated by [VIgil](../../README.md) — Verification & Integrity Guard for Intellectual Licensing. The history of this report is the git history of this file.
