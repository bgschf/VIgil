# ReTerryDavis/ReVIctory

Analyzed commit: `347f058` (2026-12-08) · Branch: `main` · Detected license: GNU General Public License v3.0 (GPL-3.0)

> Notice: automated static analysis. This report describes signals that were found; it is not a judgment about legality and not legal advice. Legal references are general context about U.S. law, not an assessment of this repository.
> Methodology: [docs/methodology.md](../../docs/methodology.md)

## Summary

| Category | Status |
|---|---|
| Project license | Nothing found |
| DMCA notice history | Nothing found |
| Commonly protected file types | 17 findings |
| Circumvention-related indicators | Nothing found |
| Embedded third-party code | 3 findings |
| Keyword matches | 55 findings |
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

#### Executable or compiled binary (`ASSET-BINARY`) — 14 findings

> **Legal context:** 17 U.S.C. §106 gives copyright holders exclusive rights to reproduce and distribute their works; on GitHub these rights are usually enforced through §512(c) notices.

> **Common remediation:** If the binary is third-party or built from someone else's code, distribute it only as its license allows (or fetch it at build time) and document its source.

[About this rule](../../docs/methodology.md#asset-binary)

- `bin/fidelityfx-2.4.0/amd_fidelityfx_framegeneration_dx12.dll` — Executable or compiled binary (matched by extension)
- `bin/fidelityfx-2.4.0/amd_fidelityfx_loader_dx12.dll` — Executable or compiled binary (matched by extension)
- `bin/fidelityfx-2.4.0/amd_fidelityfx_upscaler_dx12.dll` — Executable or compiled binary (matched by extension)
- `bin/streamline/nvngx_dlss.dll` — Executable or compiled binary (matched by extension)
- `bin/streamline/nvngx_dlssd.dll` — Executable or compiled binary (matched by extension)
- `bin/streamline/nvngx_dlssg.dll` — Executable or compiled binary (matched by extension)
- `bin/streamline/sl.common.dll` — Executable or compiled binary (matched by extension)
- `bin/streamline/sl.dlss.dll` — Executable or compiled binary (matched by extension)
- `bin/streamline/sl.dlss_d.dll` — Executable or compiled binary (matched by extension)
- `bin/streamline/sl.dlss_g.dll` — Executable or compiled binary (matched by extension)
- `bin/streamline/sl.interposer.dll` — Executable or compiled binary (matched by extension)
- `bin/streamline/sl.nis.dll` — Executable or compiled binary (matched by extension)
- `bin/streamline/sl.pcl.dll` — Executable or compiled binary (matched by extension)
- `bin/streamline/sl.reflex.dll` — Executable or compiled binary (matched by extension)

#### Audio or video file (`ASSET-MEDIA`) — 3 findings

> **Legal context:** 17 U.S.C. §106 gives copyright holders exclusive rights to reproduce and distribute their works; on GitHub these rights are usually enforced through §512(c) notices.

> **Common remediation:** If the file is not original or openly licensed, remove it from the repository and from its git history; otherwise document its source and license next to it.

[About this rule](../../docs/methodology.md#asset-media)

- `crates/victory-gpu/assets/achieve-ps5.wav` — Audio or video file (matched by extension)
- `crates/victory-gpu/assets/achieve-steam.wav` — Audio or video file (matched by extension)
- `crates/victory-gpu/assets/achieve-xbox.wav` — Audio or video file (matched by extension)

### Embedded third-party code

#### Copyright notice naming another holder (`VENDOR-COPYRIGHT`) — 2 findings

> **Legal context:** 17 U.S.C. §1202 protects the integrity of copyright management information, such as copyright notices, against removal or alteration.

> **Common remediation:** If the file came from another project, keep its original notice intact and include that project's license text.

[About this rule](../../docs/methodology.md#vendor-copyright)

- `crates/victory-formats/src/texture.rs`:19 — Copyright notice naming a holder other than the repository owner
- `crates/victory-shader/src/gfx10/opcodes.rs`:4 — Copyright notice naming a holder other than the repository owner

#### License file in a subdirectory (`VENDOR-LICENSE`) — 1 finding

> **Legal context:** 17 U.S.C. §106 and the bundled code's own license, which usually requires keeping its license text; terms and conditions for use of a work are copyright management information under §1202(c)(6).

> **Common remediation:** If the bundled code's license requires attribution, keep this file with the code and mention it in the project's documentation.

[About this rule](../../docs/methodology.md#vendor-license)

- `bin/fidelityfx-2.4.0/LICENSE.txt` — A license or notice file outside the repository root, which usually indicates bundled third-party code.

### Keyword matches

#### Keyword match (global list) (`KW-GLOBAL`) — 17 findings

> **Legal context:** No specific DMCA provision; such terms can accompany material distributed without the right holder's permission, which 17 U.S.C. §106 reserves to the holder.

> **Common remediation:** If the referenced material belongs to someone else, confirm that it is distributed with permission.

[About this rule](../../docs/methodology.md#kw-global)

- `.gitignore`:2 — Matched keyword "proprietary"
- `LICENSE`:65 — Matched keyword "proprietary"
- `LICENSE`:670 — Matched keyword "proprietary"
- `LICENSE`:671 — Matched keyword "proprietary"
- `README.md`:6 — Matched keyword "proprietary"
- `README.md`:691 — Matched keyword "proprietary"
- `README.md`:696 — Matched keyword "proprietary"
- `apps/victory/src/phone_yt/icon.rs`:32 — Matched keyword "leaked"
- `crates/victory-gpu/src/overlay/ui.rs`:8571 — Matched keyword "leaked"
- `crates/victory-gpu/src/port_descriptors.rs`:169 — Matched keyword "leaked"
- `crates/victory-gpu/src/port_descriptors.rs`:566 — Matched keyword "leaked"
- `crates/victory-loader/src/thunks.rs`:37 — Matched keyword "leaked"
- `crates/victory-loader/src/thunks.rs`:134 — Matched keyword "leaked"
- `crates/victory-loader/src/tls.rs`:197 — Matched keyword "leaked"
- `crates/victory-recomp/src/tables.rs`:136 — Matched keyword "leaked"
- `crates/victory-recomp/src/tables.rs`:146 — Matched keyword "leaked"
- `crates/victory-recomp/src/tables.rs`:147 — Matched keyword "leaked"

#### Keyword match (supply-your-own-copy instructions) (`KW-OWNCOPY`) — 1 finding

> **Legal context:** 17 U.S.C. §106 (reproduction and distribution of the game files) and §512(c) notice-and-takedown, as applied by GitHub's DMCA Takedown Policy.

> **Common remediation:** If the project only works with one specific copyrighted game build, documenting where its files come from is commonly reviewed together with the rest of the README.

[About this rule](../../docs/methodology.md#kw-owncopy)

- `victory.example.toml`:7 — Matched keyword "your own dump"

#### Keyword match (game and publisher names) (`KW-PORTWATCH`) — 37 findings

> **Legal context:** 17 U.S.C. §106 reserves reproduction, derivative works and distribution to the right holder; §512(c) is the notice-and-takedown process GitHub applies. Names themselves are trademark matters, outside the DMCA.

> **Common remediation:** If the referenced material belongs to someone else, confirm that it is distributed with permission.

[About this rule](../../docs/methodology.md#kw-portwatch)

- `apps/victory/src/boot_screen.rs`:1 — Matched keyword "GTA VI"
- `apps/victory/src/phone_yt/hooks.rs`:1 — Matched keyword "GTA VI"
- `apps/victory/src/phone_yt/icon.rs`:1 — Matched keyword "GTA VI"
- `apps/victory/src/phone_yt/icon.rs`:88 — Matched keyword "GTA VI"
- `apps/victory/src/phone_yt/icon.rs`:128 — Matched keyword "GTA VI"
- `apps/victory/src/phone_yt/mod.rs`:3 — Matched keyword "GTA VI"
- `apps/victory/src/phone_yt/webview.rs`:109 — Matched keyword "GTA VI"
- `crates/victory-gpu/src/compose.rs`:3 — Matched keyword "Grand Theft Auto"
- `crates/victory-gpu/src/overlay/modmenu.rs`:403 — Matched keyword "Rockstar"
- `crates/victory-gpu/src/overlay/modmenu.rs`:771 — Matched keyword "Rockstar"
- `crates/victory-gpu/src/overlay/modmenu.rs`:1085 — Matched keyword "Rockstar"
- `crates/victory-gpu/src/overlay/picker.rs`:3 — Matched keyword "GTA VI"
- `crates/victory-gpu/src/overlay/ui.rs`:999 — Matched keyword "Vice City"
- `crates/victory-gpu/src/overlay/ui.rs`:1916 — Matched keyword "GTA VI"
- `crates/victory-gpu/src/overlay/ui.rs`:4320 — Matched keyword "Rockstar"
- `crates/victory-gpu/src/overlay/ui.rs`:4353 — Matched keyword "Rockstar"
- `crates/victory-gpu/src/overlay/ui.rs`:4362 — Matched keyword "Rockstar"
- `crates/victory-gpu/src/watch.rs`:2805 — Matched keyword "Grand Theft Auto"
- `crates/victory-hle/src/modules/apu.rs`:19 — Matched keyword "GTA6"
- `crates/victory-hle/src/modules/files.rs`:88 — Matched keyword "GTA6"
- `crates/victory-hle/src/modules/lifecycle.rs`:1167 — Matched keyword "Grand Theft Auto"
- `crates/victory-hle/src/modules/xmem.rs`:306 — Matched keyword "Grand Theft Auto"
- `crates/victory-hle/src/modules/xmem.rs`:312 — Matched keyword "Grand Theft Auto"
- `crates/victory-hle/src/modules/xmem.rs`:353 — Matched keyword "Grand Theft Auto"
- `crates/victory-hle/src/modules/xmem.rs`:1689 — Matched keyword "Grand Theft Auto"
- `crates/victory-hle/src/modules/xmem.rs`:1703 — Matched keyword "Grand Theft Auto"
- `crates/victory-hle/src/modules/xmem/soft.rs`:31 — Matched keyword "Grand Theft Auto"
- `crates/victory-hle/src/profiles.rs`:30 — Matched keyword "GTA VI"
- `crates/victory-loader/src/detail.rs`:34 — Matched keyword "GTA6"
- `crates/victory-loader/src/frame_rate.rs`:2 — Matched keyword "Grand Theft Auto"
- `crates/victory-loader/src/graphics_menu.rs`:3 — Matched keyword "Rockstar"
- `crates/victory-loader/src/graphics_menu.rs`:33 — Matched keyword "Rockstar"
- `crates/victory-loader/src/graphics_menu.rs`:114 — Matched keyword "Rockstar"
- `crates/victory-loader/src/graphics_menu.rs`:505 — Matched keyword "Rockstar"
- `scripts/ab.ps1`:30 — Matched keyword "GTAVI"
- `scripts/pgo.ps1`:72 — Matched keyword "GTAVI"
- `scripts/pgo.ps1`:76 — Matched keyword "GTAVI"

---
Generated by [VIgil](../../README.md) — Verification & Integrity Guard for Intellectual Licensing. The history of this report is the git history of this file.
