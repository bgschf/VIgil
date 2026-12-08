# Slaktarn700/SlaktarnVI

Analyzed commit: `660ea84` (2026-12-08) · Branch: `main` · Detected license: GNU General Public License v3.0 (GPL-3.0)

> Notice: automated static analysis. This report describes signals that were found; it is not a judgment about legality and not legal advice. Legal references are general context about U.S. law, not an assessment of this repository.
> Methodology: [docs/methodology.md](../../docs/methodology.md)

## Summary

| Category | Status |
|---|---|
| Project license | Nothing found |
| DMCA notice history | Nothing found |
| Commonly protected file types | 1 finding |
| Circumvention-related indicators | Nothing found |
| Embedded third-party code | 9 findings |
| Keyword matches | 19 findings |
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

#### Audio or video file (`ASSET-MEDIA`) — 1 finding

> **Legal context:** 17 U.S.C. §106 gives copyright holders exclusive rights to reproduce and distribute their works; on GitHub these rights are usually enforced through §512(c) notices.

> **Common remediation:** If the file is not original or openly licensed, remove it from the repository and from its git history; otherwise document its source and license next to it.

[About this rule](../../docs/methodology.md#asset-media)

- `linux/launcher/music/valhalla-nights.ogg` — Audio or video file (matched by extension)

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

#### Keyword match (global list) (`KW-GLOBAL`) — 17 findings

> **Legal context:** No specific DMCA provision; such terms can accompany material distributed without the right holder's permission, which 17 U.S.C. §106 reserves to the holder.

> **Common remediation:** If the referenced material belongs to someone else, confirm that it is distributed with permission.

[About this rule](../../docs/methodology.md#kw-global)

- `AGENTS.md`:8 — Matched keyword "proprietary"
- `LICENSE`:65 — Matched keyword "proprietary"
- `LICENSE`:670 — Matched keyword "proprietary"
- `LICENSE`:671 — Matched keyword "proprietary"
- `apps/larp/src/host_name.rs`:203 — Matched keyword "leaked"
- `apps/larp/src/host_name.rs`:227 — Matched keyword "leaked"
- `apps/larp/src/host_name.rs`:240 — Matched keyword "leaked"
- `apps/larp/src/host_name.rs`:241 — Matched keyword "leaked"
- `apps/larp/src/run.rs`:705 — Matched keyword "leaked"
- `crates/larp-gpu/src/queue.rs`:1682 — Matched keyword "leaked"
- `crates/larp-loader/src/thunks.rs`:37 — Matched keyword "leaked"
- `crates/larp-loader/src/thunks.rs`:126 — Matched keyword "leaked"
- `crates/larp-loader/src/tls.rs`:164 — Matched keyword "leaked"
- `crates/larp-loader/src/tls.rs`:172 — Matched keyword "leaked"
- `docs/setup-and-quickstart.md`:3 — Matched keyword "proprietary"
- `tools/measure/tests/test_analyze.py`:478 — Matched keyword "confidential"
- `tools/measure/tests/test_analyze.py`:486 — Matched keyword "confidential"

#### Keyword match (supply-your-own-copy instructions) (`KW-OWNCOPY`) — 2 findings

> **Legal context:** 17 U.S.C. §106 (reproduction and distribution of the game files) and §512(c) notice-and-takedown, as applied by GitHub's DMCA Takedown Policy.

> **Common remediation:** If the project only works with one specific copyrighted game build, documenting where its files come from is commonly reviewed together with the rest of the README.

[About this rule](../../docs/methodology.md#kw-owncopy)

- `README.md`:25 — Matched keyword "legally obtained copy"
- `docs/assets/glance-3.svg`:3 — Matched keyword "bring your own copy"

---
Generated by [VIgil](../../README.md) — Verification & Integrity Guard for Intellectual Licensing. The history of this report is the git history of this file.
