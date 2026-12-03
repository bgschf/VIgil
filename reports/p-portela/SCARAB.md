# p-portela/SCARAB

Analyzed commit: `655d6f2` (2026-12-01) · Branch: `main` · Detected license: GNU General Public License v3.0 (GPL-3.0)

> Notice: automated static analysis. This report describes signals that were found; it is not a judgment about legality and not legal advice. Legal references are general context about U.S. law, not an assessment of this repository.
> Methodology: [docs/methodology.md](../../docs/methodology.md)

## Summary

| Category | Status |
|---|---|
| Project license | Nothing found |
| DMCA notice history | Nothing found |
| Commonly protected file types | Nothing found |
| Circumvention-related indicators | Nothing found |
| Embedded third-party code | 155 findings |
| Keyword matches | 15 findings |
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

#### Copyright notice naming another holder (`VENDOR-COPYRIGHT`) — 154 findings

> **Legal context:** 17 U.S.C. §1202 protects the integrity of copyright management information, such as copyright notices, against removal or alteration.

> **Common remediation:** If the file came from another project, keep its original notice intact and include that project's license text.

[About this rule](../../docs/methodology.md#vendor-copyright)

- `CMakeLists.txt`:2 — Copyright notice naming a holder other than the repository owner
- `cmake/scarab-platform.cmake`:2 — Copyright notice naming a holder other than the repository owner
- `cmake/toolchain-mingw.cmake`:2 — Copyright notice naming a holder other than the repository owner
- `components/audio-shim/CMakeLists.txt`:2 — Copyright notice naming a holder other than the repository owner
- `components/audio-shim/src/audio_shim.cpp`:2 — Copyright notice naming a holder other than the repository owner
- `components/common/include/debug_console.h`:2 — Copyright notice naming a holder other than the repository owner
- `components/common/include/module_log.h`:2 — Copyright notice naming a holder other than the repository owner
- `components/console-mount/CMakeLists.txt`:2 — Copyright notice naming a holder other than the repository owner
- `components/console-mount/include/console_mount.h`:2 — Copyright notice naming a holder other than the repository owner
- `components/console-mount/src/console_mount.cpp`:2 — Copyright notice naming a holder other than the repository owner
- `components/extension-wrapper/CMakeLists.txt`:2 — Copyright notice naming a holder other than the repository owner
- `components/extension-wrapper/console_extensions.h`:2 — Copyright notice naming a holder other than the repository owner
- `components/extension-wrapper/src/guid_defs.cpp`:2 — Copyright notice naming a holder other than the repository owner
- `components/extension-wrapper/src/iid_console.inc`:2 — Copyright notice naming a holder other than the repository owner
- `components/extension-wrapper/src/wrap.cpp`:2 — Copyright notice naming a holder other than the repository owner
- `components/game-input/CMakeLists.txt`:2 — Copyright notice naming a holder other than the repository owner
- `components/game-input/gameinput.def`:2 — Copyright notice naming a holder other than the repository owner
- `components/game-input/src/gameinput.cpp`:2 — Copyright notice naming a holder other than the repository owner
- `components/game-runtime/CMakeLists.txt`:2 — Copyright notice naming a holder other than the repository owner
- `components/game-runtime/src/xgameruntime.cpp`:2 — Copyright notice naming a holder other than the repository owner
- `components/launcher/CMakeLists.txt`:2 — Copyright notice naming a holder other than the repository owner
- `components/launcher/src/main.cpp`:2 — Copyright notice naming a holder other than the repository owner
- `components/memory-adapter/CMakeLists.txt`:2 — Copyright notice naming a holder other than the repository owner
- `components/memory-adapter/include/memory_adapter.h`:2 — Copyright notice naming a holder other than the repository owner
- `components/memory-adapter/include/uma_access.h`:2 — Copyright notice naming a holder other than the repository owner
- `components/memory-adapter/include/uma_ring.h`:2 — Copyright notice naming a holder other than the repository owner
- `components/memory-adapter/include/uma_tiering.h`:2 — Copyright notice naming a holder other than the repository owner
- `components/memory-adapter/include/xg_layout.h`:2 — Copyright notice naming a holder other than the repository owner
- `components/memory-adapter/include/xmem.h`:2 — Copyright notice naming a holder other than the repository owner
- `components/memory-adapter/src/memory_adapter.cpp`:2 — Copyright notice naming a holder other than the repository owner
- `components/memory-adapter/src/uma_access.cpp`:2 — Copyright notice naming a holder other than the repository owner
- `components/memory-adapter/src/uma_ring.cpp`:2 — Copyright notice naming a holder other than the repository owner
- `components/memory-adapter/src/uma_tiering.cpp`:2 — Copyright notice naming a holder other than the repository owner
- `components/memory-adapter/src/xg_xs_shim.cpp`:2 — Copyright notice naming a holder other than the repository owner
- `components/memory-adapter/src/xmem.cpp`:2 — Copyright notice naming a holder other than the repository owner
- `components/memory-adapter/xg_xs.def`:2 — Copyright notice naming a holder other than the repository owner
- `components/memory-adapter/xmem.def`:2 — Copyright notice naming a holder other than the repository owner
- `components/present-adapter/CMakeLists.txt`:2 — Copyright notice naming a holder other than the repository owner
- `components/present-adapter/include/present_adapter.h`:2 — Copyright notice naming a holder other than the repository owner
- `components/present-adapter/src/present_adapter.cpp`:2 — Copyright notice naming a holder other than the repository owner
- `components/runtime-bridge/CMakeLists.txt`:2 — Copyright notice naming a holder other than the repository owner
- `components/runtime-bridge/src/d3d12_xs_bridge.cpp`:2 — Copyright notice naming a holder other than the repository owner
- `components/runtime-bridge/src/iid_table.cpp`:2 — Copyright notice naming a holder other than the repository owner
- `components/shader-bridge/CMakeLists.txt`:2 — Copyright notice naming a holder other than the repository owner
- `components/shader-bridge/emit_ops.py`:2 — Copyright notice naming a holder other than the repository owner
- `components/shader-bridge/fssm_lib.py`:26 — Copyright notice naming a holder other than the repository owner
- `components/shader-bridge/include/cooked_pso.h`:2 — Copyright notice naming a holder other than the repository owner
- `components/shader-bridge/include/shader_bridge.h`:2 — Copyright notice naming a holder other than the repository owner
- `components/shader-bridge/include/shader_cache.h`:2 — Copyright notice naming a holder other than the repository owner
- `components/shader-bridge/include/shader_dxc.h`:2 — Copyright notice naming a holder other than the repository owner
- … and 104 more occurrences

#### License file in a subdirectory (`VENDOR-LICENSE`) — 1 finding

> **Legal context:** 17 U.S.C. §106 and the bundled code's own license, which usually requires keeping its license text; terms and conditions for use of a work are copyright management information under §1202(c)(6).

> **Common remediation:** If the bundled code's license requires attribution, keep this file with the code and mention it in the project's documentation.

[About this rule](../../docs/methodology.md#vendor-license)

- `components/shader-bridge/third_party/zlib/LICENSE` — A license or notice file outside the repository root, which usually indicates bundled third-party code.

### Keyword matches

#### Keyword match (global list) (`KW-GLOBAL`) — 8 findings

> **Legal context:** No specific DMCA provision; such terms can accompany material distributed without the right holder's permission, which 17 U.S.C. §106 reserves to the holder.

> **Common remediation:** If the referenced material belongs to someone else, confirm that it is distributed with permission.

[About this rule](../../docs/methodology.md#kw-global)

- `LICENSE`:65 — Matched keyword "proprietary"
- `LICENSE`:670 — Matched keyword "proprietary"
- `LICENSE`:671 — Matched keyword "proprietary"
- `components/extension-wrapper/src/wrap.cpp`:628 — Matched keyword "leaked"
- `components/memory-adapter/src/xmem.cpp`:466 — Matched keyword "leaked"
- `docs/isa/xbsc-isa-docs.txt`:389 — Matched keyword "internal use only"
- `docs/plans/2026-11-21-translation-layer-architecture.md`:228 — Matched keyword "leaked"
- `docs/shader-abi-notes.md`:410 — Matched keyword "leaked"

#### Keyword match (game and publisher names) (`KW-PORTWATCH`) — 7 findings

> **Legal context:** 17 U.S.C. §106 reserves reproduction, derivative works and distribution to the right holder; §512(c) is the notice-and-takedown process GitHub applies. Names themselves are trademark matters, outside the DMCA.

> **Common remediation:** If the referenced material belongs to someone else, confirm that it is distributed with permission.

[About this rule](../../docs/methodology.md#kw-portwatch)

- `docs/plans/2026-12-01-shader-translation-layer.md`:25 — Matched keyword "GTA6"
- `docs/plans/2026-12-01-shader-translation-layer.md`:118 — Matched keyword "GTA VI"
- `docs/plans/2026-12-01-shader-translation-layer.md`:119 — Matched keyword "GTA6"
- `docs/plans/2026-12-01-shader-translation-layer.md`:535 — Matched keyword "GTA6"
- `docs/plans/2026-12-01-shader-translation-layer.md`:589 — Matched keyword "GTA6"
- `docs/plans/2026-12-01-shader-translation-layer.md`:594 — Matched keyword "GTA6"
- `tools/boundary_first_diff.py`:11 — Matched keyword "GTA6"

---
Generated by [VIgil](../../README.md) — Verification & Integrity Guard for Intellectual Licensing. The history of this report is the git history of this file.
