# tshadofr/Leila

Analyzed commit: `82424d1` (2026-12-05) · Branch: `main` · Detected license: GNU General Public License v3.0 (GPL-3.0)

> Notice: automated static analysis. This report describes signals that were found; it is not a judgment about legality and not legal advice. Legal references are general context about U.S. law, not an assessment of this repository.
> Methodology: [docs/methodology.md](../../docs/methodology.md)

## Summary

| Category | Status |
|---|---|
| Project license | Nothing found |
| DMCA notice history | Nothing found |
| Commonly protected file types | Nothing found |
| Circumvention-related indicators | Nothing found |
| Embedded third-party code | 6 findings |
| Keyword matches | 26 findings |
| Copied snippets | Not evaluated |
| Dependency licenses | Not evaluated |
| Subjective analysis (fair use, etc.) | Not evaluated |

## Details

### Project license

#### Detected project license (`LIC-INFO`) — informational

> **Legal context:** 17 U.S.C. §106 gives the copyright holder exclusive rights; a license grants others permission to use the work under stated terms.

[About this rule](../../docs/methodology.md#lic-info)

- `LICENSE` — Detected license: GNU General Public License v3.0 (GPL-3.0)

### Embedded third-party code

#### Copyright notice naming another holder (`VENDOR-COPYRIGHT`) — 4 findings

> **Legal context:** 17 U.S.C. §1202 protects the integrity of copyright management information, such as copyright notices, against removal or alteration.

> **Common remediation:** If the file came from another project, keep its original notice intact and include that project's license text.

[About this rule](../../docs/methodology.md#vendor-copyright)

- `engine/base-d/THIRD-PARTY-NOTICES.txt`:9 — Copyright notice naming a holder other than the repository owner
- `engine/base-d/crates/leila-gpu/src/sharpen/NIS_Main.hlsl`:3 — Copyright notice naming a holder other than the repository owner
- `engine/base-d/crates/leila-gpu/src/sharpen/NIS_Scaler.hlsli`:3 — Copyright notice naming a holder other than the repository owner
- `engine/base-d/crates/leila-gpu/src/sharpen/cas.hlsl`:7 — Copyright notice naming a holder other than the repository owner

#### License file in a subdirectory (`VENDOR-LICENSE`) — 2 findings

> **Legal context:** 17 U.S.C. §106 and the bundled code's own license, which usually requires keeping its license text; terms and conditions for use of a work are copyright management information under §1202(c)(6).

> **Common remediation:** If the bundled code's license requires attribution, keep this file with the code and mention it in the project's documentation.

[About this rule](../../docs/methodology.md#vendor-license)

- `engine/base-d/LICENSE` — A license or notice file outside the repository root, which usually indicates bundled third-party code.
- `engine/base-d/crates/leila-gpu/src/sharpen/LICENSE` — A license or notice file outside the repository root, which usually indicates bundled third-party code.

### Keyword matches

#### Keyword match (global list) (`KW-GLOBAL`) — 18 findings

> **Legal context:** No specific DMCA provision; such terms can accompany material distributed without the right holder's permission, which 17 U.S.C. §106 reserves to the holder.

> **Common remediation:** If the referenced material belongs to someone else, confirm that it is distributed with permission.

[About this rule](../../docs/methodology.md#kw-global)

- `LICENSE`:65 — Matched keyword "proprietary"
- `LICENSE`:670 — Matched keyword "proprietary"
- `LICENSE`:671 — Matched keyword "proprietary"
- `engine/base-d/LICENSE`:65 — Matched keyword "proprietary"
- `engine/base-d/LICENSE`:670 — Matched keyword "proprietary"
- `engine/base-d/LICENSE`:671 — Matched keyword "proprietary"
- `engine/base-d/apps/leila/src/run.rs`:1629 — Matched keyword "leaked"
- `engine/base-d/crates/leila-gpu/src/host.rs`:18257 — Matched keyword "leaked"
- `engine/base-d/crates/leila-gpu/src/host/sweeper.rs`:314 — Matched keyword "leaked"
- `engine/base-d/crates/leila-gpu/src/host/sweeper.rs`:320 — Matched keyword "leaked"
- `engine/base-d/crates/leila-gpu/src/host/sweeper.rs`:338 — Matched keyword "leaked"
- `engine/base-d/crates/leila-gpu/src/host/sweeper.rs`:375 — Matched keyword "leaked"
- `engine/base-d/crates/leila-gpu/src/host/sweeper.rs`:385 — Matched keyword "leaked"
- `engine/base-d/crates/leila-gpu/src/shadow.rs`:3687 — Matched keyword "leaked"
- `engine/base-d/crates/leila-gpu/src/shadow.rs`:3688 — Matched keyword "leaked"
- `engine/base-d/crates/leila-gpu/src/shadow.rs`:3690 — Matched keyword "leaked"
- `engine/base-d/crates/leila-gpu/src/shadow.rs`:3691 — Matched keyword "leaked"
- `engine/patches/0002.patch`:315 — Matched keyword "XDK"

#### Keyword match (supply-your-own-copy instructions) (`KW-OWNCOPY`) — 1 finding

> **Legal context:** 17 U.S.C. §106 (reproduction and distribution of the game files) and §512(c) notice-and-takedown, as applied by GitHub's DMCA Takedown Policy.

> **Common remediation:** If the project only works with one specific copyrighted game build, documenting where its files come from is commonly reviewed together with the rest of the README.

[About this rule](../../docs/methodology.md#kw-owncopy)

- `engine/base-d/apps/leila/src/play.rs`:1555 — Matched keyword "your own dump"

#### Keyword match (game and publisher names) (`KW-PORTWATCH`) — 7 findings

> **Legal context:** 17 U.S.C. §106 reserves reproduction, derivative works and distribution to the right holder; §512(c) is the notice-and-takedown process GitHub applies. Names themselves are trademark matters, outside the DMCA.

> **Common remediation:** If the referenced material belongs to someone else, confirm that it is distributed with permission.

[About this rule](../../docs/methodology.md#kw-portwatch)

- `launcher/src/components/Credits.tsx`:23 — Matched keyword "Grand Theft Auto"
- `launcher/src/components/Credits.tsx`:23 — Matched keyword "Rockstar"
- `launcher/src/components/Credits.tsx`:23 — Matched keyword "Take-Two"
- `launcher/src/screens/Library.tsx`:170 — Matched keyword "Rockstar"
- `launcher/src/screens/Settings.tsx`:437 — Matched keyword "Grand Theft Auto"
- `launcher/src/screens/Settings.tsx`:437 — Matched keyword "Rockstar"
- `launcher/src/screens/Settings.tsx`:437 — Matched keyword "Take-Two"

---
Generated by [VIgil](../../README.md) — Verification & Integrity Guard for Intellectual Licensing. The history of this report is the git history of this file.
