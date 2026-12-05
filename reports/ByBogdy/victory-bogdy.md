# ByBogdy/victory-bogdy

Analyzed commit: `9c9cf19` (2026-12-05) · Branch: `main` · Detected license: GNU General Public License v3.0 (GPL-3.0)

> Notice: automated static analysis. This report describes signals that were found; it is not a judgment about legality and not legal advice. Legal references are general context about U.S. law, not an assessment of this repository.
> Methodology: [docs/methodology.md](../../docs/methodology.md)

## Summary

| Category | Status |
|---|---|
| Project license | Nothing found |
| DMCA notice history | Nothing found |
| Commonly protected file types | Nothing found |
| Circumvention-related indicators | Nothing found |
| Embedded third-party code | 4 findings |
| Keyword matches | 54 findings |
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

#### Copyright notice naming another holder (`VENDOR-COPYRIGHT`) — 3 findings

> **Legal context:** 17 U.S.C. §1202 protects the integrity of copyright management information, such as copyright notices, against removal or alteration.

> **Common remediation:** If the file came from another project, keep its original notice intact and include that project's license text.

[About this rule](../../docs/methodology.md#vendor-copyright)

- `docs/THIRD_PARTY_NOTICES.md`:20 — Copyright notice naming a holder other than the repository owner
- `runtime/crates/victory-formats/src/texture.rs`:19 — Copyright notice naming a holder other than the repository owner
- `runtime/crates/victory-shader/src/gfx10/opcodes.rs`:4 — Copyright notice naming a holder other than the repository owner

#### License file in a subdirectory (`VENDOR-LICENSE`) — 1 finding

> **Legal context:** 17 U.S.C. §106 and the bundled code's own license, which usually requires keeping its license text; terms and conditions for use of a work are copyright management information under §1202(c)(6).

> **Common remediation:** If the bundled code's license requires attribution, keep this file with the code and mention it in the project's documentation.

[About this rule](../../docs/methodology.md#vendor-license)

- `runtime/LICENSE` — A license or notice file outside the repository root, which usually indicates bundled third-party code.

### Keyword matches

#### Keyword match (global list) (`KW-GLOBAL`) — 21 findings

> **Legal context:** No specific DMCA provision; such terms can accompany material distributed without the right holder's permission, which 17 U.S.C. §106 reserves to the holder.

> **Common remediation:** If the referenced material belongs to someone else, confirm that it is distributed with permission.

[About this rule](../../docs/methodology.md#kw-global)

- `.github/PULL_REQUEST_TEMPLATE.md`:11 — Matched keyword "proprietary"
- `AGENTS.md`:12 — Matched keyword "do not distribute"
- `AGENTS.md`:12 — Matched keyword "proprietary"
- `CONTRIBUTING.md`:18 — Matched keyword "proprietary"
- `LICENSE`:65 — Matched keyword "proprietary"
- `LICENSE`:670 — Matched keyword "proprietary"
- `LICENSE`:671 — Matched keyword "proprietary"
- `docs/BUILD_GUIDE.md`:14 — Matched keyword "proprietary"
- `docs/LEGAL_AND_ASSETS.md`:7 — Matched keyword "proprietary"
- `docs/LEGAL_AND_ASSETS.md`:11 — Matched keyword "proprietary"
- `docs/PROVENANCE.md`:31 — Matched keyword "proprietary"
- `docs/TEST_RESULTS.md`:133 — Matched keyword "proprietary"
- `docs/releases/v0.1.0-alpha.1.md`:15 — Matched keyword "proprietary"
- `runtime/LICENSE`:65 — Matched keyword "proprietary"
- `runtime/LICENSE`:670 — Matched keyword "proprietary"
- `runtime/LICENSE`:671 — Matched keyword "proprietary"
- `runtime/crates/victory-gpu/src/resource.rs`:4610 — Matched keyword "leaked"
- `runtime/crates/victory-loader/src/thunks.rs`:37 — Matched keyword "leaked"
- `runtime/crates/victory-loader/src/thunks.rs`:134 — Matched keyword "leaked"
- `runtime/crates/victory-loader/src/tls.rs`:141 — Matched keyword "leaked"
- `scripts/PLAY_AMD.ps1`:35 — Matched keyword "proprietary"

#### Keyword match (supply-your-own-copy instructions) (`KW-OWNCOPY`) — 1 finding

> **Legal context:** 17 U.S.C. §106 (reproduction and distribution of the game files) and §512(c) notice-and-takedown, as applied by GitHub's DMCA Takedown Policy.

> **Common remediation:** If the project only works with one specific copyrighted game build, documenting where its files come from is commonly reviewed together with the rest of the README.

[About this rule](../../docs/methodology.md#kw-owncopy)

- `runtime/victory.example.toml`:7 — Matched keyword "your own dump"

#### Keyword match (game and publisher names) (`KW-PORTWATCH`) — 32 findings

> **Legal context:** 17 U.S.C. §106 reserves reproduction, derivative works and distribution to the right holder; §512(c) is the notice-and-takedown process GitHub applies. Names themselves are trademark matters, outside the DMCA.

> **Common remediation:** If the referenced material belongs to someone else, confirm that it is distributed with permission.

[About this rule](../../docs/methodology.md#kw-portwatch)

- `README.es.md`:5 — Matched keyword "GTA 6"
- `README.es.md`:7 — Matched keyword "Rockstar"
- `README.es.md`:7 — Matched keyword "Take-Two"
- `README.es.md`:110 — Matched keyword "GTA 6"
- `README.md`:5 — Matched keyword "GTA 6"
- `README.md`:7 — Matched keyword "Rockstar"
- `README.md`:7 — Matched keyword "Take-Two"
- `README.md`:107 — Matched keyword "GTA 6"
- `docs/DISCORD_RICH_PRESENCE.md`:5 — Matched keyword "GTA 6"
- `docs/LEGAL_AND_ASSETS.md`:17 — Matched keyword "Rockstar"
- `docs/LEGAL_AND_ASSETS.md`:17 — Matched keyword "Take-Two"
- `docs/QUICK_START.en.md`:34 — Matched keyword "GTA6"
- `docs/QUICK_START.en.md`:71 — Matched keyword "GTA6"
- `docs/QUICK_START.en.md`:92 — Matched keyword "GTA 6"
- `docs/QUICK_START.es.md`:34 — Matched keyword "GTA6"
- `docs/QUICK_START.es.md`:71 — Matched keyword "GTA6"
- `docs/QUICK_START.es.md`:92 — Matched keyword "GTA 6"
- `docs/releases/v0.2.0-beta.5.md`:21 — Matched keyword "Grand Theft Auto"
- `docs/releases/v0.2.0-beta.6.md`:25 — Matched keyword "GTA 6"
- `docs/releases/v0.2.0-beta.6.md`:27 — Matched keyword "Grand Theft Auto"
- `docs/updates/0016.en.md`:3 — Matched keyword "Grand Theft Auto"
- `docs/updates/0016.es.md`:3 — Matched keyword "Grand Theft Auto"
- `docs/updates/0017.en.md`:5 — Matched keyword "GTA6"
- `docs/updates/0017.es.md`:5 — Matched keyword "GTA6"
- `docs/updates/0019.en.md`:3 — Matched keyword "Grand Theft Auto"
- `docs/updates/0019.es.md`:3 — Matched keyword "Grand Theft Auto"
- `docs/updates/0021.en.md`:7 — Matched keyword "GTA 6"
- `docs/updates/0021.es.md`:7 — Matched keyword "GTA 6"
- `site/app.js`:27 — Matched keyword "Rockstar"
- `site/app.js`:27 — Matched keyword "Take-Two"
- `site/app.js`:48 — Matched keyword "Rockstar"
- `site/app.js`:48 — Matched keyword "Take-Two"

---
Generated by [VIgil](../../README.md) — Verification & Integrity Guard for Intellectual Licensing. The history of this report is the git history of this file.
