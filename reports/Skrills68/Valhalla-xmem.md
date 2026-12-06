# Skrills68/Valhalla-xmem

Analyzed commit: `3572bc1` (2026-12-05) · Branch: `main` · Detected license: GNU General Public License v3.0 (GPL-3.0)

> Notice: automated static analysis. This report describes signals that were found; it is not a judgment about legality and not legal advice. Legal references are general context about U.S. law, not an assessment of this repository.
> Methodology: [docs/methodology.md](../../docs/methodology.md)

## Summary

| Category | Status |
|---|---|
| Project license | Nothing found |
| DMCA notice history | Nothing found |
| Commonly protected file types | Nothing found |
| Circumvention-related indicators | Nothing found |
| Embedded third-party code | 14 findings |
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

#### Copyright notice naming another holder (`VENDOR-COPYRIGHT`) — 10 findings

> **Legal context:** 17 U.S.C. §1202 protects the integrity of copyright management information, such as copyright notices, against removal or alteration.

> **Common remediation:** If the file came from another project, keep its original notice intact and include that project's license text.

[About this rule](../../docs/methodology.md#vendor-copyright)

- `crates/victory-formats/src/texture.rs`:21 — Copyright notice naming a holder other than the repository owner
- `crates/victory-formats/src/texture/patterns.rs`:7 — Copyright notice naming a holder other than the repository owner
- `crates/victory-shader/src/gfx10/opcodes.rs`:4 — Copyright notice naming a holder other than the repository owner
- `docs/bcpack-third-party.md`:14 — Copyright notice naming a holder other than the repository owner
- `larp/crates/larp-formats/src/texture.rs`:19 — Copyright notice naming a holder other than the repository owner
- `larp/crates/larp-gpu/d3d12ma/D3D12MemAlloc.cpp`:2 — Copyright notice naming a holder other than the repository owner
- `larp/crates/larp-gpu/d3d12ma/D3D12MemAlloc.h`:2 — Copyright notice naming a holder other than the repository owner
- `larp/crates/larp-gpu/src/nis/NIS_Main.hlsl`:3 — Copyright notice naming a holder other than the repository owner
- `larp/crates/larp-gpu/src/nis/NIS_Scaler.h`:3 — Copyright notice naming a holder other than the repository owner
- `larp/crates/larp-shader/src/gfx10/opcodes.rs`:4 — Copyright notice naming a holder other than the repository owner

#### License file in a subdirectory (`VENDOR-LICENSE`) — 4 findings

> **Legal context:** 17 U.S.C. §106 and the bundled code's own license, which usually requires keeping its license text; terms and conditions for use of a work are copyright management information under §1202(c)(6).

> **Common remediation:** If the bundled code's license requires attribution, keep this file with the code and mention it in the project's documentation.

[About this rule](../../docs/methodology.md#vendor-license)

- `larp/LICENSE` — A license or notice file outside the repository root, which usually indicates bundled third-party code.
- `larp/crates/larp-gpu/d3d12ma/LICENSE.txt` — A license or notice file outside the repository root, which usually indicates bundled third-party code.
- `larp/crates/larp-gpu/d3d12ma/NOTICES.txt` — A license or notice file outside the repository root, which usually indicates bundled third-party code.
- `larp/crates/larp-gpu/src/nis/LICENSE.txt` — A license or notice file outside the repository root, which usually indicates bundled third-party code.

### Keyword matches

#### Keyword match (global list) (`KW-GLOBAL`) — 17 findings

> **Legal context:** No specific DMCA provision; such terms can accompany material distributed without the right holder's permission, which 17 U.S.C. §106 reserves to the holder.

> **Common remediation:** If the referenced material belongs to someone else, confirm that it is distributed with permission.

[About this rule](../../docs/methodology.md#kw-global)

- `.gitignore`:2 — Matched keyword "proprietary"
- `LICENSE`:65 — Matched keyword "proprietary"
- `LICENSE`:670 — Matched keyword "proprietary"
- `LICENSE`:671 — Matched keyword "proprietary"
- `crates/victory-gpu/src/port_descriptors.rs`:150 — Matched keyword "leaked"
- `crates/victory-loader/src/keyboard_events.rs`:60 — Matched keyword "leaked"
- `crates/victory-loader/src/thunks.rs`:37 — Matched keyword "leaked"
- `crates/victory-loader/src/thunks.rs`:134 — Matched keyword "leaked"
- `crates/victory-loader/src/tls.rs`:141 — Matched keyword "leaked"
- `docs/asset-policy.md`:5 — Matched keyword "proprietary"
- `larp/LICENSE`:65 — Matched keyword "proprietary"
- `larp/LICENSE`:670 — Matched keyword "proprietary"
- `larp/LICENSE`:671 — Matched keyword "proprietary"
- `larp/crates/larp-loader/src/thunks.rs`:37 — Matched keyword "leaked"
- `larp/crates/larp-loader/src/thunks.rs`:126 — Matched keyword "leaked"
- `larp/crates/larp-loader/src/tls.rs`:154 — Matched keyword "leaked"
- `larp/crates/larp-loader/src/tls.rs`:162 — Matched keyword "leaked"

#### Keyword match (supply-your-own-copy instructions) (`KW-OWNCOPY`) — 7 findings

> **Legal context:** 17 U.S.C. §106 (reproduction and distribution of the game files) and §512(c) notice-and-takedown, as applied by GitHub's DMCA Takedown Policy.

> **Common remediation:** If the project only works with one specific copyrighted game build, documenting where its files come from is commonly reviewed together with the rest of the README.

[About this rule](../../docs/methodology.md#kw-owncopy)

- `INSTALL.md`:6 — Matched keyword "your own dump"
- `README.md`:14 — Matched keyword "bring your own dump"
- `README.md`:14 — Matched keyword "your own dump"
- `docs/README-xmem.md`:7 — Matched keyword "bring your own dump"
- `docs/README-xmem.md`:7 — Matched keyword "your own dump"
- `valhalla/play.sh`:18 — Matched keyword "your own dump"
- `victory.example.toml`:7 — Matched keyword "your own dump"

#### Keyword match (game and publisher names) (`KW-PORTWATCH`) — 1 finding

> **Legal context:** 17 U.S.C. §106 reserves reproduction, derivative works and distribution to the right holder; §512(c) is the notice-and-takedown process GitHub applies. Names themselves are trademark matters, outside the DMCA.

> **Common remediation:** If the referenced material belongs to someone else, confirm that it is distributed with permission.

[About this rule](../../docs/methodology.md#kw-portwatch)

- Matched keyword "GTA VI" in 1 of the last 100 commit messages (latest cca86c9)

---
Generated by [VIgil](../../README.md) — Verification & Integrity Guard for Intellectual Licensing. The history of this report is the git history of this file.
