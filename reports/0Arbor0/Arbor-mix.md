# 0Arbor0/Arbor-mix

Analyzed commit: `350fbe0` (2026-12-02) · Branch: `main` · Detected license: GNU General Public License v3.0 (GPL-3.0)

> Notice: automated static analysis. This report describes signals that were found; it is not a judgment about legality and not legal advice. Legal references are general context about U.S. law, not an assessment of this repository.
> Methodology: [docs/methodology.md](../../docs/methodology.md)

## Summary

| Category | Status |
|---|---|
| Project license | Nothing found |
| DMCA notice history | Nothing found |
| Commonly protected file types | Nothing found |
| Circumvention-related indicators | Nothing found |
| Embedded third-party code | 3 findings |
| Keyword matches | 31 findings |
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

- `crates/victory-formats/src/texture.rs`:19 — Copyright notice naming a holder other than the repository owner
- `crates/victory-shader/src/gfx10/opcodes.rs`:4 — Copyright notice naming a holder other than the repository owner

#### License file in a subdirectory (`VENDOR-LICENSE`) — 1 finding

> **Legal context:** 17 U.S.C. §106 and the bundled code's own license, which usually requires keeping its license text; terms and conditions for use of a work are copyright management information under §1202(c)(6).

> **Common remediation:** If the bundled code's license requires attribution, keep this file with the code and mention it in the project's documentation.

[About this rule](../../docs/methodology.md#vendor-license)

- `apps/victory/src/notice.rs` — A license or notice file outside the repository root, which usually indicates bundled third-party code.

### Keyword matches

#### Keyword match (global list) (`KW-GLOBAL`) — 8 findings

> **Legal context:** No specific DMCA provision; such terms can accompany material distributed without the right holder's permission, which 17 U.S.C. §106 reserves to the holder.

> **Common remediation:** If the referenced material belongs to someone else, confirm that it is distributed with permission.

[About this rule](../../docs/methodology.md#kw-global)

- `.gitignore`:2 — Matched keyword "proprietary"
- `LICENSE`:65 — Matched keyword "proprietary"
- `LICENSE`:670 — Matched keyword "proprietary"
- `LICENSE`:671 — Matched keyword "proprietary"
- `crates/victory-loader/src/thunks.rs`:37 — Matched keyword "leaked"
- `crates/victory-loader/src/thunks.rs`:134 — Matched keyword "leaked"
- `crates/victory-loader/src/tls.rs`:141 — Matched keyword "leaked"
- `docs/asset-policy.md`:5 — Matched keyword "proprietary"

#### Keyword match (supply-your-own-copy instructions) (`KW-OWNCOPY`) — 10 findings

> **Legal context:** 17 U.S.C. §106 (reproduction and distribution of the game files) and §512(c) notice-and-takedown, as applied by GitHub's DMCA Takedown Policy.

> **Common remediation:** If the project only works with one specific copyrighted game build, documenting where its files come from is commonly reviewed together with the rest of the README.

[About this rule](../../docs/methodology.md#kw-owncopy)

- `Play-VIctory.cmd`:9 — Matched keyword "your own dump"
- `README.md`:164 — Matched keyword "your own dump"
- `README.md`:226 — Matched keyword "your own dump"
- `README.md`:318 — Matched keyword "legally obtained copy"
- `README.md`:494 — Matched keyword "your own dump"
- `apps/victory/src/play.rs`:958 — Matched keyword "your own dump"
- `docs/README-foxhound.md`:8 — Matched keyword "legally obtained copy"
- `docs/README-foxhound.md`:45 — Matched keyword "your own dump"
- `docs/linux-proton.md`:35 — Matched keyword "your own dump"
- `victory.example.toml`:7 — Matched keyword "your own dump"

#### Keyword match (game and publisher names) (`KW-PORTWATCH`) — 13 findings

> **Legal context:** 17 U.S.C. §106 reserves reproduction, derivative works and distribution to the right holder; §512(c) is the notice-and-takedown process GitHub applies. Names themselves are trademark matters, outside the DMCA.

> **Common remediation:** If the referenced material belongs to someone else, confirm that it is distributed with permission.

[About this rule](../../docs/methodology.md#kw-portwatch)

- `PLAY_FRAMEGEN.cmd`:2 — Matched keyword "GTA VI"
- `PLAY_FRAMEGEN.cmd`:7 — Matched keyword "GTA6"
- `PLAY_FRAMEGEN.cmd`:24 — Matched keyword "GTA VI"
- `Play-VIctory.cmd`:7 — Matched keyword "GTA6"
- `apps/victory/src/play.rs`:366 — Matched keyword "GTA6"
- `apps/victory/src/play.rs`:1251 — Matched keyword "GTA VI"
- `apps/victory/src/play.rs`:1260 — Matched keyword "GTA VI"
- `apps/victory/src/play.rs`:1284 — Matched keyword "GTA VI"
- `crates/victory-gpu/src/pipeline/make.rs`:82 — Matched keyword "GTA VI"
- `crates/victory-hle/src/modules/lifecycle.rs`:441 — Matched keyword "Grand Theft Auto"
- `scripts/play-gta6-framegen.ps1` — Matched keyword "GTA6"
- `scripts/play-gta6-framegen.ps1`:1 — Matched keyword "GTA VI"
- `scripts/play-gta6-framegen.ps1`:109 — Matched keyword "GTA VI"

---
Generated by [VIgil](../../README.md) — Verification & Integrity Guard for Intellectual Licensing. The history of this report is the git history of this file.
