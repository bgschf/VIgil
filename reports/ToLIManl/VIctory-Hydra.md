# ToLIManl/VIctory-Hydra

Analyzed commit: `ef9b6d6` (2026-12-07) · Branch: `main` · Detected license: GNU General Public License v3.0 (GPL-3.0)

> Notice: automated static analysis. This report describes signals that were found; it is not a judgment about legality and not legal advice. Legal references are general context about U.S. law, not an assessment of this repository.
> Methodology: [docs/methodology.md](../../docs/methodology.md)

## Summary

| Category | Status |
|---|---|
| Project license | Nothing found |
| DMCA notice history | Nothing found |
| Commonly protected file types | Nothing found |
| Circumvention-related indicators | 1 finding |
| Embedded third-party code | 9 findings |
| Keyword matches | 81 findings |
| Copied snippets | Not evaluated |
| Dependency licenses | Not evaluated |
| Subjective analysis (fair use, etc.) | Not evaluated |

## Details

### Project license

#### Detected project license (`LIC-INFO`) — informational

> **Legal context:** 17 U.S.C. §106 gives the copyright holder exclusive rights; a license grants others permission to use the work under stated terms.

[About this rule](../../docs/methodology.md#lic-info)

- `LICENSE` — Detected license: GNU General Public License v3.0 (GPL-3.0)

### Circumvention-related indicators

#### Circumvention-related term or key format (`CIRC-KEYWORD`) — 1 finding

> **Legal context:** 17 U.S.C. §1201(a)(2) and §1201(b)(1) concern offering or trafficking in technology primarily designed to circumvent technological protection measures. The periodic exemptions adopted under §1201(a)(1)(C) cover only the act of circumvention, not distributing such technology; a few narrow statutory provisions (for example §1201(f) on interoperability) treat specific cases differently.

> **Common remediation:** If the code or text is designed to bypass a technological protection measure, maintainers commonly remove it from the repository and from its git history.

[About this rule](../../docs/methodology.md#circ-keyword)

- `.github/workflows/spam.yml`:52 — Matched pattern "crack"

### Embedded third-party code

#### Copyright notice naming another holder (`VENDOR-COPYRIGHT`) — 7 findings

> **Legal context:** 17 U.S.C. §1202 protects the integrity of copyright management information, such as copyright notices, against removal or alteration.

> **Common remediation:** If the file came from another project, keep its original notice intact and include that project's license text.

[About this rule](../../docs/methodology.md#vendor-copyright)

- `CREDITS.md`:15 — Copyright notice naming a holder other than the repository owner
- `crates/victory-formats/src/bcpack_bc2_tables.rs`:2 — Copyright notice naming a holder other than the repository owner
- `crates/victory-formats/src/texture.rs`:19 — Copyright notice naming a holder other than the repository owner
- `crates/victory-gpu/d3d12ma/D3D12MemAlloc.cpp`:2 — Copyright notice naming a holder other than the repository owner
- `crates/victory-gpu/d3d12ma/D3D12MemAlloc.h`:2 — Copyright notice naming a holder other than the repository owner
- `crates/victory-gpu/src/nvapi_vram.rs`:14 — Copyright notice naming a holder other than the repository owner
- `crates/victory-shader/src/gfx10/opcodes.rs`:4 — Copyright notice naming a holder other than the repository owner

#### License file in a subdirectory (`VENDOR-LICENSE`) — 2 findings

> **Legal context:** 17 U.S.C. §106 and the bundled code's own license, which usually requires keeping its license text; terms and conditions for use of a work are copyright management information under §1202(c)(6).

> **Common remediation:** If the bundled code's license requires attribution, keep this file with the code and mention it in the project's documentation.

[About this rule](../../docs/methodology.md#vendor-license)

- `crates/victory-gpu/d3d12ma/LICENSE.txt` — A license or notice file outside the repository root, which usually indicates bundled third-party code.
- `crates/victory-gpu/d3d12ma/NOTICES.txt` — A license or notice file outside the repository root, which usually indicates bundled third-party code.

### Keyword matches

#### Keyword match (global list) (`KW-GLOBAL`) — 32 findings

> **Legal context:** No specific DMCA provision; such terms can accompany material distributed without the right holder's permission, which 17 U.S.C. §106 reserves to the holder.

> **Common remediation:** If the referenced material belongs to someone else, confirm that it is distributed with permission.

[About this rule](../../docs/methodology.md#kw-global)

- `.github/ISSUE_TEMPLATE/bug_report.yml`:9 — Matched keyword "proprietary"
- `.github/ISSUE_TEMPLATE/config.yml`:8 — Matched keyword "proprietary"
- `.gitignore`:2 — Matched keyword "proprietary"
- `LICENSE`:65 — Matched keyword "proprietary"
- `LICENSE`:670 — Matched keyword "proprietary"
- `LICENSE`:671 — Matched keyword "proprietary"
- `crates/victory-core/src/larp_bus.rs`:693 — Matched keyword "leaked"
- `crates/victory-gpu/src/draw.rs`:10590 — Matched keyword "leaked"
- `crates/victory-gpu/src/draw.rs`:10595 — Matched keyword "leaked"
- `crates/victory-gpu/src/heap_hooks.rs`:383 — Matched keyword "leaked"
- `crates/victory-gpu/src/heap_hooks.rs`:441 — Matched keyword "leaked"
- `crates/victory-gpu/src/heap_hooks.rs`:615 — Matched keyword "leaked"
- `crates/victory-gpu/src/heap_hooks.rs`:635 — Matched keyword "leaked"
- `crates/victory-gpu/src/host/card_steps.rs`:2199 — Matched keyword "leaked"
- `crates/victory-gpu/src/host/sweeper.rs`:436 — Matched keyword "leaked"
- `crates/victory-gpu/src/host/sweeper.rs`:442 — Matched keyword "leaked"
- `crates/victory-gpu/src/host/sweeper.rs`:460 — Matched keyword "leaked"
- `crates/victory-gpu/src/host/sweeper.rs`:497 — Matched keyword "leaked"
- `crates/victory-gpu/src/host/sweeper.rs`:507 — Matched keyword "leaked"
- `crates/victory-gpu/src/indirect/shadow_mdi.rs`:717 — Matched keyword "leaked"
- `crates/victory-gpu/src/indirect/shadow_mdi.rs`:722 — Matched keyword "leaked"
- `crates/victory-gpu/src/nvapi_vram.rs`:16 — Matched keyword "proprietary"
- `crates/victory-hle/src/modules/xasync.rs`:2716 — Matched keyword "leaked"
- `crates/victory-hle/src/modules/xasync.rs`:2772 — Matched keyword "leaked"
- `crates/victory-hle/src/modules/xasync.rs`:2862 — Matched keyword "leaked"
- `crates/victory-loader/src/subrender_8t.rs`:1248 — Matched keyword "leaked"
- `crates/victory-loader/src/subrender_8t.rs`:1311 — Matched keyword "leaked"
- `crates/victory-loader/src/thunks.rs`:37 — Matched keyword "leaked"
- `crates/victory-loader/src/thunks.rs`:134 — Matched keyword "leaked"
- `crates/victory-loader/src/tls.rs`:163 — Matched keyword "leaked"
- `crates/victory-loader/src/tls.rs`:171 — Matched keyword "leaked"
- `docs/asset-policy.md`:5 — Matched keyword "proprietary"

#### Keyword match (supply-your-own-copy instructions) (`KW-OWNCOPY`) — 6 findings

> **Legal context:** 17 U.S.C. §106 (reproduction and distribution of the game files) and §512(c) notice-and-takedown, as applied by GitHub's DMCA Takedown Policy.

> **Common remediation:** If the project only works with one specific copyrighted game build, documenting where its files come from is commonly reviewed together with the rest of the README.

[About this rule](../../docs/methodology.md#kw-owncopy)

- `apps/victory/src/play.rs`:1263 — Matched keyword "your own dump"
- `docs/README-foxhound.md`:8 — Matched keyword "legally obtained copy"
- `docs/README-foxhound.md`:45 — Matched keyword "your own dump"
- `docs/linux-proton.md`:35 — Matched keyword "your own dump"
- `scripts/play-rig.ps1`:725 — Matched keyword "your own dump"
- `victory.example.toml`:7 — Matched keyword "your own dump"

#### Keyword match (game and publisher names) (`KW-PORTWATCH`) — 43 findings

> **Legal context:** 17 U.S.C. §106 reserves reproduction, derivative works and distribution to the right holder; §512(c) is the notice-and-takedown process GitHub applies. Names themselves are trademark matters, outside the DMCA.

> **Common remediation:** If the referenced material belongs to someone else, confirm that it is distributed with permission.

[About this rule](../../docs/methodology.md#kw-portwatch)

- Matched keyword "GTA 6" in repository description
- Matched keyword "GTA6" in 1 of the last 70 commit messages (latest 830e12a)
- Matched keyword "GTA6" in repository topics
- `.github/workflows/spam.yml`:1 — Matched keyword "GTA 6"
- `CHANGELOG.md`:117 — Matched keyword "GTA 6"
- `PLAY_FACES_FIX.cmd`:3 — Matched keyword "GTA VI"
- `PLAY_FACES_FIX.cmd`:5 — Matched keyword "GTA6"
- `PLAY_FRAMEGEN.cmd`:2 — Matched keyword "GTA VI"
- `PLAY_FRAMEGEN.cmd`:7 — Matched keyword "GTA6"
- `PLAY_FRAMEGEN.cmd`:25 — Matched keyword "GTA VI"
- `Play-VIctory.cmd`:39 — Matched keyword "GTA6"
- `README-INSTALL.txt`:8 — Matched keyword "GTA 6"
- `README-INSTALL.txt`:41 — Matched keyword "GTA 6"
- `README.md`:112 — Matched keyword "GTA 6"
- `README.md`:132 — Matched keyword "GTA 6"
- `README.md`:231 — Matched keyword "GTA6"
- `README.ru.md`:110 — Matched keyword "GTA 6"
- `Warm-Shaders.cmd`:39 — Matched keyword "GTA 6"
- `apps/victory/src/play.rs`:518 — Matched keyword "GTA6"
- `apps/victory/src/play.rs`:1627 — Matched keyword "GTA6"
- `apps/victory/src/play.rs`:1628 — Matched keyword "GTA6"
- `apps/victory/src/play.rs`:1632 — Matched keyword "GTA6"
- `apps/victory/src/play.rs`:1633 — Matched keyword "GTA6"
- `crates/victory-core/src/larp_bus.rs`:2814 — Matched keyword "GTA6"
- `crates/victory-core/src/larp_bus.rs`:2875 — Matched keyword "GTA6"
- `crates/victory-core/src/larp_bus.rs`:2883 — Matched keyword "GTA6"
- `crates/victory-gpu/src/compose.rs`:85 — Matched keyword "GTA6"
- `crates/victory-gpu/src/controls.rs`:9 — Matched keyword "GTA 6"
- `crates/victory-gpu/src/pipeline/make.rs`:253 — Matched keyword "GTA VI"
- `crates/victory-gpu/src/residency.rs`:301 — Matched keyword "GTA 6"
- `crates/victory-hle/src/modules/dstorage.rs`:7615 — Matched keyword "GTA VI"
- `crates/victory-hle/src/modules/lifecycle.rs`:925 — Matched keyword "Grand Theft Auto"
- `crates/victory-hle/src/modules/xmem.rs`:4557 — Matched keyword "GTA 6"
- `crates/victory-hle/src/mousehook.rs`:1 — Matched keyword "Grand Theft Auto"
- `crates/victory-hle/src/mousehook.rs`:362 — Matched keyword "GTA 6"
- `crates/victory-hle/src/mousehook.rs`:400 — Matched keyword "GTA 6"
- `crates/victory-hle/src/mousehook.rs`:450 — Matched keyword "GTA 6"
- `crates/victory-loader/src/engine.rs`:4 — Matched keyword "GTA6"
- `crates/victory-shader/src/emit/lower.rs`:289 — Matched keyword "GTA6"
- `scripts/Collect-SupportBundle.ps1`:579 — Matched keyword "GTA 6"
- `scripts/play-gta6-framegen.ps1` — Matched keyword "GTA6"
- `scripts/play-gta6-framegen.ps1`:1 — Matched keyword "GTA VI"
- `scripts/play-gta6-framegen.ps1`:186 — Matched keyword "GTA VI"

---
Generated by [VIgil](../../README.md) — Verification & Integrity Guard for Intellectual Licensing. The history of this report is the git history of this file.
