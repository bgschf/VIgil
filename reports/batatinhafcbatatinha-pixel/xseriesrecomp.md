# batatinhafcbatatinha-pixel/xseriesrecomp

Analyzed commit: `c231559` (2026-12-04) · Branch: `main` · Detected license: GNU General Public License v3.0 (GPL-3.0)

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
| Keyword matches | 25 findings |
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

#### Copyright notice naming another holder (`VENDOR-COPYRIGHT`) — 2 findings

> **Legal context:** 17 U.S.C. §1202 protects the integrity of copyright management information, such as copyright notices, against removal or alteration.

> **Common remediation:** If the file came from another project, keep its original notice intact and include that project's license text.

[About this rule](../../docs/methodology.md#vendor-copyright)

- `runtime/crates/victory-formats/src/texture.rs`:19 — Copyright notice naming a holder other than the repository owner
- `runtime/crates/victory-shader/src/gfx10/opcodes.rs`:4 — Copyright notice naming a holder other than the repository owner

#### License file in a subdirectory (`VENDOR-LICENSE`) — 4 findings

> **Legal context:** 17 U.S.C. §106 and the bundled code's own license, which usually requires keeping its license text; terms and conditions for use of a work are copyright management information under §1202(c)(6).

> **Common remediation:** If the bundled code's license requires attribution, keep this file with the code and mention it in the project's documentation.

[About this rule](../../docs/methodology.md#vendor-license)

- `runtime/LICENSE` — A license or notice file outside the repository root, which usually indicates bundled third-party code.
- `third_party/tombox-pe/LICENSE-APACHE` — A license or notice file outside the repository root, which usually indicates bundled third-party code.
- `third_party/tombox-pe/LICENSE-GPL` — A license or notice file outside the repository root, which usually indicates bundled third-party code.
- `third_party/tombox-pe/LICENSE-MIT` — A license or notice file outside the repository root, which usually indicates bundled third-party code.

### Keyword matches

#### Keyword match (global list) (`KW-GLOBAL`) — 15 findings

> **Legal context:** No specific DMCA provision; such terms can accompany material distributed without the right holder's permission, which 17 U.S.C. §106 reserves to the holder.

> **Common remediation:** If the referenced material belongs to someone else, confirm that it is distributed with permission.

[About this rule](../../docs/methodology.md#kw-global)

- `LICENSE`:65 — Matched keyword "proprietary"
- `LICENSE`:670 — Matched keyword "proprietary"
- `LICENSE`:671 — Matched keyword "proprietary"
- `runtime/.gitignore`:2 — Matched keyword "proprietary"
- `runtime/LICENSE`:65 — Matched keyword "proprietary"
- `runtime/LICENSE`:670 — Matched keyword "proprietary"
- `runtime/LICENSE`:671 — Matched keyword "proprietary"
- `runtime/crates/victory-gpu/src/port_descriptors.rs`:200 — Matched keyword "leaked"
- `runtime/crates/victory-loader/src/thunks.rs`:37 — Matched keyword "leaked"
- `runtime/crates/victory-loader/src/thunks.rs`:135 — Matched keyword "leaked"
- `runtime/crates/victory-loader/src/tls.rs`:141 — Matched keyword "leaked"
- `runtime/docs/asset-policy.md`:5 — Matched keyword "proprietary"
- `third_party/tombox-pe/LICENSE-GPL`:65 — Matched keyword "proprietary"
- `third_party/tombox-pe/LICENSE-GPL`:670 — Matched keyword "proprietary"
- `third_party/tombox-pe/LICENSE-GPL`:671 — Matched keyword "proprietary"

#### Keyword match (supply-your-own-copy instructions) (`KW-OWNCOPY`) — 10 findings

> **Legal context:** 17 U.S.C. §106 (reproduction and distribution of the game files) and §512(c) notice-and-takedown, as applied by GitHub's DMCA Takedown Policy.

> **Common remediation:** If the project only works with one specific copyrighted game build, documenting where its files come from is commonly reviewed together with the rest of the README.

[About this rule](../../docs/methodology.md#kw-owncopy)

- Matched keyword "your own dump" in 1 of the last 39 commit messages (latest 3262e62)
- `README.md`:6 — Matched keyword "your own dump"
- `runtime/README.md`:47 — Matched keyword "your own dump"
- `runtime/README.md`:129 — Matched keyword "legally obtained copy"
- `runtime/README.md`:305 — Matched keyword "your own dump"
- `runtime/apps/victory/src/play.rs`:840 — Matched keyword "your own dump"
- `runtime/docs/README-foxhound.md`:8 — Matched keyword "legally obtained copy"
- `runtime/docs/README-foxhound.md`:45 — Matched keyword "your own dump"
- `runtime/docs/linux-proton.md`:35 — Matched keyword "your own dump"
- `runtime/victory.example.toml`:7 — Matched keyword "your own dump"

---
Generated by [VIgil](../../README.md) — Verification & Integrity Guard for Intellectual Licensing. The history of this report is the git history of this file.
