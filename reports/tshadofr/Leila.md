# tshadofr/Leila

Analyzed commit: `fd1431f` (2026-12-27) · Branch: `main` · Detected license: GNU General Public License v3.0 (GPL-3.0)

> Notice: automated static analysis. This report describes signals that were found; it is not a judgment about legality and not legal advice. Legal references are general context about U.S. law, not an assessment of this repository.
> Methodology: [docs/methodology.md](../../docs/methodology.md)

## Summary

| Category | Status |
|---|---|
| Project license | Nothing found |
| DMCA notice history | Nothing found |
| Commonly protected file types | Nothing found |
| Circumvention-related indicators | Nothing found |
| Embedded third-party code | 17 findings |
| Keyword matches | 16 findings |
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

#### Copyright notice naming another holder (`VENDOR-COPYRIGHT`) — 13 findings

> **Legal context:** 17 U.S.C. §1202 protects the integrity of copyright management information, such as copyright notices, against removal or alteration.

> **Common remediation:** If the file came from another project, keep its original notice intact and include that project's license text.

[About this rule](../../docs/methodology.md#vendor-copyright)

- `Docs/licenses/SDL3.txt`:4 — Copyright notice naming a holder other than the repository owner
- `Docs/licenses/chasmlol-frame-warp.txt`:3 — Copyright notice naming a holder other than the repository owner
- `Docs/licenses/menu-actions.txt`:3 — Copyright notice naming a holder other than the repository owner
- `Engine/Source/Formats/src/texture.rs`:4 — Copyright notice naming a holder other than the repository owner
- `Engine/Source/Graphics/d3d12ma/D3D12MemAlloc.cpp`:2 — Copyright notice naming a holder other than the repository owner
- `Engine/Source/Graphics/d3d12ma/D3D12MemAlloc.h`:2 — Copyright notice naming a holder other than the repository owner
- `Engine/Source/Graphics/src/Interface/modmenu/lists.rs`:2 — Copyright notice naming a holder other than the repository owner
- `Engine/Source/Graphics/src/Upscaling/nis/NIS_Main.hlsl`:3 — Copyright notice naming a holder other than the repository owner
- `Engine/Source/Graphics/src/Upscaling/nis/NIS_Scaler.h`:3 — Copyright notice naming a holder other than the repository owner
- `Engine/Source/Loader/src/Gameplay/leila_actions/features.rs`:2 — Copyright notice naming a holder other than the repository owner
- `Engine/Source/Shader/src/gfx10/opcodes.rs`:4 — Copyright notice naming a holder other than the repository owner
- `Launcher/src/licenses/xess-third-party.txt`:15 — Copyright notice naming a holder other than the repository owner
- `Launcher/src/licenses/xess.txt`:3 — Copyright notice naming a holder other than the repository owner

#### License file in a subdirectory (`VENDOR-LICENSE`) — 4 findings

> **Legal context:** 17 U.S.C. §106 and the bundled code's own license, which usually requires keeping its license text; terms and conditions for use of a work are copyright management information under §1202(c)(6).

> **Common remediation:** If the bundled code's license requires attribution, keep this file with the code and mention it in the project's documentation.

[About this rule](../../docs/methodology.md#vendor-license)

- `Docs/licenses/NOTICES.txt` — A license or notice file outside the repository root, which usually indicates bundled third-party code.
- `Engine/Source/Graphics/d3d12ma/LICENSE.txt` — A license or notice file outside the repository root, which usually indicates bundled third-party code.
- `Engine/Source/Graphics/d3d12ma/NOTICES.txt` — A license or notice file outside the repository root, which usually indicates bundled third-party code.
- `Engine/Source/Graphics/src/Upscaling/nis/LICENSE.txt` — A license or notice file outside the repository root, which usually indicates bundled third-party code.

### Keyword matches

#### Keyword match (global list) (`KW-GLOBAL`) — 11 findings

> **Legal context:** No specific DMCA provision; such terms can accompany material distributed without the right holder's permission, which 17 U.S.C. §106 reserves to the holder.

> **Common remediation:** If the referenced material belongs to someone else, confirm that it is distributed with permission.

[About this rule](../../docs/methodology.md#kw-global)

- `Engine/Source/App/src/Launch/host_name.rs`:164 — Matched keyword "leaked"
- `Engine/Source/App/src/Launch/host_name.rs`:195 — Matched keyword "leaked"
- `Engine/Source/App/src/Launch/host_name.rs`:196 — Matched keyword "leaked"
- `Engine/Source/Graphics/src/Descriptors/descriptor/stage.rs`:2384 — Matched keyword "leaked"
- `Engine/Source/Graphics/src/Descriptors/descriptor/stage.rs`:2390 — Matched keyword "leaked"
- `Engine/Source/Graphics/src/Submission/queue.rs`:1674 — Matched keyword "leaked"
- `Engine/Source/Shader/src/emit/by_hash.rs`:1122 — Matched keyword "leaked"
- `Engine/Source/Shader/src/emit/by_hash.rs`:1126 — Matched keyword "leaked"
- `LICENSE`:65 — Matched keyword "proprietary"
- `LICENSE`:670 — Matched keyword "proprietary"
- `LICENSE`:671 — Matched keyword "proprietary"

#### Keyword match (game and publisher names) (`KW-PORTWATCH`) — 5 findings

> **Legal context:** 17 U.S.C. §106 reserves reproduction, derivative works and distribution to the right holder; §512(c) is the notice-and-takedown process GitHub applies. Names themselves are trademark matters, outside the DMCA.

> **Common remediation:** If the referenced material belongs to someone else, confirm that it is distributed with permission.

[About this rule](../../docs/methodology.md#kw-portwatch)

- `Engine/Source/App/src/Launch/discord/region.rs`:25 — Matched keyword "Vice City"
- `Engine/Source/App/src/Launch/discord/region.rs`:27 — Matched keyword "Vice City"
- `Engine/Source/App/src/Launch/discord/region.rs`:41 — Matched keyword "Vice City"
- `Engine/Source/App/src/Launch/discord/region.rs`:106 — Matched keyword "Vice City"
- `Engine/Source/App/src/Launch/discord/region.rs`:117 — Matched keyword "Vice City"

---
Generated by [VIgil](../../README.md) — Verification & Integrity Guard for Intellectual Licensing. The history of this report is the git history of this file.
