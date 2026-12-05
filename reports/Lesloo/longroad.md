# Lesloo/longroad

Analyzed commit: `f1b255c` (2026-12-05) · Branch: `main` · Detected license: GNU General Public License v3.0 (GPL-3.0)

> Notice: automated static analysis. This report describes signals that were found; it is not a judgment about legality and not legal advice. Legal references are general context about U.S. law, not an assessment of this repository.
> Methodology: [docs/methodology.md](../../docs/methodology.md)

## Summary

| Category | Status |
|---|---|
| Project license | Nothing found |
| DMCA notice history | Nothing found |
| Commonly protected file types | Nothing found |
| Circumvention-related indicators | Nothing found |
| Embedded third-party code | 2 findings |
| Keyword matches | 59 findings |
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

- `crates/longroad-formats/src/texture.rs`:19 — Copyright notice naming a holder other than the repository owner
- `crates/longroad-shader/src/gfx10/opcodes.rs`:4 — Copyright notice naming a holder other than the repository owner

### Keyword matches

#### Keyword match (global list) (`KW-GLOBAL`) — 8 findings

> **Legal context:** No specific DMCA provision; such terms can accompany material distributed without the right holder's permission, which 17 U.S.C. §106 reserves to the holder.

> **Common remediation:** If the referenced material belongs to someone else, confirm that it is distributed with permission.

[About this rule](../../docs/methodology.md#kw-global)

- `.gitignore`:2 — Matched keyword "proprietary"
- `LICENSE`:65 — Matched keyword "proprietary"
- `LICENSE`:670 — Matched keyword "proprietary"
- `LICENSE`:671 — Matched keyword "proprietary"
- `crates/longroad-loader/src/thunks.rs`:37 — Matched keyword "leaked"
- `crates/longroad-loader/src/thunks.rs`:134 — Matched keyword "leaked"
- `crates/longroad-loader/src/tls.rs`:141 — Matched keyword "leaked"
- `docs/asset-policy.md`:5 — Matched keyword "proprietary"

#### Keyword match (supply-your-own-copy instructions) (`KW-OWNCOPY`) — 5 findings

> **Legal context:** 17 U.S.C. §106 (reproduction and distribution of the game files) and §512(c) notice-and-takedown, as applied by GitHub's DMCA Takedown Policy.

> **Common remediation:** If the project only works with one specific copyrighted game build, documenting where its files come from is commonly reviewed together with the rest of the README.

[About this rule](../../docs/methodology.md#kw-owncopy)

- `README.md`:6 — Matched keyword "your own dump"
- `README.md`:17 — Matched keyword "your own dump"
- `apps/longroad/src/play.rs`:858 — Matched keyword "your own dump"
- `docs/linux-proton.md`:35 — Matched keyword "your own dump"
- `longroad.example.toml`:7 — Matched keyword "your own dump"

#### Keyword match (game and publisher names) (`KW-PORTWATCH`) — 46 findings

> **Legal context:** 17 U.S.C. §106 reserves reproduction, derivative works and distribution to the right holder; §512(c) is the notice-and-takedown process GitHub applies. Names themselves are trademark matters, outside the DMCA.

> **Common remediation:** If the referenced material belongs to someone else, confirm that it is distributed with permission.

[About this rule](../../docs/methodology.md#kw-portwatch)

- Matched keyword "GTA VI" in 1 of the last 48 commit messages (latest 650c126)
- Matched keyword "GTA VI" in repository description
- Matched keyword "GTAVI" in 1 of the last 48 commit messages (latest 7761ae5)
- `PLAY_FRAMEGEN.cmd`:2 — Matched keyword "GTA VI"
- `PLAY_FRAMEGEN.cmd`:7 — Matched keyword "GTA6"
- `PLAY_FRAMEGEN.cmd`:24 — Matched keyword "GTA VI"
- `README.md`:3 — Matched keyword "GTA VI"
- `apps/longroad/src/play.rs`:1028 — Matched keyword "GTA VI"
- `apps/longroad/src/play.rs`:1037 — Matched keyword "GTA VI"
- `apps/longroad/src/play.rs`:1061 — Matched keyword "GTA VI"
- `crates/longroad-gpu/src/hwrt.rs`:256 — Matched keyword "GTA 6"
- `crates/longroad-gpu/src/hwrt.rs`:256 — Matched keyword "Rockstar"
- `crates/longroad-gpu/src/hwrt.rs`:269 — Matched keyword "Rockstar"
- `crates/longroad-gpu/src/hwrt.rs`:345 — Matched keyword "Rockstar"
- `crates/longroad-gpu/src/hwrt.rs`:464 — Matched keyword "Rockstar"
- `crates/longroad-gpu/src/hwrt.rs`:688 — Matched keyword "Rockstar"
- `crates/longroad-gpu/src/hwrt.rs`:1192 — Matched keyword "Rockstar"
- `crates/longroad-gpu/src/hwrt.rs`:1915 — Matched keyword "Rockstar"
- `crates/longroad-gpu/src/hwrt.rs`:2382 — Matched keyword "Rockstar"
- `crates/longroad-gpu/src/hwrt.rs`:2405 — Matched keyword "Rockstar"
- `crates/longroad-gpu/src/hwrt.rs`:2421 — Matched keyword "Rockstar"
- `crates/longroad-gpu/src/hwrt.rs`:2487 — Matched keyword "Rockstar"
- `crates/longroad-gpu/src/hwrt.rs`:2511 — Matched keyword "Rockstar"
- `crates/longroad-gpu/src/pipeline/make.rs`:79 — Matched keyword "GTA VI"
- `crates/longroad-gpu/src/texback.rs`:265 — Matched keyword "GTAVI"
- `crates/longroad-hle/src/modules/lifecycle.rs`:441 — Matched keyword "Grand Theft Auto"
- `crates/longroad-shader/src/emit/rayquery.rs`:7925 — Matched keyword "GTA 6"
- `crates/longroad-shader/src/emit/rayquery.rs`:8134 — Matched keyword "GTA 6"
- `crates/longroad-shader/src/emit/valu_tests.rs`:3191 — Matched keyword "GTA 6"
- `crates/longroad-shader/src/emit/water_light_writers.rs`:5 — Matched keyword "GTA VI"
- `crates/longroad-shader/src/emit/water_tile_append.rs`:3 — Matched keyword "GTA VI"
- `crates/longroad-shader/src/emit/wave64_tests.rs`:822 — Matched keyword "GTA 6"
- `crates/longroad-shader/src/emit/wave64_tests.rs`:967 — Matched keyword "GTA 6"
- `crates/longroad-shader/src/emit/wave64_tests.rs`:1173 — Matched keyword "GTA 6"
- `crates/longroad-shader/src/emit/wave64_tests.rs`:1521 — Matched keyword "GTA 6"
- `crates/longroad-shader/src/emit/wave64_tests.rs`:1608 — Matched keyword "GTA 6"
- `crates/longroad-shader/src/emit/wave64_tests.rs`:1893 — Matched keyword "GTA 6"
- `crates/longroad-shader/src/emit/wave64_tests.rs`:1997 — Matched keyword "GTA 6"
- `crates/longroad-shader/src/emit/wave64_tests.rs`:2000 — Matched keyword "GTA 6"
- `crates/longroad-shader/src/emit/wave64_tests.rs`:2075 — Matched keyword "GTA 6"
- `crates/longroad-shader/src/oracle64.rs`:2017 — Matched keyword "GTA6"
- `crates/longroad-shader/src/structure.rs`:2476 — Matched keyword "GTA 6"
- `scripts/launcher.ps1`:154 — Matched keyword "GTA VI"
- `scripts/play-gta6-framegen.ps1` — Matched keyword "GTA6"
- `scripts/play-gta6-framegen.ps1`:1 — Matched keyword "GTA VI"
- `scripts/play-gta6-framegen.ps1`:109 — Matched keyword "GTA VI"

---
Generated by [VIgil](../../README.md) — Verification & Integrity Guard for Intellectual Licensing. The history of this report is the git history of this file.
