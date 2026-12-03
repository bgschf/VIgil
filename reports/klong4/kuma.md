# klong4/kuma

Analyzed commit: `8b31256` (2026-12-02) · Branch: `main` · Detected license: GNU General Public License v3.0 (GPL-3.0)

> Notice: automated static analysis. This report describes signals that were found; it is not a judgment about legality and not legal advice. Legal references are general context about U.S. law, not an assessment of this repository.
> Methodology: [docs/methodology.md](../../docs/methodology.md)

## Summary

| Category | Status |
|---|---|
| Project license | Nothing found |
| DMCA notice history | Nothing found |
| Commonly protected file types | Nothing found |
| Circumvention-related indicators | 5 findings |
| Embedded third-party code | 29 findings |
| Keyword matches | 261 findings |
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

#### Circumvention-related term or key format (`CIRC-KEYWORD`) — 5 findings

> **Legal context:** 17 U.S.C. §1201(a)(2) and §1201(b)(1) concern offering or trafficking in technology primarily designed to circumvent technological protection measures. The periodic exemptions adopted under §1201(a)(1)(C) cover only the act of circumvention, not distributing such technology; a few narrow statutory provisions (for example §1201(f) on interoperability) treat specific cases differently.

> **Common remediation:** If the code or text is designed to bypass a technological protection measure, maintainers commonly remove it from the repository and from its git history.

[About this rule](../../docs/methodology.md#circ-keyword)

- `runtime/shims/winhttp_offline.cpp`:422 — Matched pattern "crack"
- `runtime/shims/winhttp_offline.cpp`:455 — Matched pattern "crack"
- `runtime/test/winhttp_offline_test.cpp`:216 — Matched pattern "crack"
- `runtime/test/winhttp_offline_test.cpp`:218 — Matched pattern "crack"
- `runtime/test/winhttp_offline_test.cpp`:595 — Matched pattern "crack"

### Embedded third-party code

#### Copyright notice naming another holder (`VENDOR-COPYRIGHT`) — 23 findings

> **Legal context:** 17 U.S.C. §1202 protects the integrity of copyright management information, such as copyright notices, against removal or alteration.

> **Common remediation:** If the file came from another project, keep its original notice intact and include that project's license text.

[About this rule](../../docs/methodology.md#vendor-copyright)

- `d3d12/crates/leonida-formats/src/texture.rs`:19 — Copyright notice naming a holder other than the repository owner
- `d3d12/crates/leonida-gpu/src/streamline.rs`:14 — Copyright notice naming a holder other than the repository owner
- `d3d12/crates/leonida-shader/src/gfx10/opcodes.rs`:4 — Copyright notice naming a holder other than the repository owner
- `runtime/shims/xg_xs_THIRD_PARTY.md`:29 — Copyright notice naming a holder other than the repository owner
- `runtime/src/console_texture_layout.h`:13 — Copyright notice naming a holder other than the repository owner
- `runtime/test/ffx_api_min.h`:7 — Copyright notice naming a holder other than the repository owner
- `third_party/bcpack-rs/THIRD_PARTY_NOTICES.md`:14 — Copyright notice naming a holder other than the repository owner
- `third_party/bcpack-rs/src/tables.rs`:5 — Copyright notice naming a holder other than the repository owner
- `third_party/xtaskqueue/Include/XAsync.h`:1 — Copyright notice naming a holder other than the repository owner
- `third_party/xtaskqueue/Include/XAsyncProvider.h`:1 — Copyright notice naming a holder other than the repository owner
- `third_party/xtaskqueue/Include/XTaskQueue.h`:1 — Copyright notice naming a holder other than the repository owner
- `third_party/xtaskqueue/Source/Task/ApiRefState.h`:1 — Copyright notice naming a holder other than the repository owner
- `third_party/xtaskqueue/Source/Task/AsyncLib.cpp`:1 — Copyright notice naming a holder other than the repository owner
- `third_party/xtaskqueue/Source/Task/AtomicVector.h`:2 — Copyright notice naming a holder other than the repository owner
- `third_party/xtaskqueue/Source/Task/LocklessQueue.h`:1 — Copyright notice naming a holder other than the repository owner
- `third_party/xtaskqueue/Source/Task/StaticArray.h`:1 — Copyright notice naming a holder other than the repository owner
- `third_party/xtaskqueue/Source/Task/TaskQueue.cpp`:1 — Copyright notice naming a holder other than the repository owner
- `third_party/xtaskqueue/Source/Task/TaskQueueImpl.h`:1 — Copyright notice naming a holder other than the repository owner
- `third_party/xtaskqueue/Source/Task/TaskQueueP.h`:1 — Copyright notice naming a holder other than the repository owner
- `third_party/xtaskqueue/Source/Task/XAsyncProviderPriv.h`:1 — Copyright notice naming a holder other than the repository owner
- `third_party/xtaskqueue/Source/Task/XTaskQueueDiagnostics.h`:1 — Copyright notice naming a holder other than the repository owner
- `third_party/xtaskqueue/Source/Task/XTaskQueuePriv.h`:1 — Copyright notice naming a holder other than the repository owner
- `third_party/xtaskqueue/Source/Task/referenced_ptr.h`:1 — Copyright notice naming a holder other than the repository owner

#### License file in a subdirectory (`VENDOR-LICENSE`) — 6 findings

> **Legal context:** 17 U.S.C. §106 and the bundled code's own license, which usually requires keeping its license text; terms and conditions for use of a work are copyright management information under §1202(c)(6).

> **Common remediation:** If the bundled code's license requires attribution, keep this file with the code and mention it in the project's documentation.

[About this rule](../../docs/methodology.md#vendor-license)

- `d3d12/LICENSE` — A license or notice file outside the repository root, which usually indicates bundled third-party code.
- `third_party/bcpack-rs/LICENSE-APACHE` — A license or notice file outside the repository root, which usually indicates bundled third-party code.
- `third_party/bcpack-rs/LICENSE-MIT` — A license or notice file outside the repository root, which usually indicates bundled third-party code.
- `third_party/xma/COPYING.LGPLv2.1` — A license or notice file outside the repository root, which usually indicates bundled third-party code.
- `third_party/xma/NOTICE.md` — A license or notice file outside the repository root, which usually indicates bundled third-party code.
- `third_party/xtaskqueue/LICENSE` — A license or notice file outside the repository root, which usually indicates bundled third-party code.

### Keyword matches

#### Keyword match (global list) (`KW-GLOBAL`) — 142 findings

> **Legal context:** No specific DMCA provision; such terms can accompany material distributed without the right holder's permission, which 17 U.S.C. §106 reserves to the holder.

> **Common remediation:** If the referenced material belongs to someone else, confirm that it is distributed with permission.

[About this rule](../../docs/methodology.md#kw-global)

- `LICENSE`:65 — Matched keyword "proprietary"
- `LICENSE`:670 — Matched keyword "proprietary"
- `LICENSE`:671 — Matched keyword "proprietary"
- `d3d12/.gitignore`:2 — Matched keyword "proprietary"
- `d3d12/LICENSE`:65 — Matched keyword "proprietary"
- `d3d12/LICENSE`:670 — Matched keyword "proprietary"
- `d3d12/LICENSE`:671 — Matched keyword "proprietary"
- `d3d12/crates/leonida-gpu/src/port_descriptors.rs`:197 — Matched keyword "leaked"
- `d3d12/crates/leonida-loader/src/thunks.rs`:37 — Matched keyword "leaked"
- `d3d12/crates/leonida-loader/src/thunks.rs`:134 — Matched keyword "leaked"
- `d3d12/crates/leonida-loader/src/tls.rs`:141 — Matched keyword "leaked"
- `d3d12/crates/leonida-menu/src/mods.rs`:177 — Matched keyword "leaked"
- `d3d12/crates/leonida-menu/src/mods.rs`:178 — Matched keyword "leaked"
- `d3d12/crates/leonida-menu/src/mods.rs`:179 — Matched keyword "leaked"
- `d3d12/docs/asset-policy.md`:5 — Matched keyword "proprietary"
- `docs/README.md`:113 — Matched keyword "proprietary"
- `docs/coder.md`:68 — Matched keyword "proprietary"
- `docs/d3d12_vulkan.md`:5061 — Matched keyword "proprietary"
- `docs/d3d12_xs_surface.md`:312 — Matched keyword "proprietary"
- `docs/design.md`:307 — Matched keyword "leaked"
- `docs/design.md`:370 — Matched keyword "proprietary"
- `docs/fssm_crosscheck.md`:158 — Matched keyword "proprietary"
- `docs/gpu_test_results.md`:18 — Matched keyword "proprietary"
- `docs/gpu_test_results.md`:28 — Matched keyword "proprietary"
- `docs/gpu_test_results.md`:30 — Matched keyword "proprietary"
- `docs/gpu_test_results.md`:31 — Matched keyword "proprietary"
- `docs/gpu_test_results.md`:35 — Matched keyword "proprietary"
- `docs/gpu_test_results.md`:100 — Matched keyword "proprietary"
- `docs/gpu_test_results.md`:111 — Matched keyword "proprietary"
- `docs/gpu_test_results.md`:144 — Matched keyword "proprietary"
- `docs/gpu_test_results.md`:218 — Matched keyword "proprietary"
- `docs/gpu_test_results.md`:254 — Matched keyword "proprietary"
- `docs/gpu_test_results.md`:279 — Matched keyword "proprietary"
- `docs/mod-menu.md`:298 — Matched keyword "proprietary"
- `gpu-test-results/780M.txt`:2 — Matched keyword "proprietary"
- `gpu-test-results/GB10-DGXSpark.txt`:2 — Matched keyword "proprietary"
- `gpu-test-results/GTX1050Ti-Linux.txt`:62 — Matched keyword "proprietary"
- `gpu-test-results/GTX1080.txt`:2 — Matched keyword "proprietary"
- `gpu-test-results/GraniteRidge-9950X3D.txt`:3 — Matched keyword "proprietary"
- `gpu-test-results/RTX2050.txt`:2 — Matched keyword "proprietary"
- `gpu-test-results/RTX2060SUPER.txt`:2 — Matched keyword "proprietary"
- `gpu-test-results/RTX2070Super.txt`:2 — Matched keyword "proprietary"
- `gpu-test-results/RTX2080Ti.txt`:2 — Matched keyword "proprietary"
- `gpu-test-results/RTX3060-Debian.txt`:2 — Matched keyword "proprietary"
- `gpu-test-results/RTX3060Ti-Windows.txt`:2 — Matched keyword "proprietary"
- `gpu-test-results/RTX3060Ti.txt`:2 — Matched keyword "proprietary"
- `gpu-test-results/RTX3070Ti.txt`:2 — Matched keyword "proprietary"
- `gpu-test-results/RTX3080-62073-CachyOS.txt`:2 — Matched keyword "proprietary"
- `gpu-test-results/RTX3080.txt`:3 — Matched keyword "proprietary"
- `gpu-test-results/RTX3080.txt`:46 — Matched keyword "proprietary"
- … and 92 more occurrences

#### Keyword match (supply-your-own-copy instructions) (`KW-OWNCOPY`) — 2 findings

> **Legal context:** 17 U.S.C. §106 (reproduction and distribution of the game files) and §512(c) notice-and-takedown, as applied by GitHub's DMCA Takedown Policy.

> **Common remediation:** If the project only works with one specific copyrighted game build, documenting where its files come from is commonly reviewed together with the rest of the README.

[About this rule](../../docs/methodology.md#kw-owncopy)

- `d3d12/README.md`:367 — Matched keyword "your own dump"
- `d3d12/leonida.example.toml`:7 — Matched keyword "your own dump"

#### Keyword match (game and publisher names) (`KW-PORTWATCH`) — 117 findings

> **Legal context:** 17 U.S.C. §106 reserves reproduction, derivative works and distribution to the right holder; §512(c) is the notice-and-takedown process GitHub applies. Names themselves are trademark matters, outside the DMCA.

> **Common remediation:** If the referenced material belongs to someone else, confirm that it is distributed with permission.

[About this rule](../../docs/methodology.md#kw-portwatch)

- `AGENTS.md`:9 — Matched keyword "GTA VI"
- `AGENTS.md`:32 — Matched keyword "Rockstar"
- `README.md`:127 — Matched keyword "Grand Theft Auto"
- `README.md`:143 — Matched keyword "Grand Theft Auto"
- `README.md`:234 — Matched keyword "Grand Theft Auto"
- `README.md`:336 — Matched keyword "GTA6"
- `README.md`:348 — Matched keyword "Grand Theft Auto"
- `README.md`:350 — Matched keyword "Grand Theft Auto"
- `d3d12/README.md`:86 — Matched keyword "GTA6"
- `d3d12/README.md`:184 — Matched keyword "GTA6"
- `d3d12/README.md`:414 — Matched keyword "Grand Theft Auto"
- `d3d12/apps/leonida/src/player.rs`:24 — Matched keyword "Vice City"
- `d3d12/apps/leonida/src/run.rs`:154 — Matched keyword "Grand Theft Auto"
- `d3d12/apps/leonida/src/run.rs`:363 — Matched keyword "Grand Theft Auto"
- `d3d12/crates/leonida-gpu/src/compose.rs`:3 — Matched keyword "Grand Theft Auto"
- `d3d12/crates/leonida-gpu/src/compose.rs`:51 — Matched keyword "GTA6"
- `d3d12/crates/leonida-gpu/src/descriptor.rs`:2312 — Matched keyword "GTA6"
- `d3d12/crates/leonida-gpu/src/descriptor/host.rs`:1477 — Matched keyword "GTA6"
- `d3d12/crates/leonida-gpu/src/drops.rs`:15 — Matched keyword "GTA6"
- `d3d12/crates/leonida-gpu/src/host.rs`:4371 — Matched keyword "GTA6"
- `d3d12/crates/leonida-gpu/src/host.rs`:4583 — Matched keyword "GTA6"
- `d3d12/crates/leonida-gpu/src/host.rs`:12208 — Matched keyword "GTA6"
- `d3d12/crates/leonida-gpu/src/pipeline.rs`:953 — Matched keyword "GTA6"
- `d3d12/crates/leonida-gpu/src/pipeline/make.rs`:211 — Matched keyword "GTA6"
- `d3d12/crates/leonida-gpu/src/pipeline/make.rs`:258 — Matched keyword "GTA6"
- `d3d12/crates/leonida-gpu/src/queue.rs`:250 — Matched keyword "GTA6"
- `d3d12/crates/leonida-gpu/src/texback.rs`:152 — Matched keyword "GTA6"
- `d3d12/crates/leonida-hle/src/modules/files.rs`:88 — Matched keyword "GTA6"
- `d3d12/crates/leonida-hle/src/modules/gameinput.rs`:4 — Matched keyword "Grand Theft Auto"
- `d3d12/crates/leonida-hle/src/modules/gameinput/kbm.rs`:1 — Matched keyword "Grand Theft Auto"
- `d3d12/crates/leonida-hle/src/modules/gameinput/kbm.rs`:11 — Matched keyword "Grand Theft Auto"
- `d3d12/crates/leonida-hle/src/modules/glyphs.rs`:208 — Matched keyword "GTA6"
- `d3d12/crates/leonida-hle/src/modules/lifecycle.rs`:358 — Matched keyword "Grand Theft Auto"
- `d3d12/crates/leonida-hle/src/modules/xmem.rs`:189 — Matched keyword "Grand Theft Auto"
- `d3d12/crates/leonida-hle/src/modules/xmem.rs`:1187 — Matched keyword "Grand Theft Auto"
- `d3d12/crates/leonida-hle/src/modules/xmem.rs`:1201 — Matched keyword "Grand Theft Auto"
- `d3d12/crates/leonida-menu/src/actions.rs`:125 — Matched keyword "Vice City"
- `d3d12/crates/leonida-menu/src/actions.rs`:161 — Matched keyword "Vice City"
- `d3d12/crates/leonida-menu/src/tree.rs`:349 — Matched keyword "Vice City"
- `d3d12/crates/leonida-shader/src/emit/lower.rs`:13863 — Matched keyword "GTA6"
- `d3d12/crates/leonida-shader/src/emit/mod.rs`:463 — Matched keyword "GTA6"
- `d3d12/crates/leonida-shader/src/emit/paired_tests.rs`:665 — Matched keyword "GTA6"
- `d3d12/scripts/play-nvidia.ps1`:546 — Matched keyword "GTA6"
- `docs/animation.md`:401 — Matched keyword "GTA VI"
- `docs/animation.md`:590 — Matched keyword "GTA VI"
- `docs/boot_leads.md`:12 — Matched keyword "Rockstar"
- `docs/d3d12_vulkan.md`:5238 — Matched keyword "GTA VI"
- `docs/design.md`:3 — Matched keyword "GTA VI"
- `docs/design.md`:159 — Matched keyword "GTA VI"
- `docs/design.md`:729 — Matched keyword "GTA6"
- … and 67 more occurrences

---
Generated by [VIgil](../../README.md) — Verification & Integrity Guard for Intellectual Licensing. The history of this report is the git history of this file.
