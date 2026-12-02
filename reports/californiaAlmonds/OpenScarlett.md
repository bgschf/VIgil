# californiaAlmonds/OpenScarlett

Analyzed commit: `4029856` (2026-12-02) · Branch: `main` · Detected license: GNU General Public License v3.0 (GPL-3.0)

> Notice: automated static analysis. This report describes signals that were found; it is not a judgment about legality and not legal advice. Legal references are general context about U.S. law, not an assessment of this repository.
> Methodology: [docs/methodology.md](../../docs/methodology.md)

## Summary

| Category | Status |
|---|---|
| Project license | Nothing found |
| DMCA notice history | Nothing found |
| Commonly protected file types | Nothing found |
| Circumvention-related indicators | Nothing found |
| Embedded third-party code | 68 findings |
| Keyword matches | 22 findings |
| Copied snippets | Not evaluated |
| Dependency licenses | Not evaluated |
| Subjective analysis (fair use, etc.) | Not evaluated |

## Details

### Project license

#### Detected project license (`LIC-INFO`) — informational

Legal context: 17 U.S.C. §106 gives the copyright holder exclusive rights; a license grants others permission to use the work under stated terms.

[About this rule](../../docs/methodology.md#lic-info)

- `LICENSE` — Detected license: GNU General Public License v3.0 (GPL-3.0)

### Embedded third-party code

#### Copyright notice naming another holder (`VENDOR-COPYRIGHT`) — 66 findings

Legal context: 17 U.S.C. §1202 protects the integrity of copyright management information, such as copyright notices, against removal or alteration.

Common remediation: If the file came from another project, keep its original notice intact and include that project's license text.

[About this rule](../../docs/methodology.md#vendor-copyright)

- `THIRD_PARTY_NOTICES.md`:7 — Copyright notice naming a holder other than the repository owner
- `src/gpu/d3d12_xs/fence_progress_sampler.cpp`:1 — Copyright notice naming a holder other than the repository owner
- `src/gpu/d3d12_xs/fence_progress_sampler.h`:1 — Copyright notice naming a holder other than the repository owner
- `src/gpu/d3d12_xs/gpu_breadcrumbs.cpp`:1 — Copyright notice naming a holder other than the repository owner
- `src/gpu/d3d12_xs/gpu_breadcrumbs.h`:1 — Copyright notice naming a holder other than the repository owner
- `src/gpu/d3d12_xs/native_pso_cache.cpp`:1 — Copyright notice naming a holder other than the repository owner
- `src/gpu/d3d12_xs/native_pso_cache.h`:1 — Copyright notice naming a holder other than the repository owner
- `src/gpu/d3d12_xs/pso_fail_dump.cpp`:1 — Copyright notice naming a holder other than the repository owner
- `src/gpu/d3d12_xs/pso_fail_dump.h`:1 — Copyright notice naming a holder other than the repository owner
- `src/gpu/lift_too_big_marker.h`:1 — Copyright notice naming a holder other than the repository owner
- `src/io/bcpack_xbox_mdu.cpp`:2 — Copyright notice naming a holder other than the repository owner
- `src/io/bcpack_xbox_mdu.h`:2 — Copyright notice naming a holder other than the repository owner
- `tests/gdkx_bringup/samples/SimpleBezier/Assets/SimpleBezier.hlsli`:7 — Copyright notice naming a holder other than the repository owner
- `tests/gdkx_bringup/samples/SimpleBezier/Main.cpp`:7 — Copyright notice naming a holder other than the repository owner
- `tests/gdkx_bringup/samples/SimpleBezier/SimpleBezier.cpp`:5 — Copyright notice naming a holder other than the repository owner
- `tests/gdkx_bringup/samples/SimpleBezier/SimpleBezier.h`:5 — Copyright notice naming a holder other than the repository owner
- `tests/gdkx_bringup/samples/SimpleBezier/pch.cpp`:7 — Copyright notice naming a holder other than the repository owner
- `tests/gdkx_bringup/samples/SimpleBezier/pch.h`:7 — Copyright notice naming a holder other than the repository owner
- `tests/gdkx_bringup/samples/SimpleCompute/Main.cpp`:7 — Copyright notice naming a holder other than the repository owner
- `tests/gdkx_bringup/samples/SimpleCompute/SimpleCompute.cpp`:5 — Copyright notice naming a holder other than the repository owner
- `tests/gdkx_bringup/samples/SimpleCompute/SimpleCompute.h`:5 — Copyright notice naming a holder other than the repository owner
- `tests/gdkx_bringup/samples/SimpleCompute/fractal.hlsl`:6 — Copyright notice naming a holder other than the repository owner
- `tests/gdkx_bringup/samples/SimpleCompute/pch.cpp`:7 — Copyright notice naming a holder other than the repository owner
- `tests/gdkx_bringup/samples/SimpleCompute/pch.h`:7 — Copyright notice naming a holder other than the repository owner
- `tests/gdkx_bringup/samples/SimpleInstancing/Main.cpp`:7 — Copyright notice naming a holder other than the repository owner
- `tests/gdkx_bringup/samples/SimpleInstancing/Shared.h`:7 — Copyright notice naming a holder other than the repository owner
- `tests/gdkx_bringup/samples/SimpleInstancing/SimpleInstancing.cpp`:5 — Copyright notice naming a holder other than the repository owner
- `tests/gdkx_bringup/samples/SimpleInstancing/SimpleInstancing.h`:5 — Copyright notice naming a holder other than the repository owner
- `tests/gdkx_bringup/samples/SimpleInstancing/SimpleInstancing.hlsli`:7 — Copyright notice naming a holder other than the repository owner
- `tests/gdkx_bringup/samples/SimpleInstancing/pch.cpp`:7 — Copyright notice naming a holder other than the repository owner
- `tests/gdkx_bringup/samples/SimpleInstancing/pch.h`:7 — Copyright notice naming a holder other than the repository owner
- `tests/gdkx_bringup/samples/SimpleLighting/Main.cpp`:7 — Copyright notice naming a holder other than the repository owner
- `tests/gdkx_bringup/samples/SimpleLighting/SimpleLighting.cpp`:5 — Copyright notice naming a holder other than the repository owner
- `tests/gdkx_bringup/samples/SimpleLighting/SimpleLighting.h`:5 — Copyright notice naming a holder other than the repository owner
- `tests/gdkx_bringup/samples/SimpleLighting/SimpleLighting.hlsli`:7 — Copyright notice naming a holder other than the repository owner
- `tests/gdkx_bringup/samples/SimpleLighting/pch.cpp`:7 — Copyright notice naming a holder other than the repository owner
- `tests/gdkx_bringup/samples/SimpleLighting/pch.h`:7 — Copyright notice naming a holder other than the repository owner
- `tests/gdkx_bringup/samples/SimpleTexture/Main.cpp`:7 — Copyright notice naming a holder other than the repository owner
- `tests/gdkx_bringup/samples/SimpleTexture/PixelShader.hlsl`:7 — Copyright notice naming a holder other than the repository owner
- `tests/gdkx_bringup/samples/SimpleTexture/SimpleTexture.cpp`:5 — Copyright notice naming a holder other than the repository owner
- `tests/gdkx_bringup/samples/SimpleTexture/SimpleTexture.h`:5 — Copyright notice naming a holder other than the repository owner
- `tests/gdkx_bringup/samples/SimpleTexture/VertexShader.hlsl`:7 — Copyright notice naming a holder other than the repository owner
- `tests/gdkx_bringup/samples/SimpleTexture/pch.cpp`:7 — Copyright notice naming a holder other than the repository owner
- `tests/gdkx_bringup/samples/SimpleTexture/pch.h`:7 — Copyright notice naming a holder other than the repository owner
- `tests/gdkx_bringup/samples/SimpleTriangle/Main.cpp`:7 — Copyright notice naming a holder other than the repository owner
- `tests/gdkx_bringup/samples/SimpleTriangle/PixelShader.hlsl`:7 — Copyright notice naming a holder other than the repository owner
- `tests/gdkx_bringup/samples/SimpleTriangle/SimpleTriangle.cpp`:5 — Copyright notice naming a holder other than the repository owner
- `tests/gdkx_bringup/samples/SimpleTriangle/SimpleTriangle.h`:5 — Copyright notice naming a holder other than the repository owner
- `tests/gdkx_bringup/samples/SimpleTriangle/VertexShader.hlsl`:7 — Copyright notice naming a holder other than the repository owner
- `tests/gdkx_bringup/samples/SimpleTriangle/pch.cpp`:7 — Copyright notice naming a holder other than the repository owner
- … and 16 more occurrences

#### License file in a subdirectory (`VENDOR-LICENSE`) — 2 findings

Legal context: 17 U.S.C. §106 and the bundled code's own license, which usually requires keeping its license text; terms and conditions for use of a work are copyright management information under §1202(c)(6).

Common remediation: If the bundled code's license requires attribution, keep this file with the code and mention it in the project's documentation.

[About this rule](../../docs/methodology.md#vendor-license)

- `tests/gdkx_bringup/samples/LICENSE.Microsoft-Xbox-GDK-Samples.txt` — A license or notice file outside the repository root, which usually indicates bundled third-party code.
- `tests/gdkx_bringup_extra/LICENSE` — A license or notice file outside the repository root, which usually indicates bundled third-party code.

### Keyword matches

#### Keyword match (global list) (`KW-GLOBAL`) — 18 findings

Legal context: No specific DMCA provision; such terms can accompany material distributed without the right holder's permission, which 17 U.S.C. §106 reserves to the holder.

Common remediation: If the referenced material belongs to someone else, confirm that it is distributed with permission.

[About this rule](../../docs/methodology.md#kw-global)

- `AGENTS.md`:11 — Matched keyword "proprietary"
- `LICENSE`:65 — Matched keyword "proprietary"
- `LICENSE`:670 — Matched keyword "proprietary"
- `LICENSE`:671 — Matched keyword "proprietary"
- `src/gpu/d3d12_xs/command_queue_x.cpp`:973 — Matched keyword "leaked"
- `src/gpu/d3d12_xs/device_x.cpp`:9033 — Matched keyword "proprietary"
- `src/launcher/hwtest_runner.cpp`:956 — Matched keyword "leaked"
- `src/loader/hook_dll.cpp`:6253 — Matched keyword "leaked"
- `src/shims/acphal_shim.cpp`:1839 — Matched keyword "leaked"
- `src/shims/acphal_shim.cpp`:1911 — Matched keyword "leaked"
- `src/shims/gameinput_shim.cpp`:417 — Matched keyword "leaked"
- `src/shims/va_history.cpp`:152 — Matched keyword "leaked"
- `src/shims/xmem_shim.cpp`:709 — Matched keyword "proprietary"
- `tests/external_gdk/gdk_external_dstorage_async.cpp`:778 — Matched keyword "leaked"
- `tests/gdk_samples/gdk_meshlet_cull.cpp`:300 — Matched keyword "leaked"
- `tests/gdk_samples/gdk_meshlet_cull.cpp`:1166 — Matched keyword "leaked"
- `tests/test_s16_media_storage_audio.cpp`:1005 — Matched keyword "leaked"
- `tests/test_ue5_d3d12_exports.cpp`:297 — Matched keyword "leaked"

#### Keyword match (game and publisher names) (`KW-PORTWATCH`) — 4 findings

Legal context: No specific DMCA provision; such terms can accompany material distributed without the right holder's permission, which 17 U.S.C. §106 reserves to the holder.

Common remediation: If the referenced material belongs to someone else, confirm that it is distributed with permission.

[About this rule](../../docs/methodology.md#kw-portwatch)

- `include/openscarlett/gpu/rdna2_xbox_container.h`:372 — Matched keyword "GTA VI"
- `src/gpu/d3d12_xs/device_x.cpp`:18298 — Matched keyword "GTA VI"
- `src/shims/d3d12_xs_shim.cpp`:5089 — Matched keyword "Rockstar"
- `tests/test_retail_audio_engine.cpp`:300 — Matched keyword "GTA VI"

---
Generated by [VIgil](../../README.md) — Verification & Integrity Guard for Intellectual Licensing. The history of this report is the git history of this file.
