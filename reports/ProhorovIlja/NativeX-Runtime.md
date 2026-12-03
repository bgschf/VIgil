# ProhorovIlja/NativeX-Runtime

Analyzed commit: `b3087ce` (2026-11-24) · Branch: `main` · Detected license: MIT License (MIT)

> Notice: automated static analysis. This report describes signals that were found; it is not a judgment about legality and not legal advice. Legal references are general context about U.S. law, not an assessment of this repository.
> Methodology: [docs/methodology.md](../../docs/methodology.md)

## Summary

| Category | Status |
|---|---|
| Project license | Nothing found |
| DMCA notice history | Nothing found |
| Commonly protected file types | Nothing found |
| Circumvention-related indicators | 3 findings |
| Embedded third-party code | 3 findings |
| Keyword matches | 223 findings |
| Copied snippets | Not evaluated |
| Dependency licenses | Not evaluated |
| Subjective analysis (fair use, etc.) | Not evaluated |

## Details

### Project license

#### Detected project license (`LIC-INFO`) — informational

> **Legal context:** 17 U.S.C. §106 gives the copyright holder exclusive rights; a license grants others permission to use the work under stated terms.

[About this rule](../../docs/methodology.md#lic-info)

- `LICENSE` — Detected license: MIT License (MIT)

### Circumvention-related indicators

#### Circumvention-related term or key format (`CIRC-KEYWORD`) — 3 findings

> **Legal context:** 17 U.S.C. §1201(a)(2) and §1201(b)(1) concern offering or trafficking in technology primarily designed to circumvent technological protection measures. The periodic exemptions adopted under §1201(a)(1)(C) cover only the act of circumvention, not distributing such technology; a few narrow statutory provisions (for example §1201(f) on interoperability) treat specific cases differently.

> **Common remediation:** If the code or text is designed to bypass a technological protection measure, maintainers commonly remove it from the repository and from its git history.

[About this rule](../../docs/methodology.md#circ-keyword)

- `docs/NATIVE_TARGET.md`:14 — Matched pattern "drm-bypass"
- `docs/PE32_AMD64_EXCEPTION_DIRECTORY_2026-11-22.md`:21 — Matched pattern "drm-bypass"
- `docs/PUBLIC_SCOPE.md`:14 — Matched pattern "drm-bypass"

### Embedded third-party code

#### Copyright notice naming another holder (`VENDOR-COPYRIGHT`) — 2 findings

> **Legal context:** 17 U.S.C. §1202 protects the integrity of copyright management information, such as copyright notices, against removal or alteration.

> **Common remediation:** If the file came from another project, keep its original notice intact and include that project's license text.

[About this rule](../../docs/methodology.md#vendor-copyright)

- `third_party/microsoft-gameinput/DualSenseHelper.h`:1 — Copyright notice naming a holder other than the repository owner
- `third_party/microsoft-gameinput/GameInput.h`:1 — Copyright notice naming a holder other than the repository owner

#### License file in a subdirectory (`VENDOR-LICENSE`) — 1 finding

> **Legal context:** 17 U.S.C. §106 and the bundled code's own license, which usually requires keeping its license text; terms and conditions for use of a work are copyright management information under §1202(c)(6).

> **Common remediation:** If the bundled code's license requires attribution, keep this file with the code and mention it in the project's documentation.

[About this rule](../../docs/methodology.md#vendor-license)

- `third_party/iOrange-bcdec/LICENSE` — A license or notice file outside the repository root, which usually indicates bundled third-party code.

### Keyword matches

#### Keyword match (global list) (`KW-GLOBAL`) — 98 findings

> **Legal context:** No specific DMCA provision; such terms can accompany material distributed without the right holder's permission, which 17 U.S.C. §106 reserves to the holder.

> **Common remediation:** If the referenced material belongs to someone else, confirm that it is distributed with permission.

[About this rule](../../docs/methodology.md#kw-global)

- Matched keyword "leaked" in 1 of the last 100 commit messages (latest ee2bc48)
- `CMakeLists.txt`:548 — Matched keyword "proprietary"
- `CMakeLists.txt`:987 — Matched keyword "proprietary"
- `CMakeLists.txt`:988 — Matched keyword "proprietary"
- `CONTRIBUTING.md`:6 — Matched keyword "confidential"
- `CONTRIBUTING.md`:6 — Matched keyword "proprietary"
- `README.md`:54 — Matched keyword "proprietary"
- `README.md`:58 — Matched keyword "proprietary"
- `SECURITY.md`:3 — Matched keyword "proprietary"
- `SECURITY.md`:10 — Matched keyword "confidential"
- `docs/D3D12_WARP_FIXTURE.md`:11 — Matched keyword "proprietary"
- `docs/INPUT_UPSTREAM_REVIEW_2026-11-22.md`:3 — Matched keyword "proprietary"
- `docs/INPUT_UPSTREAM_REVIEW_2026-11-22.md`:11 — Matched keyword "proprietary"
- `docs/NATIVE_ABI_GPU_MEMORY_THIRD_PASS_2026-11-22.md`:32 — Matched keyword "proprietary"
- `docs/NATIVE_ASSET_STREAMING.md`:9 — Matched keyword "leaked"
- `docs/NATIVE_BC1_BC3_TEXTURE_2026-11-22.md`:3 — Matched keyword "proprietary"
- `docs/NATIVE_BC7_MODE6_D3D12_ORACLE_2026-11-22.md`:15 — Matched keyword "proprietary"
- `docs/NATIVE_PC_AUDIO_2026-11-22.md`:11 — Matched keyword "proprietary"
- `docs/NATIVE_PC_AUDIO_RESAMPLE_2026-11-22.md`:17 — Matched keyword "proprietary"
- `docs/NATIVE_PC_BC4_BC5_TEXTURE_2026-11-22.md`:3 — Matched keyword "proprietary"
- `docs/NATIVE_PC_GAMEPAD_ANALOG_2026-11-22.md`:15 — Matched keyword "proprietary"
- `docs/NATIVE_PC_GPU_SDK_GATES_2026-11-22.md`:20 — Matched keyword "leaked"
- `docs/NATIVE_PC_GPU_SDK_GATES_2026-11-22.md`:22 — Matched keyword "leaked"
- `docs/NATIVE_PC_INPUT_2026-11-22.md`:56 — Matched keyword "proprietary"
- `docs/NATIVE_PC_NV12_SURFACE_2026-11-22.md`:13 — Matched keyword "proprietary"
- `docs/NATIVE_PC_PE_EXCEPTION_TLS_INTEGRATION_2026-11-22.md`:26 — Matched keyword "proprietary"
- `docs/NATIVE_PC_PE_EXCEPTION_TLS_INTEGRATION_2026-11-22.md`:35 — Matched keyword "leaked"
- `docs/NATIVE_PC_RAW_MOUSE_FRAME_2026-11-22.md`:27 — Matched keyword "proprietary"
- `docs/NATIVE_PC_REMAPPABLE_INPUT_2026-11-23.md`:37 — Matched keyword "proprietary"
- `docs/NATIVE_PC_TECH_STACK.md`:59 — Matched keyword "leaked"
- `docs/NATIVE_PC_TECH_STACK.md`:59 — Matched keyword "proprietary"
- `docs/NATIVE_PC_VERTICAL_SLICE_2026-11-23.md`:41 — Matched keyword "proprietary"
- `docs/NATIVE_PORT_GATES_2026-11-22.md`:43 — Matched keyword "proprietary"
- `docs/NATIVE_TARGET.md`:14 — Matched keyword "proprietary"
- `docs/NATIVE_WIN_D3D12_BC4_BC5_GPU_CPU_2026-11-22.md`:3 — Matched keyword "proprietary"
- `docs/NATIVE_WIN_D3D12_BC_GPU_CPU_2026-11-22.md`:17 — Matched keyword "proprietary"
- `docs/NATIVE_WIN_DYNAMIC_SEH_UNWIND_2026-11-22.md`:13 — Matched keyword "proprietary"
- `docs/NATIVE_WIN_PLACEHOLDER64_2026-11-22.md`:7 — Matched keyword "proprietary"
- `docs/NATIVE_X64_CPU_DISPATCH_2026-11-23.md`:30 — Matched keyword "proprietary"
- `docs/PE32_AMD64_EXCEPTION_DIRECTORY_2026-11-22.md`:21 — Matched keyword "proprietary"
- `docs/PE32_AMD64_XDATA_V1_2026-11-22.md`:15 — Matched keyword "proprietary"
- `docs/PE32_COMPILED_TLS_PDATA_INTEGRATION_2026-11-22.md`:12 — Matched keyword "proprietary"
- `docs/PE32_IMPORT_SYMBOLS_2026-11-22.md`:25 — Matched keyword "proprietary"
- `docs/PE_EXPORT_INTAKE.md`:15 — Matched keyword "proprietary"
- `docs/PE_INTAKE.md`:14 — Matched keyword "proprietary"
- `docs/PRIMARY_PUBLIC_REFERENCES_2026-11-22.md`:7 — Matched keyword "confidential"
- `docs/PRIMARY_PUBLIC_REFERENCES_2026-11-22.md`:26 — Matched keyword "proprietary"
- `docs/PUBLIC_SCOPE.md`:14 — Matched keyword "confidential"
- `docs/PUBLIC_SCOPE.md`:14 — Matched keyword "proprietary"
- `docs/SOURCES.md`:3 — Matched keyword "proprietary"
- … and 48 more occurrences

#### Keyword match (game and publisher names) (`KW-PORTWATCH`) — 125 findings

> **Legal context:** 17 U.S.C. §106 reserves reproduction, derivative works and distribution to the right holder; §512(c) is the notice-and-takedown process GitHub applies. Names themselves are trademark matters, outside the DMCA.

> **Common remediation:** If the referenced material belongs to someone else, confirm that it is distributed with permission.

[About this rule](../../docs/methodology.md#kw-portwatch)

- Matched keyword "GTA VI" in 7 of the last 100 commit messages (latest 7286314)
- Matched keyword "GTA6" in 1 of the last 100 commit messages (latest 7286314)
- `docs/ANYXBOXX_NATIVE_BUILD_GATE.md`:9 — Matched keyword "GTA VI"
- `docs/ANYXBOXX_NATIVE_BUILD_GATE.md`:22 — Matched keyword "GTA VI"
- `docs/ANYXBOXX_NATIVE_BUILD_GATE.md`:35 — Matched keyword "GTA VI"
- `docs/ANYXBOXX_NATIVE_BUILD_GATE.md`:43 — Matched keyword "GTA VI"
- `docs/D3D12_RASTER_READBACK_2026-11-22.md`:9 — Matched keyword "GTA VI"
- `docs/GPU_API_INTEGRATION_GATES_2026-11-22.md`:36 — Matched keyword "GTA VI"
- `docs/INPUT_UPSTREAM_REVIEW_2026-11-22.md`:3 — Matched keyword "GTA VI"
- `docs/NATIVE_ABI_GPU_MEMORY_THIRD_PASS_2026-11-22.md`:3 — Matched keyword "GTA 6"
- `docs/NATIVE_ABI_GPU_MEMORY_THIRD_PASS_2026-11-22.md`:3 — Matched keyword "GTA VI"
- `docs/NATIVE_ABI_GPU_MEMORY_THIRD_PASS_2026-11-22.md`:9 — Matched keyword "GTA VI"
- `docs/NATIVE_ABI_GPU_MEMORY_THIRD_PASS_2026-11-22.md`:10 — Matched keyword "Rockstar"
- `docs/NATIVE_ABI_GPU_MEMORY_THIRD_PASS_2026-11-22.md`:20 — Matched keyword "GTA VI"
- `docs/NATIVE_ASSET_PRIORITY_STREAMING_2026-11-23.md`:7 — Matched keyword "GTA VI"
- `docs/NATIVE_ASSET_PRIORITY_STREAMING_2026-11-23.md`:29 — Matched keyword "GTA VI"
- `docs/NATIVE_ASSET_PRIORITY_STREAMING_2026-11-23.md`:35 — Matched keyword "GTA VI"
- `docs/NATIVE_BC1_BC3_TEXTURE_2026-11-22.md`:23 — Matched keyword "GTA VI"
- `docs/NATIVE_BC7_FULL_WARP_DIFFERENTIAL_2026-11-23.md`:23 — Matched keyword "GTA VI"
- `docs/NATIVE_BC7_MODE6_D3D12_ORACLE_2026-11-22.md`:13 — Matched keyword "GTA VI"
- `docs/NATIVE_BC_STREAM_PUBLICATION_2026-11-23.md`:3 — Matched keyword "GTA VI"
- `docs/NATIVE_BC_STREAM_PUBLICATION_2026-11-23.md`:5 — Matched keyword "GTA VI"
- `docs/NATIVE_BC_STREAM_PUBLICATION_2026-11-23.md`:12 — Matched keyword "GTA VI"
- `docs/NATIVE_CPU_CROSSPROCESS_64K_2026-11-22.md`:9 — Matched keyword "GTA VI"
- `docs/NATIVE_FULL_BC7_CPU_2026-11-23.md`:34 — Matched keyword "GTA VI"
- `docs/NATIVE_LINUX_VULKAN.md`:7 — Matched keyword "GTA VI"
- `docs/NATIVE_PC_ACTION_REMAP_2026-11-22.md`:19 — Matched keyword "GTA VI"
- `docs/NATIVE_PC_BC4_BC5_TEXTURE_2026-11-22.md`:18 — Matched keyword "GTA VI"
- `docs/NATIVE_PC_FRAME_TIMING_2026-11-22.md`:3 — Matched keyword "GTA VI"
- `docs/NATIVE_PC_FRAME_TIMING_2026-11-22.md`:11 — Matched keyword "GTA VI"
- `docs/NATIVE_PC_GPU_SDK_GATES_2026-11-22.md`:3 — Matched keyword "GTA VI"
- `docs/NATIVE_PC_GPU_SDK_GATES_2026-11-22.md`:36 — Matched keyword "GTA VI"
- `docs/NATIVE_PC_GPU_SDK_GATES_2026-11-22.md`:36 — Matched keyword "Rockstar"
- `docs/NATIVE_PC_INPUT_2026-11-22.md`:3 — Matched keyword "GTA 6"
- `docs/NATIVE_PC_INPUT_2026-11-22.md`:54 — Matched keyword "GTA VI"
- `docs/NATIVE_PC_NV12_SURFACE_2026-11-22.md`:3 — Matched keyword "GTA VI"
- `docs/NATIVE_PC_PE_EXCEPTION_TLS_INTEGRATION_2026-11-22.md`:3 — Matched keyword "GTA 6"
- `docs/NATIVE_PC_PE_EXCEPTION_TLS_INTEGRATION_2026-11-22.md`:3 — Matched keyword "GTA VI"
- `docs/NATIVE_PC_PRESENT_CADENCE_BUDGET_2026-11-23.md`:5 — Matched keyword "GTA VI"
- `docs/NATIVE_PC_PRESENT_CADENCE_BUDGET_2026-11-23.md`:19 — Matched keyword "GTA VI"
- `docs/NATIVE_PC_PRESENT_CADENCE_BUDGET_2026-11-23.md`:30 — Matched keyword "GTA VI"
- `docs/NATIVE_PC_RAW_MOUSE_FRAME_2026-11-22.md`:3 — Matched keyword "GTA VI"
- `docs/NATIVE_PC_REMAPPABLE_INPUT_2026-11-23.md`:5 — Matched keyword "GTA VI"
- `docs/NATIVE_PC_REMAPPABLE_INPUT_2026-11-23.md`:9 — Matched keyword "GTA VI"
- `docs/NATIVE_PC_REMAPPABLE_INPUT_2026-11-23.md`:27 — Matched keyword "GTA VI"
- `docs/NATIVE_PC_SAVE_RECOVERY_2026-11-22.md`:3 — Matched keyword "GTA VI"
- `docs/NATIVE_PC_SAVE_RECOVERY_2026-11-22.md`:3 — Matched keyword "Rockstar"
- `docs/NATIVE_PC_SAVE_RECOVERY_2026-11-22.md`:29 — Matched keyword "GTA VI"
- `docs/NATIVE_PC_SAVE_RECOVERY_2026-11-22.md`:31 — Matched keyword "GTA VI"
- `docs/NATIVE_PC_SDK_API_SUPPORT_2026-11-22.md`:23 — Matched keyword "GTA VI"
- … and 75 more occurrences

---
Generated by [VIgil](../../README.md) — Verification & Integrity Guard for Intellectual Licensing. The history of this report is the git history of this file.
