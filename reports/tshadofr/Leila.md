# tshadofr/Leila

Analyzed commit: `4070603` (2026-12-31) · Branch: `main` · Detected license: GNU General Public License v3.0 (GPL-3.0)

> Notice: automated static analysis. This report describes signals that were found; it is not a judgment about legality and not legal advice. Legal references are general context about U.S. law, not an assessment of this repository.
> Methodology: [docs/methodology.md](../../docs/methodology.md)

## Summary

| Category | Status |
|---|---|
| Project license | Nothing found |
| DMCA notice history | Nothing found |
| Commonly protected file types | 2 findings |
| Circumvention-related indicators | 2 findings |
| Embedded third-party code | 341 findings |
| Keyword matches | 83 findings |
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

#### Font file (`ASSET-FONT`) — 2 findings

> **Legal context:** 17 U.S.C. §106 gives copyright holders exclusive rights to reproduce and distribute their works; on GitHub these rights are usually enforced through §512(c) notices.

> **Common remediation:** If the font is not openly licensed, replace it with an openly licensed font or remove it; otherwise keep its license file next to it.

[About this rule](../../docs/methodology.md#asset-font)

- `Engine/Native/crates/larp-gpu/src/overlay/fonts/Unbounded-ExtraBold.ttf` — Font file (matched by extension)
- `Engine/Native/crates/larp-gpu/src/overlay/fonts/Unbounded-SemiBold.ttf` — Font file (matched by extension)

### Circumvention-related indicators

#### Circumvention-related term or key format (`CIRC-KEYWORD`) — 2 findings

> **Legal context:** 17 U.S.C. §1201(a)(2) and §1201(b)(1) concern offering or trafficking in technology primarily designed to circumvent technological protection measures. The periodic exemptions adopted under §1201(a)(1)(C) cover only the act of circumvention, not distributing such technology; a few narrow statutory provisions (for example §1201(f) on interoperability) treat specific cases differently.

> **Common remediation:** If the code or text is designed to bypass a technological protection measure, maintainers commonly remove it from the repository and from its git history.

[About this rule](../../docs/methodology.md#circ-keyword)

- `Engine/Native/native/crates/tequila-input/src/native_actions.rs`:243 — Matched pattern "crack"
- `Engine/Native/native/crates/tequila-input/src/native_actions.rs`:244 — Matched pattern "crack"

### Embedded third-party code

#### Copyright notice naming another holder (`VENDOR-COPYRIGHT`) — 327 findings

> **Legal context:** 17 U.S.C. §1202 protects the integrity of copyright management information, such as copyright notices, against removal or alteration.

> **Common remediation:** If the file came from another project, keep its original notice intact and include that project's license text.

[About this rule](../../docs/methodology.md#vendor-copyright)

- `Docs/licenses/SDL3.txt`:4 — Copyright notice naming a holder other than the repository owner
- `Docs/licenses/chasmlol-frame-warp.txt`:3 — Copyright notice naming a holder other than the repository owner
- `Docs/licenses/menu-actions.txt`:3 — Copyright notice naming a holder other than the repository owner
- `Engine/Native/crates/larp-gpu/src/overlay/fonts/OFL-Unbounded.txt`:1 — Copyright notice naming a holder other than the repository owner
- `Engine/Native/crates/larp-shader/src/gfx10/opcodes.rs`:4 — Copyright notice naming a holder other than the repository owner
- `Engine/Native/native/crates/larp-formats/src/texture.rs`:21 — Copyright notice naming a holder other than the repository owner
- `Engine/Native/native/crates/tequila-pc/guard/ffx_antilag2_dx12.h`:3 — Copyright notice naming a holder other than the repository owner
- `Engine/Native/native/crates/tequila-pc/shaders/nis.hlsl`:7 — Copyright notice naming a holder other than the repository owner
- `Engine/Native/native/crates/tequila-pc/shaders/nis/NIS_Main.hlsl`:3 — Copyright notice naming a holder other than the repository owner
- `Engine/Native/native/crates/tequila-pc/shaders/nis/NIS_Scaler.h`:3 — Copyright notice naming a holder other than the repository owner
- `Engine/Native/native/crates/tequila-pc/shaders/sharpen.hlsl`:11 — Copyright notice naming a holder other than the repository owner
- `Engine/Native/native/crates/tequila-pc/src/render/hdr/dolby.rs`:1 — Copyright notice naming a holder other than the repository owner
- `Engine/Native/native/third-party/libdeflate-1.27/common_defs.h`:4 — Copyright notice naming a holder other than the repository owner
- `Engine/Native/native/third-party/libdeflate-1.27/lib/adler32.c`:4 — Copyright notice naming a holder other than the repository owner
- `Engine/Native/native/third-party/libdeflate-1.27/lib/arm/adler32_impl.h`:4 — Copyright notice naming a holder other than the repository owner
- `Engine/Native/native/third-party/libdeflate-1.27/lib/arm/cpu_features.c`:4 — Copyright notice naming a holder other than the repository owner
- `Engine/Native/native/third-party/libdeflate-1.27/lib/arm/cpu_features.h`:4 — Copyright notice naming a holder other than the repository owner
- `Engine/Native/native/third-party/libdeflate-1.27/lib/arm/crc32_impl.h`:4 — Copyright notice naming a holder other than the repository owner
- `Engine/Native/native/third-party/libdeflate-1.27/lib/arm/crc32_pmull_helpers.h`:4 — Copyright notice naming a holder other than the repository owner
- `Engine/Native/native/third-party/libdeflate-1.27/lib/arm/crc32_pmull_wide.h`:4 — Copyright notice naming a holder other than the repository owner
- `Engine/Native/native/third-party/libdeflate-1.27/lib/arm/decompress_impl.h`:4 — Copyright notice naming a holder other than the repository owner
- `Engine/Native/native/third-party/libdeflate-1.27/lib/arm/find_min_cost_path.h`:4 — Copyright notice naming a holder other than the repository owner
- `Engine/Native/native/third-party/libdeflate-1.27/lib/arm/matchfinder_impl.h`:4 — Copyright notice naming a holder other than the repository owner
- `Engine/Native/native/third-party/libdeflate-1.27/lib/bt_matchfinder.h`:4 — Copyright notice naming a holder other than the repository owner
- `Engine/Native/native/third-party/libdeflate-1.27/lib/cpu_features_common.h`:4 — Copyright notice naming a holder other than the repository owner
- `Engine/Native/native/third-party/libdeflate-1.27/lib/decompress_template.h`:4 — Copyright notice naming a holder other than the repository owner
- `Engine/Native/native/third-party/libdeflate-1.27/lib/deflate_decompress.c`:4 — Copyright notice naming a holder other than the repository owner
- `Engine/Native/native/third-party/libdeflate-1.27/lib/find_min_cost_path_template.h`:4 — Copyright notice naming a holder other than the repository owner
- `Engine/Native/native/third-party/libdeflate-1.27/lib/hc_matchfinder.h`:4 — Copyright notice naming a holder other than the repository owner
- `Engine/Native/native/third-party/libdeflate-1.27/lib/ht_matchfinder.h`:4 — Copyright notice naming a holder other than the repository owner
- `Engine/Native/native/third-party/libdeflate-1.27/lib/riscv/matchfinder_impl.h`:4 — Copyright notice naming a holder other than the repository owner
- `Engine/Native/native/third-party/libdeflate-1.27/lib/utils.c`:4 — Copyright notice naming a holder other than the repository owner
- `Engine/Native/native/third-party/libdeflate-1.27/lib/x86/adler32_impl.h`:4 — Copyright notice naming a holder other than the repository owner
- `Engine/Native/native/third-party/libdeflate-1.27/lib/x86/adler32_template.h`:4 — Copyright notice naming a holder other than the repository owner
- `Engine/Native/native/third-party/libdeflate-1.27/lib/x86/cpu_features.c`:4 — Copyright notice naming a holder other than the repository owner
- `Engine/Native/native/third-party/libdeflate-1.27/lib/x86/cpu_features.h`:4 — Copyright notice naming a holder other than the repository owner
- `Engine/Native/native/third-party/libdeflate-1.27/lib/x86/crc32_impl.h`:4 — Copyright notice naming a holder other than the repository owner
- `Engine/Native/native/third-party/libdeflate-1.27/lib/x86/crc32_pclmul_template.h`:4 — Copyright notice naming a holder other than the repository owner
- `Engine/Native/native/third-party/libdeflate-1.27/lib/x86/decompress_impl.h`:4 — Copyright notice naming a holder other than the repository owner
- `Engine/Native/native/third-party/libdeflate-1.27/lib/x86/find_min_cost_path.h`:4 — Copyright notice naming a holder other than the repository owner
- `Engine/Native/native/third-party/libdeflate-1.27/lib/x86/matchfinder_impl.h`:4 — Copyright notice naming a holder other than the repository owner
- `Engine/Native/native/third-party/libdeflate-1.27/lib/zlib_decompress.c`:4 — Copyright notice naming a holder other than the repository owner
- `Engine/Native/native/third-party/opus-1.5.2/celt/_kiss_fft_guts.h`:1 — Copyright notice naming a holder other than the repository owner
- `Engine/Native/native/third-party/opus-1.5.2/celt/arch.h`:1 — Copyright notice naming a holder other than the repository owner
- `Engine/Native/native/third-party/opus-1.5.2/celt/arm/armcpu.h`:1 — Copyright notice naming a holder other than the repository owner
- `Engine/Native/native/third-party/opus-1.5.2/celt/arm/fft_arm.h`:1 — Copyright notice naming a holder other than the repository owner
- `Engine/Native/native/third-party/opus-1.5.2/celt/arm/fixed_arm64.h`:1 — Copyright notice naming a holder other than the repository owner
- `Engine/Native/native/third-party/opus-1.5.2/celt/arm/fixed_armv4.h`:1 — Copyright notice naming a holder other than the repository owner
- `Engine/Native/native/third-party/opus-1.5.2/celt/arm/fixed_armv5e.h`:1 — Copyright notice naming a holder other than the repository owner
- `Engine/Native/native/third-party/opus-1.5.2/celt/arm/kiss_fft_armv4.h`:1 — Copyright notice naming a holder other than the repository owner
- … and 277 more occurrences

#### License file in a subdirectory (`VENDOR-LICENSE`) — 14 findings

> **Legal context:** 17 U.S.C. §106 and the bundled code's own license, which usually requires keeping its license text; terms and conditions for use of a work are copyright management information under §1202(c)(6).

> **Common remediation:** If the bundled code's license requires attribution, keep this file with the code and mention it in the project's documentation.

[About this rule](../../docs/methodology.md#vendor-license)

- `Docs/licenses/NOTICES.txt` — A license or notice file outside the repository root, which usually indicates bundled third-party code.
- `Engine/Native/LICENSE` — A license or notice file outside the repository root, which usually indicates bundled third-party code.
- `Engine/Native/native/LICENSE` — A license or notice file outside the repository root, which usually indicates bundled third-party code.
- `Engine/Native/native/crates/tequila-pc/shaders/nis/LICENSE.txt` — A license or notice file outside the repository root, which usually indicates bundled third-party code.
- `Engine/Native/native/crates/tequila-pc/src/panels/notice.rs` — A license or notice file outside the repository root, which usually indicates bundled third-party code.
- `Engine/Native/native/crates/tequila-pc/src/system/files/dgtex/LICENSE-VISE` — A license or notice file outside the repository root, which usually indicates bundled third-party code.
- `Engine/Native/native/third-party/faster-startup/LICENSE` — A license or notice file outside the repository root, which usually indicates bundled third-party code.
- `Engine/Native/native/third-party/libdeflate-1.27/COPYING` — A license or notice file outside the repository root, which usually indicates bundled third-party code.
- `Engine/Native/native/third-party/opus-1.5.2/COPYING` — A license or notice file outside the repository root, which usually indicates bundled third-party code.
- `Engine/Native/shaders/reno4/NOTICE.txt` — A license or notice file outside the repository root, which usually indicates bundled third-party code.
- `Engine/Native/third-party/renodx/LICENSE` — A license or notice file outside the repository root, which usually indicates bundled third-party code.
- `Engine/Source/Graphics/d3d12ma/LICENSE.txt` — A license or notice file outside the repository root, which usually indicates bundled third-party code.
- `Engine/Source/Graphics/d3d12ma/NOTICES.txt` — A license or notice file outside the repository root, which usually indicates bundled third-party code.
- `Engine/Source/Graphics/src/Upscaling/nis/LICENSE.txt` — A license or notice file outside the repository root, which usually indicates bundled third-party code.

### Keyword matches

#### Keyword match (global list) (`KW-GLOBAL`) — 39 findings

> **Legal context:** No specific DMCA provision; such terms can accompany material distributed without the right holder's permission, which 17 U.S.C. §106 reserves to the holder.

> **Common remediation:** If the referenced material belongs to someone else, confirm that it is distributed with permission.

[About this rule](../../docs/methodology.md#kw-global)

- `Engine/Native/LICENSE`:65 — Matched keyword "proprietary"
- `Engine/Native/LICENSE`:670 — Matched keyword "proprietary"
- `Engine/Native/LICENSE`:671 — Matched keyword "proprietary"
- `Engine/Native/native/LICENSE`:65 — Matched keyword "proprietary"
- `Engine/Native/native/LICENSE`:670 — Matched keyword "proprietary"
- `Engine/Native/native/LICENSE`:671 — Matched keyword "proprietary"
- `Engine/Native/native/crates/larp-core/src/i18n.rs`:191 — Matched keyword "leaked"
- `Engine/Native/native/crates/larp-core/src/i18n.rs`:193 — Matched keyword "leaked"
- `Engine/Native/native/crates/larp-core/src/i18n.rs`:194 — Matched keyword "leaked"
- `Engine/Native/native/crates/larp-loader/src/thunks.rs`:37 — Matched keyword "leaked"
- `Engine/Native/native/crates/larp-loader/src/thunks.rs`:126 — Matched keyword "leaked"
- `Engine/Native/native/crates/larp-loader/src/tls.rs`:194 — Matched keyword "leaked"
- `Engine/Native/native/crates/larp-loader/src/tls.rs`:202 — Matched keyword "leaked"
- `Engine/Native/native/crates/tequila-pc/src/engine/audio_cmd_ring/tests.rs`:653 — Matched keyword "leaked"
- `Engine/Native/native/crates/tequila-pc/src/engine/audio_cmd_ring/tests.rs`:658 — Matched keyword "leaked"
- `Engine/Native/native/crates/tequila-pc/src/engine/threads.rs`:289 — Matched keyword "leaked"
- `Engine/Native/native/crates/tequila-pc/src/mods.rs`:189 — Matched keyword "leaked"
- `Engine/Native/native/crates/tequila-pc/src/mods/host_name.rs`:214 — Matched keyword "leaked"
- `Engine/Native/native/crates/tequila-pc/src/mods/host_name.rs`:244 — Matched keyword "leaked"
- `Engine/Native/native/crates/tequila-pc/src/mods/host_name.rs`:251 — Matched keyword "leaked"
- `Engine/Native/native/crates/tequila-pc/src/mods/host_name.rs`:252 — Matched keyword "leaked"
- `Engine/Native/native/crates/tequila-pc/src/mods/host_name.rs`:262 — Matched keyword "leaked"
- `Engine/Native/native/crates/tequila-pc/src/mods/host_name.rs`:275 — Matched keyword "leaked"
- `Engine/Native/native/crates/tequila-pc/src/mods/host_name.rs`:276 — Matched keyword "leaked"
- `Engine/Native/native/crates/tequila-pc/src/render/renewed/light.rs`:727 — Matched keyword "leaked"
- `Engine/Native/native/crates/tequila-pc/src/render/renewed/light.rs`:728 — Matched keyword "leaked"
- `Engine/Native/native/crates/tequila-pc/src/render/warp/camera_tests.rs`:455 — Matched keyword "leaked"
- `Engine/Native/native/crates/tequila-pc/src/render/warp/camera_tests.rs`:457 — Matched keyword "leaked"
- `Engine/Source/App/src/Launch/host_name.rs`:164 — Matched keyword "leaked"
- `Engine/Source/App/src/Launch/host_name.rs`:195 — Matched keyword "leaked"
- `Engine/Source/App/src/Launch/host_name.rs`:196 — Matched keyword "leaked"
- `Engine/Source/Graphics/src/Descriptors/descriptor/stage.rs`:2384 — Matched keyword "leaked"
- `Engine/Source/Graphics/src/Descriptors/descriptor/stage.rs`:2390 — Matched keyword "leaked"
- `Engine/Source/Graphics/src/Submission/queue.rs`:1674 — Matched keyword "leaked"
- `Engine/Source/Shader/src/emit/by_hash.rs`:1161 — Matched keyword "leaked"
- `Engine/Source/Shader/src/emit/by_hash.rs`:1165 — Matched keyword "leaked"
- `LICENSE`:65 — Matched keyword "proprietary"
- `LICENSE`:670 — Matched keyword "proprietary"
- `LICENSE`:671 — Matched keyword "proprietary"

#### Keyword match (game and publisher names) (`KW-PORTWATCH`) — 44 findings

> **Legal context:** 17 U.S.C. §106 reserves reproduction, derivative works and distribution to the right holder; §512(c) is the notice-and-takedown process GitHub applies. Names themselves are trademark matters, outside the DMCA.

> **Common remediation:** If the referenced material belongs to someone else, confirm that it is distributed with permission.

[About this rule](../../docs/methodology.md#kw-portwatch)

- `Engine/Native/crates/larp-gpu/src/overlay/tequila_ui.rs`:976 — Matched keyword "GTA 6"
- `Engine/Native/crates/larp-gpu/src/overlay/tequila_ui.rs`:1813 — Matched keyword "GTA 6"
- `Engine/Native/crates/larp-gpu/src/overlay/tequila_ui.rs`:2079 — Matched keyword "GTA 6"
- `Engine/Native/crates/larp-gpu/src/overlay/tequila_ui.rs`:2518 — Matched keyword "GTA 6"
- `Engine/Native/crates/larp-gpu/src/overlay/tequila_ui.rs`:4517 — Matched keyword "Grand Theft Auto"
- `Engine/Native/crates/larp-gpu/src/overlay/tequila_ui.rs`:4532 — Matched keyword "Grand Theft Auto"
- `Engine/Native/crates/larp-modman/src/profiles.txt`:6 — Matched keyword "GTA6"
- `Engine/Native/crates/larp-modman/src/profiles.txt`:33 — Matched keyword "GTA6"
- `Engine/Native/crates/larp-modman/src/profiles.txt`:34 — Matched keyword "GTA6"
- `Engine/Native/crates/larp-modman/src/profiles.txt`:38 — Matched keyword "GTA VI"
- `Engine/Native/crates/larp-modman/src/profiles.txt`:38 — Matched keyword "GTA6"
- `Engine/Native/crates/larp-shader/src/emit/by_hash/code.rs`:484 — Matched keyword "Vice City"
- `Engine/Native/crates/larp-shader/src/emit/by_hash/code.rs`:529 — Matched keyword "Vice City"
- `Engine/Native/crates/larp-shader/src/emit/by_hash/tune_table.rs`:647 — Matched keyword "Vice City"
- `Engine/Native/crates/larp-shader/src/emit/sites/table.rs`:7 — Matched keyword "GTA VI"
- `Engine/Native/native/crates/larp-game/src/prompts/hook.rs`:1080 — Matched keyword "Rockstar"
- `Engine/Native/native/crates/tequila-input/src/mouselook.rs`:283 — Matched keyword "GTA VI"
- `Engine/Native/native/crates/tequila-input/src/native_actions.rs`:327 — Matched keyword "Rockstar"
- `Engine/Native/native/crates/tequila-input/src/vehicle.rs`:71 — Matched keyword "GTA VI"
- `Engine/Native/native/crates/tequila-input/src/vehicle.rs`:481 — Matched keyword "GTA VI"
- `Engine/Native/native/crates/tequila-pc/src/engine/view_angle.rs`:3 — Matched keyword "GTA6"
- `Engine/Native/native/crates/tequila-pc/src/engine/wide_options.rs`:6 — Matched keyword "GTA VI"
- `Engine/Native/native/crates/tequila-pc/src/panels/waiting.rs`:362 — Matched keyword "Grand Theft Auto"
- `Engine/Native/native/crates/tequila-pc/src/panels/waiting.rs`:427 — Matched keyword "Grand Theft Auto"
- `Engine/Native/native/crates/tequila-pc/src/player/photos.rs`:4 — Matched keyword "Grand Theft Auto"
- `Engine/Native/native/crates/tequila-pc/src/player/photos.rs`:206 — Matched keyword "Grand Theft Auto"
- `Engine/Native/native/crates/tequila-pc/src/player/photos.rs`:219 — Matched keyword "Grand Theft Auto"
- `Engine/Native/native/crates/tequila-pc/src/player/photos.rs`:241 — Matched keyword "Grand Theft Auto"
- `Engine/Native/native/crates/tequila-pc/src/start.rs`:69 — Matched keyword "Grand Theft Auto"
- `Engine/Native/native/locales/cs.json`:15 — Matched keyword "Vice City"
- `Engine/Native/native/locales/de.json`:19 — Matched keyword "Vice City"
- `Engine/Native/native/locales/en.json`:16 — Matched keyword "Vice City"
- `Engine/Native/native/locales/es.json`:17 — Matched keyword "Vice City"
- `Engine/Native/native/locales/fr.json`:19 — Matched keyword "Vice City"
- `Engine/Native/native/locales/it.json`:16 — Matched keyword "Vice City"
- `Engine/Native/native/locales/pl.json`:15 — Matched keyword "Vice City"
- `Engine/Native/native/locales/pt-BR.json`:15 — Matched keyword "Vice City"
- `Engine/Native/native/locales/tr.json`:16 — Matched keyword "Vice City"
- `Engine/Native/native/locales/vi.json`:15 — Matched keyword "Vice City"
- `Engine/Source/App/src/Launch/discord/region.rs`:25 — Matched keyword "Vice City"
- `Engine/Source/App/src/Launch/discord/region.rs`:27 — Matched keyword "Vice City"
- `Engine/Source/App/src/Launch/discord/region.rs`:41 — Matched keyword "Vice City"
- `Engine/Source/App/src/Launch/discord/region.rs`:106 — Matched keyword "Vice City"
- `Engine/Source/App/src/Launch/discord/region.rs`:117 — Matched keyword "Vice City"

---
Generated by [VIgil](../../README.md) — Verification & Integrity Guard for Intellectual Licensing. The history of this report is the git history of this file.
