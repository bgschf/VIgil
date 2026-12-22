# JamesCicada/GTAVI-Recomp

Analyzed commit: `dec597a` (2026-12-22) · Branch: `main` · Detected license: GNU General Public License v3.0 (GPL-3.0)

> Notice: automated static analysis. This report describes signals that were found; it is not a judgment about legality and not legal advice. Legal references are general context about U.S. law, not an assessment of this repository.
> Methodology: [docs/methodology.md](../../docs/methodology.md)

## Summary

| Category | Status |
|---|---|
| Project license | Nothing found |
| DMCA notice history | 1 finding |
| Commonly protected file types | 9 findings |
| Circumvention-related indicators | 2 findings |
| Embedded third-party code | 320 findings |
| Keyword matches | 78 findings |
| Copied snippets | Not evaluated |
| Dependency licenses | Not evaluated |
| Subjective analysis (fair use, etc.) | Not evaluated |

## Details

### Project license

#### Detected project license (`LIC-INFO`) — informational

> **Legal context:** 17 U.S.C. §106 gives the copyright holder exclusive rights; a license grants others permission to use the work under stated terms.

[About this rule](../../docs/methodology.md#lic-info)

- `LICENSE` — Detected license: GNU General Public License v3.0 (GPL-3.0)

### DMCA notice history

#### Owner mentioned in a DMCA notice (`DMCA-OWNER`) — 1 finding

> **Legal context:** 17 U.S.C. §512(c) notice-and-takedown process, as applied by GitHub's DMCA Takedown Policy.

[About this rule](../../docs/methodology.md#dmca-owner)

- Mentioned in GitHub DMCA notice dated 2026-02-27: https://github.com/github/dmca/blob/master/2026/02/2026-02-27-hypixel-2.md

### Commonly protected file types

#### Executable or compiled binary (`ASSET-BINARY`) — 1 finding

> **Legal context:** 17 U.S.C. §106 gives copyright holders exclusive rights to reproduce and distribute their works; on GitHub these rights are usually enforced through §512(c) notices.

> **Common remediation:** If the binary is third-party or built from someone else's code, distribute it only as its license allows (or fetch it at build time) and document its source.

[About this rule](../../docs/methodology.md#asset-binary)

- `plugins/cal_exit.asi` — Executable or compiled binary (matched by file signature)

#### Font file (`ASSET-FONT`) — 8 findings

> **Legal context:** 17 U.S.C. §106 gives copyright holders exclusive rights to reproduce and distribute their works; on GitHub these rights are usually enforced through §512(c) notices.

> **Common remediation:** If the font is not openly licensed, replace it with an openly licensed font or remove it; otherwise keep its license file next to it.

[About this rule](../../docs/methodology.md#asset-font)

- `crates/larp-overlay/assets/Bold.ttf` — Font file (matched by extension) — an open font license file is present in the same folder
- `crates/larp-overlay/assets/Heading.ttf` — Font file (matched by extension) — an open font license file is present in the same folder
- `crates/larp-overlay/assets/ItalicBlack.ttf` — Font file (matched by extension) — an open font license file is present in the same folder
- `crates/larp-overlay/assets/ItalicBold.ttf` — Font file (matched by extension) — an open font license file is present in the same folder
- `crates/larp-overlay/assets/Regular.ttf` — Font file (matched by extension) — an open font license file is present in the same folder
- `crates/larp-overlay/assets/SemiBold.ttf` — Font file (matched by extension) — an open font license file is present in the same folder
- `launcher/src/fonts/archivo-italic-latin.woff2` — Font file (matched by extension) — an open font license file is present in the same folder
- `launcher/src/fonts/archivo-latin.woff2` — Font file (matched by extension) — an open font license file is present in the same folder

### Circumvention-related indicators

#### Circumvention-related term or key format (`CIRC-KEYWORD`) — 2 findings

> **Legal context:** 17 U.S.C. §1201(a)(2) and §1201(b)(1) concern offering or trafficking in technology primarily designed to circumvent technological protection measures. The periodic exemptions adopted under §1201(a)(1)(C) cover only the act of circumvention, not distributing such technology; a few narrow statutory provisions (for example §1201(f) on interoperability) treat specific cases differently.

> **Common remediation:** If the code or text is designed to bypass a technological protection measure, maintainers commonly remove it from the repository and from its git history.

[About this rule](../../docs/methodology.md#circ-keyword)

- `crates/larp-hle/src/native_actions.rs`:237 — Matched pattern "crack"
- `crates/larp-hle/src/native_actions.rs`:238 — Matched pattern "crack"

### Embedded third-party code

#### Copyright notice naming another holder (`VENDOR-COPYRIGHT`) — 314 findings

> **Legal context:** 17 U.S.C. §1202 protects the integrity of copyright management information, such as copyright notices, against removal or alteration.

> **Common remediation:** If the file came from another project, keep its original notice intact and include that project's license text.

[About this rule](../../docs/methodology.md#vendor-copyright)

- `.agents/skills/TSTACK-LICENSE.txt`:8 — Copyright notice naming a holder other than the repository owner
- `crates/larp-formats/src/texture.rs`:19 — Copyright notice naming a holder other than the repository owner
- `crates/larp-gpu/d3d12ma/D3D12MemAlloc.cpp`:2 — Copyright notice naming a holder other than the repository owner
- `crates/larp-gpu/d3d12ma/D3D12MemAlloc.h`:2 — Copyright notice naming a holder other than the repository owner
- `crates/larp-gpu/src/nis/NIS_Main.hlsl`:3 — Copyright notice naming a holder other than the repository owner
- `crates/larp-gpu/src/nis/NIS_Scaler.h`:3 — Copyright notice naming a holder other than the repository owner
- `crates/larp-overlay/assets/OFL.txt`:1 — Copyright notice naming a holder other than the repository owner
- `crates/larp-shader/src/emit/by_hash/wide_tiles.rs`:5 — Copyright notice naming a holder other than the repository owner
- `crates/larp-shader/src/gfx10/opcodes.rs`:4 — Copyright notice naming a holder other than the repository owner
- `launcher/src/fonts/OFL.txt`:1 — Copyright notice naming a holder other than the repository owner
- `third-party/libdeflate-1.27/common_defs.h`:4 — Copyright notice naming a holder other than the repository owner
- `third-party/libdeflate-1.27/lib/adler32.c`:4 — Copyright notice naming a holder other than the repository owner
- `third-party/libdeflate-1.27/lib/arm/adler32_impl.h`:4 — Copyright notice naming a holder other than the repository owner
- `third-party/libdeflate-1.27/lib/arm/cpu_features.c`:4 — Copyright notice naming a holder other than the repository owner
- `third-party/libdeflate-1.27/lib/arm/cpu_features.h`:4 — Copyright notice naming a holder other than the repository owner
- `third-party/libdeflate-1.27/lib/arm/crc32_impl.h`:4 — Copyright notice naming a holder other than the repository owner
- `third-party/libdeflate-1.27/lib/arm/crc32_pmull_helpers.h`:4 — Copyright notice naming a holder other than the repository owner
- `third-party/libdeflate-1.27/lib/arm/crc32_pmull_wide.h`:4 — Copyright notice naming a holder other than the repository owner
- `third-party/libdeflate-1.27/lib/arm/decompress_impl.h`:4 — Copyright notice naming a holder other than the repository owner
- `third-party/libdeflate-1.27/lib/arm/find_min_cost_path.h`:4 — Copyright notice naming a holder other than the repository owner
- `third-party/libdeflate-1.27/lib/arm/matchfinder_impl.h`:4 — Copyright notice naming a holder other than the repository owner
- `third-party/libdeflate-1.27/lib/bt_matchfinder.h`:4 — Copyright notice naming a holder other than the repository owner
- `third-party/libdeflate-1.27/lib/cpu_features_common.h`:4 — Copyright notice naming a holder other than the repository owner
- `third-party/libdeflate-1.27/lib/decompress_template.h`:4 — Copyright notice naming a holder other than the repository owner
- `third-party/libdeflate-1.27/lib/deflate_decompress.c`:4 — Copyright notice naming a holder other than the repository owner
- `third-party/libdeflate-1.27/lib/find_min_cost_path_template.h`:4 — Copyright notice naming a holder other than the repository owner
- `third-party/libdeflate-1.27/lib/hc_matchfinder.h`:4 — Copyright notice naming a holder other than the repository owner
- `third-party/libdeflate-1.27/lib/ht_matchfinder.h`:4 — Copyright notice naming a holder other than the repository owner
- `third-party/libdeflate-1.27/lib/riscv/matchfinder_impl.h`:4 — Copyright notice naming a holder other than the repository owner
- `third-party/libdeflate-1.27/lib/utils.c`:4 — Copyright notice naming a holder other than the repository owner
- `third-party/libdeflate-1.27/lib/x86/adler32_impl.h`:4 — Copyright notice naming a holder other than the repository owner
- `third-party/libdeflate-1.27/lib/x86/adler32_template.h`:4 — Copyright notice naming a holder other than the repository owner
- `third-party/libdeflate-1.27/lib/x86/cpu_features.c`:4 — Copyright notice naming a holder other than the repository owner
- `third-party/libdeflate-1.27/lib/x86/cpu_features.h`:4 — Copyright notice naming a holder other than the repository owner
- `third-party/libdeflate-1.27/lib/x86/crc32_impl.h`:4 — Copyright notice naming a holder other than the repository owner
- `third-party/libdeflate-1.27/lib/x86/crc32_pclmul_template.h`:4 — Copyright notice naming a holder other than the repository owner
- `third-party/libdeflate-1.27/lib/x86/decompress_impl.h`:4 — Copyright notice naming a holder other than the repository owner
- `third-party/libdeflate-1.27/lib/x86/find_min_cost_path.h`:4 — Copyright notice naming a holder other than the repository owner
- `third-party/libdeflate-1.27/lib/x86/matchfinder_impl.h`:4 — Copyright notice naming a holder other than the repository owner
- `third-party/libdeflate-1.27/lib/zlib_decompress.c`:4 — Copyright notice naming a holder other than the repository owner
- `third-party/opus-1.5.2/celt/_kiss_fft_guts.h`:1 — Copyright notice naming a holder other than the repository owner
- `third-party/opus-1.5.2/celt/arch.h`:1 — Copyright notice naming a holder other than the repository owner
- `third-party/opus-1.5.2/celt/arm/armcpu.h`:1 — Copyright notice naming a holder other than the repository owner
- `third-party/opus-1.5.2/celt/arm/fft_arm.h`:1 — Copyright notice naming a holder other than the repository owner
- `third-party/opus-1.5.2/celt/arm/fixed_arm64.h`:1 — Copyright notice naming a holder other than the repository owner
- `third-party/opus-1.5.2/celt/arm/fixed_armv4.h`:1 — Copyright notice naming a holder other than the repository owner
- `third-party/opus-1.5.2/celt/arm/fixed_armv5e.h`:1 — Copyright notice naming a holder other than the repository owner
- `third-party/opus-1.5.2/celt/arm/kiss_fft_armv4.h`:1 — Copyright notice naming a holder other than the repository owner
- `third-party/opus-1.5.2/celt/arm/kiss_fft_armv5e.h`:1 — Copyright notice naming a holder other than the repository owner
- `third-party/opus-1.5.2/celt/arm/mdct_arm.h`:1 — Copyright notice naming a holder other than the repository owner
- … and 264 more occurrences

#### License file in a subdirectory (`VENDOR-LICENSE`) — 6 findings

> **Legal context:** 17 U.S.C. §106 and the bundled code's own license, which usually requires keeping its license text; terms and conditions for use of a work are copyright management information under §1202(c)(6).

> **Common remediation:** If the bundled code's license requires attribution, keep this file with the code and mention it in the project's documentation.

[About this rule](../../docs/methodology.md#vendor-license)

- `crates/larp-gpu/d3d12ma/LICENSE.txt` — A license or notice file outside the repository root, which usually indicates bundled third-party code.
- `crates/larp-gpu/d3d12ma/NOTICES.txt` — A license or notice file outside the repository root, which usually indicates bundled third-party code.
- `crates/larp-gpu/src/nis/LICENSE.txt` — A license or notice file outside the repository root, which usually indicates bundled third-party code.
- `crates/larp-overlay/src/notice.rs` — A license or notice file outside the repository root, which usually indicates bundled third-party code.
- `third-party/libdeflate-1.27/COPYING` — A license or notice file outside the repository root, which usually indicates bundled third-party code.
- `third-party/opus-1.5.2/COPYING` — A license or notice file outside the repository root, which usually indicates bundled third-party code.

### Keyword matches

#### Keyword match (global list) (`KW-GLOBAL`) — 43 findings

> **Legal context:** No specific DMCA provision; such terms can accompany material distributed without the right holder's permission, which 17 U.S.C. §106 reserves to the holder.

> **Common remediation:** If the referenced material belongs to someone else, confirm that it is distributed with permission.

[About this rule](../../docs/methodology.md#kw-global)

- `.agents/skills/file-pr/SKILL.md`:27 — Matched keyword "proprietary"
- `CHANGELOG.md`:202 — Matched keyword "leaked"
- `CHANGELOG.md`:1000 — Matched keyword "leaked"
- `CHANGELOG.md`:1107 — Matched keyword "proprietary"
- `CONTRIBUTING.md`:7 — Matched keyword "proprietary"
- `LICENSE`:65 — Matched keyword "proprietary"
- `LICENSE`:670 — Matched keyword "proprietary"
- `LICENSE`:671 — Matched keyword "proprietary"
- `README.md`:11 — Matched keyword "proprietary"
- `apps/larp/src/subrender.rs`:272 — Matched keyword "leaked"
- `crates/larp-gpu/src/allocators.rs`:274 — Matched keyword "leaked"
- `crates/larp-gpu/src/descriptor/stage.rs`:4472 — Matched keyword "leaked"
- `crates/larp-gpu/src/descriptor/stage.rs`:4478 — Matched keyword "leaked"
- `crates/larp-gpu/src/framewarp/camera_tests.rs`:523 — Matched keyword "leaked"
- `crates/larp-gpu/src/framewarp/camera_tests.rs`:525 — Matched keyword "leaked"
- `crates/larp-gpu/src/host.rs`:8145 — Matched keyword "leaked"
- `crates/larp-gpu/src/host.rs`:8171 — Matched keyword "leaked"
- `crates/larp-gpu/src/host.rs`:8208 — Matched keyword "leaked"
- `crates/larp-gpu/src/host.rs`:8209 — Matched keyword "leaked"
- `crates/larp-gpu/src/host.rs`:8222 — Matched keyword "leaked"
- `crates/larp-gpu/src/host.rs`:8223 — Matched keyword "leaked"
- `crates/larp-gpu/src/host.rs`:8234 — Matched keyword "leaked"
- `crates/larp-gpu/src/host.rs`:8235 — Matched keyword "leaked"
- `crates/larp-gpu/src/host.rs`:8258 — Matched keyword "leaked"
- `crates/larp-gpu/src/host.rs`:8259 — Matched keyword "leaked"
- `crates/larp-gpu/src/host.rs`:8288 — Matched keyword "leaked"
- `crates/larp-gpu/src/host.rs`:8289 — Matched keyword "leaked"
- `crates/larp-gpu/src/host.rs`:8302 — Matched keyword "leaked"
- `crates/larp-gpu/src/list/thin.rs`:7164 — Matched keyword "leaked"
- `crates/larp-gpu/src/list/thin.rs`:7169 — Matched keyword "leaked"
- `crates/larp-gpu/src/list/thin.rs`:7259 — Matched keyword "leaked"
- `crates/larp-gpu/src/list/thin.rs`:7364 — Matched keyword "leaked"
- `crates/larp-gpu/src/list/thin.rs`:7380 — Matched keyword "leaked"
- `crates/larp-gpu/src/list/thin.rs`:7396 — Matched keyword "leaked"
- `crates/larp-gpu/src/list/thin.rs`:7901 — Matched keyword "leaked"
- `crates/larp-loader/src/thunks.rs`:37 — Matched keyword "leaked"
- `crates/larp-loader/src/thunks.rs`:126 — Matched keyword "leaked"
- `crates/larp-loader/src/tls.rs`:154 — Matched keyword "leaked"
- `crates/larp-loader/src/tls.rs`:162 — Matched keyword "leaked"
- `docs/superpowers/plans/2026-12-20-cal-on-vodka.md`:305 — Matched keyword "leaked"
- `launcher/src-tauri/src/platform/linux/desktop.rs`:30 — Matched keyword "proprietary"
- `linux/README.md`:80 — Matched keyword "proprietary"
- `site/index.html`:486 — Matched keyword "proprietary"

#### Keyword match (game and publisher names) (`KW-PORTWATCH`) — 35 findings

> **Legal context:** 17 U.S.C. §106 reserves reproduction, derivative works and distribution to the right holder; §512(c) is the notice-and-takedown process GitHub applies. Names themselves are trademark matters, outside the DMCA.

> **Common remediation:** If the referenced material belongs to someone else, confirm that it is distributed with permission.

[About this rule](../../docs/methodology.md#kw-portwatch)

- `CHANGELOG.md`:903 — Matched keyword "Rockstar"
- `CHANGELOG.md`:911 — Matched keyword "Rockstar"
- `README.md`:5 — Matched keyword "Grand Theft Auto"
- `apps/larp/src/first_person_fov.rs`:3 — Matched keyword "GTA6"
- `crates/larp-game/src/prompts/hook.rs`:1045 — Matched keyword "Rockstar"
- `crates/larp-hle/src/modules/kernel.rs`:541 — Matched keyword "GTA VI"
- `crates/larp-hle/src/mouselook.rs`:270 — Matched keyword "GTA VI"
- `crates/larp-hle/src/native_actions.rs`:330 — Matched keyword "Rockstar"
- `crates/larp-hle/src/vehicle.rs`:72 — Matched keyword "GTA VI"
- `crates/larp-hle/src/vehicle.rs`:489 — Matched keyword "GTA VI"
- `crates/larp-ultrawide/UPSTREAM-CHANGELOG.md`:66 — Matched keyword "GTA VI"
- `crates/larp-ultrawide/UPSTREAM-CHANGELOG.md`:81 — Matched keyword "GTA VI"
- `crates/larp-ultrawide/UPSTREAM-CHANGELOG.md`:106 — Matched keyword "GTA VI"
- `crates/larp-ultrawide/src/options.rs`:5 — Matched keyword "GTA VI"
- `crates/larp-ultrawide/src/patches.rs`:1 — Matched keyword "GTA VI"
- `launcher-rs/src/config.rs`:279 — Matched keyword "GTA6"
- `launcher-rs/src/ui.rs`:254 — Matched keyword "Grand Theft Auto"
- `launcher/src/controls.ts`:350 — Matched keyword "Vice City"
- `launcher/src/locales/ar.ts`:1653 — Matched keyword "Vice City"
- `launcher/src/locales/de.ts`:1653 — Matched keyword "Vice City"
- `launcher/src/locales/es.ts`:1653 — Matched keyword "Vice City"
- `launcher/src/locales/fr.ts`:1868 — Matched keyword "Vice City"
- `launcher/src/locales/it.ts`:1653 — Matched keyword "Vice City"
- `launcher/src/locales/ja.ts`:1587 — Matched keyword "Vice City"
- `launcher/src/locales/ko.ts`:1849 — Matched keyword "Vice City"
- `launcher/src/locales/pl.ts`:1653 — Matched keyword "Vice City"
- `launcher/src/locales/pt-BR.ts`:1653 — Matched keyword "Vice City"
- `launcher/src/locales/ru.ts`:1885 — Matched keyword "Vice City"
- `launcher/src/locales/tr.ts`:1653 — Matched keyword "Vice City"
- `launcher/src/locales/zh-CN.ts`:1835 — Matched keyword "Vice City"
- `launcher/src/locales/zh-TW.ts`:1866 — Matched keyword "Vice City"
- `launcher/src/pages/settings/copy.ts`:259 — Matched keyword "Vice City"
- `launcher/tests/home.test.mjs`:61 — Matched keyword "GTA6"
- `shaders/disabled/foliage_mesh_common.hlsli`:1 — Matched keyword "GTA 6"
- `site/index.html`:7 — Matched keyword "Grand Theft Auto"

---
Generated by [VIgil](../../README.md) — Verification & Integrity Guard for Intellectual Licensing. The history of this report is the git history of this file.
