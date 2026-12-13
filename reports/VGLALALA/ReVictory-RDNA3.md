# VGLALALA/ReVictory-RDNA3

Analyzed commit: `c99ea2d` (2026-12-12) · Branch: `main` · Detected license: GNU General Public License v3.0 (GPL-3.0)

> Notice: automated static analysis. This report describes signals that were found; it is not a judgment about legality and not legal advice. Legal references are general context about U.S. law, not an assessment of this repository.
> Methodology: [docs/methodology.md](../../docs/methodology.md)

## Summary

| Category | Status |
|---|---|
| Project license | Nothing found |
| DMCA notice history | Nothing found |
| Commonly protected file types | Nothing found |
| Circumvention-related indicators | Nothing found |
| Embedded third-party code | 9 findings |
| Keyword matches | 28 findings |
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

#### Copyright notice naming another holder (`VENDOR-COPYRIGHT`) — 6 findings

> **Legal context:** 17 U.S.C. §1202 protects the integrity of copyright management information, such as copyright notices, against removal or alteration.

> **Common remediation:** If the file came from another project, keep its original notice intact and include that project's license text.

[About this rule](../../docs/methodology.md#vendor-copyright)

- `crates/larp-formats/src/texture.rs`:19 — Copyright notice naming a holder other than the repository owner
- `crates/larp-gpu/d3d12ma/D3D12MemAlloc.cpp`:2 — Copyright notice naming a holder other than the repository owner
- `crates/larp-gpu/d3d12ma/D3D12MemAlloc.h`:2 — Copyright notice naming a holder other than the repository owner
- `crates/larp-gpu/src/nis/NIS_Main.hlsl`:3 — Copyright notice naming a holder other than the repository owner
- `crates/larp-gpu/src/nis/NIS_Scaler.h`:3 — Copyright notice naming a holder other than the repository owner
- `crates/larp-shader/src/gfx10/opcodes.rs`:4 — Copyright notice naming a holder other than the repository owner

#### License file in a subdirectory (`VENDOR-LICENSE`) — 3 findings

> **Legal context:** 17 U.S.C. §106 and the bundled code's own license, which usually requires keeping its license text; terms and conditions for use of a work are copyright management information under §1202(c)(6).

> **Common remediation:** If the bundled code's license requires attribution, keep this file with the code and mention it in the project's documentation.

[About this rule](../../docs/methodology.md#vendor-license)

- `crates/larp-gpu/d3d12ma/LICENSE.txt` — A license or notice file outside the repository root, which usually indicates bundled third-party code.
- `crates/larp-gpu/d3d12ma/NOTICES.txt` — A license or notice file outside the repository root, which usually indicates bundled third-party code.
- `crates/larp-gpu/src/nis/LICENSE.txt` — A license or notice file outside the repository root, which usually indicates bundled third-party code.

### Keyword matches

#### Keyword match (global list) (`KW-GLOBAL`) — 23 findings

> **Legal context:** No specific DMCA provision; such terms can accompany material distributed without the right holder's permission, which 17 U.S.C. §106 reserves to the holder.

> **Common remediation:** If the referenced material belongs to someone else, confirm that it is distributed with permission.

[About this rule](../../docs/methodology.md#kw-global)

- Matched keyword "leaked" in 1 of the last 100 commit messages (latest c99ea2d)
- `AGENTS.md`:8 — Matched keyword "proprietary"
- `LICENSE`:65 — Matched keyword "proprietary"
- `LICENSE`:670 — Matched keyword "proprietary"
- `LICENSE`:671 — Matched keyword "proprietary"
- `apps/larp/src/host_name.rs`:203 — Matched keyword "leaked"
- `apps/larp/src/host_name.rs`:227 — Matched keyword "leaked"
- `apps/larp/src/host_name.rs`:240 — Matched keyword "leaked"
- `apps/larp/src/host_name.rs`:241 — Matched keyword "leaked"
- `apps/larp/src/run.rs`:789 — Matched keyword "leaked"
- `crates/larp-gpu/src/queue.rs`:1686 — Matched keyword "leaked"
- `crates/larp-hle/src/modules/dstorage/store.rs`:195 — Matched keyword "leaked"
- `crates/larp-hle/src/settings.rs`:1681 — Matched keyword "leaked"
- `crates/larp-hle/src/settings.rs`:1690 — Matched keyword "leaked"
- `crates/larp-loader/src/thunks.rs`:37 — Matched keyword "leaked"
- `crates/larp-loader/src/thunks.rs`:126 — Matched keyword "leaked"
- `crates/larp-loader/src/tls.rs`:164 — Matched keyword "leaked"
- `crates/larp-loader/src/tls.rs`:172 — Matched keyword "leaked"
- `crates/larp-shader/src/emit/by_hash.rs`:844 — Matched keyword "leaked"
- `crates/larp-shader/src/emit/by_hash.rs`:848 — Matched keyword "leaked"
- `docs/architecture.md`:35 — Matched keyword "proprietary"
- `docs/asset-policy.md`:6 — Matched keyword "proprietary"
- `docs/setup-and-quickstart.md`:3 — Matched keyword "proprietary"

#### Keyword match (game and publisher names) (`KW-PORTWATCH`) — 5 findings

> **Legal context:** 17 U.S.C. §106 reserves reproduction, derivative works and distribution to the right holder; §512(c) is the notice-and-takedown process GitHub applies. Names themselves are trademark matters, outside the DMCA.

> **Common remediation:** If the referenced material belongs to someone else, confirm that it is distributed with permission.

[About this rule](../../docs/methodology.md#kw-portwatch)

- Matched keyword "GTA6" in 1 of the last 100 commit messages (latest c99ea2d)
- `apps/larp/src/support/profiles.rs`:38 — Matched keyword "GTA VI"
- `crates/larp-game/src/prompts/hook.rs`:1044 — Matched keyword "Rockstar"
- `crates/larp-hle/src/weather.rs`:51 — Matched keyword "GTA6"
- `docs/weather.md`:48 — Matched keyword "GTA6"

---
Generated by [VIgil](../../README.md) — Verification & Integrity Guard for Intellectual Licensing. The history of this report is the git history of this file.
