# ReTerryDavis/ReVIctory

Analyzed commit: `ea1c570` (2026-12-03) · Branch: `main` · Detected license: GNU General Public License v3.0 (GPL-3.0)

> Notice: automated static analysis. This report describes signals that were found; it is not a judgment about legality and not legal advice. Legal references are general context about U.S. law, not an assessment of this repository.
> Methodology: [docs/methodology.md](../../docs/methodology.md)

## Summary

| Category | Status |
|---|---|
| Project license | Nothing found |
| DMCA notice history | Nothing found |
| Commonly protected file types | 14 findings |
| Circumvention-related indicators | Nothing found |
| Embedded third-party code | 3 findings |
| Keyword matches | 94 findings |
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

#### Keyword match (global list) (`KW-GLOBAL`) — 13 findings

> **Legal context:** No specific DMCA provision; such terms can accompany material distributed without the right holder's permission, which 17 U.S.C. §106 reserves to the holder.

> **Common remediation:** If the referenced material belongs to someone else, confirm that it is distributed with permission.

[About this rule](../../docs/methodology.md#kw-global)

- `.gitignore`:2 — Matched keyword "proprietary"
- `LICENSE`:65 — Matched keyword "proprietary"
- `LICENSE`:670 — Matched keyword "proprietary"
- `LICENSE`:671 — Matched keyword "proprietary"
- `crates/victory-gpu/src/port_descriptors.rs`:169 — Matched keyword "leaked"
- `crates/victory-gpu/src/port_descriptors.rs`:566 — Matched keyword "leaked"
- `crates/victory-loader/src/thunks.rs`:37 — Matched keyword "leaked"
- `crates/victory-loader/src/thunks.rs`:134 — Matched keyword "leaked"
- `crates/victory-loader/src/tls.rs`:197 — Matched keyword "leaked"
- `crates/victory-recomp/src/tables.rs`:136 — Matched keyword "leaked"
- `crates/victory-recomp/src/tables.rs`:146 — Matched keyword "leaked"
- `crates/victory-recomp/src/tables.rs`:147 — Matched keyword "leaked"
- `docs/asset-policy.md`:5 — Matched keyword "proprietary"

#### Keyword match (supply-your-own-copy instructions) (`KW-OWNCOPY`) — 2 findings

> **Legal context:** 17 U.S.C. §106 (reproduction and distribution of the game files) and §512(c) notice-and-takedown, as applied by GitHub's DMCA Takedown Policy.

> **Common remediation:** If the project only works with one specific copyrighted game build, documenting where its files come from is commonly reviewed together with the rest of the README.

[About this rule](../../docs/methodology.md#kw-owncopy)

- `README.md`:102 — Matched keyword "your own dump"
- `victory.example.toml`:7 — Matched keyword "your own dump"

#### Keyword match (game and publisher names) (`KW-PORTWATCH`) — 79 findings

> **Legal context:** 17 U.S.C. §106 reserves reproduction, derivative works and distribution to the right holder; §512(c) is the notice-and-takedown process GitHub applies. Names themselves are trademark matters, outside the DMCA.

> **Common remediation:** If the referenced material belongs to someone else, confirm that it is distributed with permission.

[About this rule](../../docs/methodology.md#kw-portwatch)

- Matched keyword "GTA 6" in 1 of the last 100 commit messages (latest 631b2ed)
- Matched keyword "GTA VI" in 1 of the last 100 commit messages (latest 9a70c8c)
- Matched keyword "Vice City" in 2 of the last 100 commit messages (latest 631b2ed)
- `README.md`:145 — Matched keyword "GTA6"
- `apps/victory/src/launcher/pagefile.rs`:3 — Matched keyword "GTA VI"
- `apps/victory/src/launcher/pagefile.rs`:378 — Matched keyword "GTA VI"
- `apps/victory/src/launcher/pagefile.rs`:412 — Matched keyword "GTA VI"
- `apps/victory/src/launcher/window.rs`:2 — Matched keyword "GTA VI"
- `apps/victory/src/launcher/window.rs`:3 — Matched keyword "Vice City"
- `apps/victory/src/launcher/window.rs`:4 — Matched keyword "GTA VI"
- `apps/victory/src/launcher/window.rs`:56 — Matched keyword "GTA VI"
- `apps/victory/src/launcher/window.rs`:56 — Matched keyword "Vice City"
- `apps/victory/src/launcher/window.rs`:60 — Matched keyword "GTA VI"
- `apps/victory/src/launcher/window.rs`:172 — Matched keyword "GTA VI"
- `apps/victory/src/launcher/window.rs`:174 — Matched keyword "GTA VI"
- `apps/victory/src/launcher/window.rs`:294 — Matched keyword "GTA VI"
- `apps/victory/src/launcher/window.rs`:659 — Matched keyword "GTA VI"
- `apps/victory/src/launcher/window.rs`:720 — Matched keyword "GTA VI"
- `apps/victory/src/launcher/window.rs`:828 — Matched keyword "GTA VI"
- `apps/victory/src/launcher/window.rs`:884 — Matched keyword "GTA VI"
- `apps/victory/src/launcher/window.rs`:884 — Matched keyword "Vice City"
- `apps/victory/src/launcher/window.rs`:953 — Matched keyword "GTA VI"
- `apps/victory/src/launcher/window.rs`:964 — Matched keyword "GTA VI"
- `apps/victory/src/launcher/window.rs`:1109 — Matched keyword "GTA VI"
- `apps/victory/src/launcher/window.rs`:1220 — Matched keyword "GTA VI"
- `apps/victory/src/launcher/window.rs`:1269 — Matched keyword "GTA VI"
- `apps/victory/src/launcher/window.rs`:1483 — Matched keyword "Vice City"
- `apps/victory/src/launcher/window.rs`:2329 — Matched keyword "GTA6"
- `apps/victory/src/run.rs`:236 — Matched keyword "Grand Theft Auto"
- `apps/victory/src/run.rs`:612 — Matched keyword "Grand Theft Auto"
- `crates/victory-gpu/src/compose.rs`:3 — Matched keyword "Grand Theft Auto"
- `crates/victory-gpu/src/overlay/ui.rs`:47 — Matched keyword "GTA VI"
- `crates/victory-gpu/src/overlay/ui.rs`:47 — Matched keyword "Vice City"
- `crates/victory-gpu/src/overlay/ui.rs`:430 — Matched keyword "Vice City"
- `crates/victory-gpu/src/overlay/ui.rs`:515 — Matched keyword "GTA VI"
- `crates/victory-gpu/src/overlay/ui.rs`:530 — Matched keyword "GTA VI"
- `crates/victory-gpu/src/overlay/ui.rs`:571 — Matched keyword "GTA VI"
- `crates/victory-gpu/src/overlay/ui.rs`:579 — Matched keyword "GTA VI"
- `crates/victory-gpu/src/overlay/ui.rs`:592 — Matched keyword "GTA VI"
- `crates/victory-gpu/src/overlay/ui.rs`:593 — Matched keyword "GTA VI"
- `crates/victory-gpu/src/overlay/ui.rs`:670 — Matched keyword "GTA VI"
- `crates/victory-gpu/src/overlay/ui.rs`:709 — Matched keyword "GTA VI"
- `crates/victory-gpu/src/overlay/ui.rs`:710 — Matched keyword "GTA VI"
- `crates/victory-gpu/src/overlay/ui.rs`:737 — Matched keyword "GTA VI"
- `crates/victory-gpu/src/overlay/ui.rs`:744 — Matched keyword "GTA VI"
- `crates/victory-gpu/src/overlay/ui.rs`:803 — Matched keyword "GTA VI"
- `crates/victory-gpu/src/overlay/ui.rs`:854 — Matched keyword "GTA VI"
- `crates/victory-gpu/src/overlay/ui.rs`:1319 — Matched keyword "GTA VI"
- `crates/victory-gpu/src/overlay/ui.rs`:1395 — Matched keyword "GTA VI"
- `crates/victory-gpu/src/overlay/ui.rs`:1446 — Matched keyword "GTA VI"
- … and 29 more occurrences

---
Generated by [VIgil](../../README.md) — Verification & Integrity Guard for Intellectual Licensing. The history of this report is the git history of this file.
