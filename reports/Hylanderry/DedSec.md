# Hylanderry/DedSec

Analyzed commit: `c44b38c` (2026-11-23) · Branch: `dedsec-clean` · Detected license: MIT License (MIT)

> Notice: automated static analysis. This report describes signals that were found; it is not a judgment about legality and not legal advice. Legal references are general context about U.S. law, not an assessment of this repository.
> Methodology: [docs/methodology.md](../../docs/methodology.md)

## Summary

| Category | Status |
|---|---|
| Project license | Nothing found |
| DMCA notice history | Nothing found |
| Commonly protected file types | Nothing found |
| Circumvention-related indicators | Nothing found |
| Embedded third-party code | 15 findings |
| Keyword matches | 60 findings |
| Copied snippets | Not evaluated |
| Dependency licenses | Not evaluated |
| Subjective analysis (fair use, etc.) | Not evaluated |

## Details

### Project license

#### Detected project license (`LIC-INFO`) — informational

> **Legal context:** 17 U.S.C. §106 gives the copyright holder exclusive rights; a license grants others permission to use the work under stated terms.

[About this rule](../../docs/methodology.md#lic-info)

- `LICENSE` — Detected license: MIT License (MIT)

### Embedded third-party code

#### Copyright notice naming another holder (`VENDOR-COPYRIGHT`) — 14 findings

> **Legal context:** 17 U.S.C. §1202 protects the integrity of copyright management information, such as copyright notices, against removal or alteration.

> **Common remediation:** If the file came from another project, keep its original notice intact and include that project's license text.

[About this rule](../../docs/methodology.md#vendor-copyright)

- `third_party/xtaskqueue/Include/XAsync.h`:1 — Copyright notice naming a holder other than the repository owner
- `third_party/xtaskqueue/Include/XAsyncProvider.h`:1 — Copyright notice naming a holder other than the repository owner
- `third_party/xtaskqueue/Include/XTaskQueue.h`:1 — Copyright notice naming a holder other than the repository owner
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

#### License file in a subdirectory (`VENDOR-LICENSE`) — 1 finding

> **Legal context:** 17 U.S.C. §106 and the bundled code's own license, which usually requires keeping its license text; terms and conditions for use of a work are copyright management information under §1202(c)(6).

> **Common remediation:** If the bundled code's license requires attribution, keep this file with the code and mention it in the project's documentation.

[About this rule](../../docs/methodology.md#vendor-license)

- `third_party/xtaskqueue/LICENSE` — A license or notice file outside the repository root, which usually indicates bundled third-party code.

### Keyword matches

#### Keyword match (global list) (`KW-GLOBAL`) — 13 findings

> **Legal context:** No specific DMCA provision; such terms can accompany material distributed without the right holder's permission, which 17 U.S.C. §106 reserves to the holder.

> **Common remediation:** If the referenced material belongs to someone else, confirm that it is distributed with permission.

[About this rule](../../docs/methodology.md#kw-global)

- `docs/d3d12_xs_surface.md`:292 — Matched keyword "proprietary"
- `docs/fssm_crosscheck.md`:109 — Matched keyword "proprietary"
- `runtime/shims/gdeflate_decompressor.cpp`:2 — Matched keyword "proprietary"
- `runtime/shims/gdeflate_decompressor.h`:2 — Matched keyword "proprietary"
- `tests/test_rtti_scan.py`:7 — Matched keyword "proprietary"
- `tests/test_shader_carve.py`:5 — Matched keyword "proprietary"
- `tests/test_shader_profile.py`:5 — Matched keyword "proprietary"
- `tests/test_world_build.py`:1666 — Matched keyword "leaked"
- `third_party/xtaskqueue/Include/XAsync.h`:75 — Matched keyword "internal use only"
- `third_party/xtaskqueue/Source/Task/LocklessQueue.h`:154 — Matched keyword "leaked"
- `third_party/xtaskqueue/Source/Task/LocklessQueue.h`:258 — Matched keyword "leaked"
- `third_party/xtaskqueue/Source/Task/TaskQueueImpl.h`:25 — Matched keyword "leaked"
- `third_party/xtaskqueue/Source/Task/XTaskQueuePriv.h`:192 — Matched keyword "leaked"

#### Keyword match (game and publisher names) (`KW-PORTWATCH`) — 47 findings

> **Legal context:** 17 U.S.C. §106 reserves reproduction, derivative works and distribution to the right holder; §512(c) is the notice-and-takedown process GitHub applies. Names themselves are trademark matters, outside the DMCA.

> **Common remediation:** If the referenced material belongs to someone else, confirm that it is distributed with permission.

[About this rule](../../docs/methodology.md#kw-portwatch)

- Matched keyword "GTA VI" in 2 of the last 51 commit messages (latest 6b7891a)
- Matched keyword "Rockstar" in 1 of the last 51 commit messages (latest 11d09f2)
- Matched keyword "Take-Two" in 1 of the last 51 commit messages (latest 11d09f2)
- `.leonida-changes.md`:34 — Matched keyword "GTA VI"
- `AGENTS.md`:9 — Matched keyword "GTA VI"
- `AGENTS.md`:20 — Matched keyword "Rockstar"
- `README.md`:14 — Matched keyword "Grand Theft Auto"
- `README.md`:250 — Matched keyword "Grand Theft Auto"
- `ROADMAP.md`:1 — Matched keyword "GTA VI"
- `ROADMAP.md`:3 — Matched keyword "GTA VI"
- `ROADMAP.md`:91 — Matched keyword "GTA VI"
- `SECURITY.md`:61 — Matched keyword "Rockstar"
- `build_cmake.bat`:3 — Matched keyword "GTA VI"
- `build_log.txt`:4 — Matched keyword "GTA VI"
- `build_runtime.bat`:2 — Matched keyword "GTA VI"
- `build_runtime.bat`:5 — Matched keyword "GTA VI"
- `build_runtime.ps1`:12 — Matched keyword "GTA VI"
- `dedsec_launcher.py`:3 — Matched keyword "GTA VI"
- `dedsec_launcher.py`:18 — Matched keyword "GTA VI"
- `dedsec_launcher.py`:25 — Matched keyword "GTA VI"
- `dedsec_launcher.py`:25 — Matched keyword "GTA6"
- `dedsec_launcher.py`:47 — Matched keyword "GTA VI"
- `dedsec_launcher.py`:178 — Matched keyword "GTA VI"
- `docs/BOOT_ROADMAP.md`:1 — Matched keyword "GTA VI"
- `docs/BOOT_ROADMAP.md`:37 — Matched keyword "GTA VI"
- `docs/BOOT_ROADMAP.md`:51 — Matched keyword "GTA VI"
- `docs/D3D12_VULKAN_GAPS.md`:50 — Matched keyword "GTA VI"
- `docs/d3d12_vulkan.md`:958 — Matched keyword "GTA VI"
- `docs/design.md`:3 — Matched keyword "GTA VI"
- `docs/design.md`:346 — Matched keyword "GTA6"
- `docs/rpf.md`:3 — Matched keyword "GTA VI"
- `docs/textures.md`:555 — Matched keyword "GTA6"
- `docs/textures.md`:556 — Matched keyword "GTA6"
- `docs/textures.md`:562 — Matched keyword "GTA VI"
- `run_ninja.ps1`:3 — Matched keyword "GTA VI"
- `runtime/shims/dedsec_fsr3.h`:2 — Matched keyword "GTA VI"
- `runtime/src/rpf9_reader.cpp`:2 — Matched keyword "GTA VI"
- `runtime/src/rpf9_reader.cpp`:25 — Matched keyword "RAGE engine"
- `runtime/src/rpf9_reader.h`:2 — Matched keyword "GTA VI"
- `runtime/src/vfs.h`:140 — Matched keyword "GTA6"
- `runtime/test/rpf9_reader_test.cpp`:52 — Matched keyword "RAGE engine"
- `runtime/test/vfs_test.cpp`:99 — Matched keyword "GTA6"
- `runtime/test/vfs_test.cpp`:100 — Matched keyword "GTA6"
- `scripts/rebrand_to_dedsec.py`:39 — Matched keyword "GTA VI"
- `tools/classify_carve.py`:5 — Matched keyword "Rockstar"
- `tools/fssm_unpack.py`:3 — Matched keyword "GTA VI"
- `tools/tex_headers.py`:3 — Matched keyword "GTA VI"

---
Generated by [VIgil](../../README.md) — Verification & Integrity Guard for Intellectual Licensing. The history of this report is the git history of this file.
