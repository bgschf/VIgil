# ethan00013/keylime

Analyzed commit: `40215ae` (2026-11-29) · Branch: `main` · Detected license: GNU General Public License v3.0 (GPL-3.0)

> Notice: automated static analysis. This report describes signals that were found; it is not a judgment about legality and not legal advice. Legal references are general context about U.S. law, not an assessment of this repository.
> Methodology: [docs/methodology.md](../../docs/methodology.md)

## Summary

| Category | Status |
|---|---|
| Project license | Nothing found |
| DMCA notice history | Nothing found |
| Commonly protected file types | Nothing found |
| Circumvention-related indicators | 2 findings |
| Embedded third-party code | 465 findings |
| Keyword matches | 29 findings |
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

#### Circumvention-related term or key format (`CIRC-KEYWORD`) — 2 findings

> **Legal context:** 17 U.S.C. §1201(a)(2) and §1201(b)(1) concern offering or trafficking in technology primarily designed to circumvent technological protection measures. The periodic exemptions adopted under §1201(a)(1)(C) cover only the act of circumvention, not distributing such technology; a few narrow statutory provisions (for example §1201(f) on interoperability) treat specific cases differently.

> **Common remediation:** If the code or text is designed to bypass a technological protection measure, maintainers commonly remove it from the repository and from its git history.

[About this rule](../../docs/methodology.md#circ-keyword)

- `third_party/miniz/miniz.c`:4732 — Matched pattern "crack"
- `third_party/miniz/miniz.c`:7010 — Matched pattern "crack"

### Embedded third-party code

#### Copyright notice naming another holder (`VENDOR-COPYRIGHT`) — 462 findings

> **Legal context:** 17 U.S.C. §1202 protects the integrity of copyright management information, such as copyright notices, against removal or alteration.

> **Common remediation:** If the file came from another project, keep its original notice intact and include that project's license text.

[About this rule](../../docs/methodology.md#vendor-copyright)

- `third_party/addrlib/inc/addrinterface.h`:4 — Copyright notice naming a holder other than the repository owner
- `third_party/addrlib/inc/addrtypes.h`:4 — Copyright notice naming a holder other than the repository owner
- `third_party/addrlib/src/addrinterface.cpp`:4 — Copyright notice naming a holder other than the repository owner
- `third_party/addrlib/src/amdgpu_asic_addr.h`:4 — Copyright notice naming a holder other than the repository owner
- `third_party/addrlib/src/chip/gfx10/gfx10_gb_reg.h`:4 — Copyright notice naming a holder other than the repository owner
- `third_party/addrlib/src/chip/gfx11/gfx11_gb_reg.h`:4 — Copyright notice naming a holder other than the repository owner
- `third_party/addrlib/src/chip/gfx12/gfx12_gb_reg.h`:4 — Copyright notice naming a holder other than the repository owner
- `third_party/addrlib/src/chip/gfx9/gfx9_gb_reg.h`:4 — Copyright notice naming a holder other than the repository owner
- `third_party/addrlib/src/chip/r800/si_gb_reg.h`:4 — Copyright notice naming a holder other than the repository owner
- `third_party/addrlib/src/core/addrcommon.h`:4 — Copyright notice naming a holder other than the repository owner
- `third_party/addrlib/src/core/addrelemlib.cpp`:4 — Copyright notice naming a holder other than the repository owner
- `third_party/addrlib/src/core/addrelemlib.h`:4 — Copyright notice naming a holder other than the repository owner
- `third_party/addrlib/src/core/addrlib.cpp`:4 — Copyright notice naming a holder other than the repository owner
- `third_party/addrlib/src/core/addrlib.h`:4 — Copyright notice naming a holder other than the repository owner
- `third_party/addrlib/src/core/addrlib1.cpp`:4 — Copyright notice naming a holder other than the repository owner
- `third_party/addrlib/src/core/addrlib1.h`:4 — Copyright notice naming a holder other than the repository owner
- `third_party/addrlib/src/core/addrlib2.cpp`:4 — Copyright notice naming a holder other than the repository owner
- `third_party/addrlib/src/core/addrlib2.h`:4 — Copyright notice naming a holder other than the repository owner
- `third_party/addrlib/src/core/addrlib3.cpp`:4 — Copyright notice naming a holder other than the repository owner
- `third_party/addrlib/src/core/addrlib3.h`:4 — Copyright notice naming a holder other than the repository owner
- `third_party/addrlib/src/core/addrobject.cpp`:4 — Copyright notice naming a holder other than the repository owner
- `third_party/addrlib/src/core/addrobject.h`:4 — Copyright notice naming a holder other than the repository owner
- `third_party/addrlib/src/core/addrswizzler.cpp`:5 — Copyright notice naming a holder other than the repository owner
- `third_party/addrlib/src/core/addrswizzler.h`:4 — Copyright notice naming a holder other than the repository owner
- `third_party/addrlib/src/core/coord.cpp`:5 — Copyright notice naming a holder other than the repository owner
- `third_party/addrlib/src/core/coord.h`:4 — Copyright notice naming a holder other than the repository owner
- `third_party/addrlib/src/gfx10/gfx10SwizzlePattern.h`:4 — Copyright notice naming a holder other than the repository owner
- `third_party/addrlib/src/gfx10/gfx10addrlib.cpp`:4 — Copyright notice naming a holder other than the repository owner
- `third_party/addrlib/src/gfx10/gfx10addrlib.h`:4 — Copyright notice naming a holder other than the repository owner
- `third_party/addrlib/src/gfx11/gfx11SwizzlePattern.h`:4 — Copyright notice naming a holder other than the repository owner
- `third_party/addrlib/src/gfx11/gfx11addrlib.cpp`:4 — Copyright notice naming a holder other than the repository owner
- `third_party/addrlib/src/gfx11/gfx11addrlib.h`:4 — Copyright notice naming a holder other than the repository owner
- `third_party/addrlib/src/gfx12/gfx12SwizzlePattern.h`:4 — Copyright notice naming a holder other than the repository owner
- `third_party/addrlib/src/gfx12/gfx12addrlib.cpp`:4 — Copyright notice naming a holder other than the repository owner
- `third_party/addrlib/src/gfx12/gfx12addrlib.h`:4 — Copyright notice naming a holder other than the repository owner
- `third_party/addrlib/src/gfx9/gfx9addrlib.cpp`:4 — Copyright notice naming a holder other than the repository owner
- `third_party/addrlib/src/gfx9/gfx9addrlib.h`:4 — Copyright notice naming a holder other than the repository owner
- `third_party/addrlib/src/r800/ciaddrlib.cpp`:4 — Copyright notice naming a holder other than the repository owner
- `third_party/addrlib/src/r800/ciaddrlib.h`:4 — Copyright notice naming a holder other than the repository owner
- `third_party/addrlib/src/r800/egbaddrlib.cpp`:4 — Copyright notice naming a holder other than the repository owner
- `third_party/addrlib/src/r800/egbaddrlib.h`:4 — Copyright notice naming a holder other than the repository owner
- `third_party/addrlib/src/r800/siaddrlib.cpp`:4 — Copyright notice naming a holder other than the repository owner
- `third_party/addrlib/src/r800/siaddrlib.h`:4 — Copyright notice naming a holder other than the repository owner
- `third_party/miniz/miniz.c`:4 — Copyright notice naming a holder other than the repository owner
- `third_party/opus/INSTALL`:4 — Copyright notice naming a holder other than the repository owner
- `third_party/opus/Makefile.in`:4 — Copyright notice naming a holder other than the repository owner
- `third_party/opus/aclocal.m4`:3 — Copyright notice naming a holder other than the repository owner
- `third_party/opus/celt/_kiss_fft_guts.h`:1 — Copyright notice naming a holder other than the repository owner
- `third_party/opus/celt/arch.h`:1 — Copyright notice naming a holder other than the repository owner
- `third_party/opus/celt/arm/arm2gnu.pl`:2 — Copyright notice naming a holder other than the repository owner
- … and 412 more occurrences

#### License file in a subdirectory (`VENDOR-LICENSE`) — 3 findings

> **Legal context:** 17 U.S.C. §106 and the bundled code's own license, which usually requires keeping its license text; terms and conditions for use of a work are copyright management information under §1202(c)(6).

> **Common remediation:** If the bundled code's license requires attribution, keep this file with the code and mention it in the project's documentation.

[About this rule](../../docs/methodology.md#vendor-license)

- `third_party/miniz/LICENSE` — A license or notice file outside the repository root, which usually indicates bundled third-party code.
- `third_party/opus/COPYING` — A license or notice file outside the repository root, which usually indicates bundled third-party code.
- `third_party/vulkan/LICENSE.md` — A license or notice file outside the repository root, which usually indicates bundled third-party code.

### Keyword matches

#### Keyword match (global list) (`KW-GLOBAL`) — 4 findings

> **Legal context:** No specific DMCA provision; such terms can accompany material distributed without the right holder's permission, which 17 U.S.C. §106 reserves to the holder.

> **Common remediation:** If the referenced material belongs to someone else, confirm that it is distributed with permission.

[About this rule](../../docs/methodology.md#kw-global)

- `LICENSE`:65 — Matched keyword "proprietary"
- `LICENSE`:670 — Matched keyword "proprietary"
- `LICENSE`:671 — Matched keyword "proprietary"
- `third_party/opus/README`:138 — Matched keyword "proprietary"

#### Keyword match (game and publisher names) (`KW-PORTWATCH`) — 25 findings

> **Legal context:** 17 U.S.C. §106 reserves reproduction, derivative works and distribution to the right holder; §512(c) is the notice-and-takedown process GitHub applies. Names themselves are trademark matters, outside the DMCA.

> **Common remediation:** If the referenced material belongs to someone else, confirm that it is distributed with permission.

[About this rule](../../docs/methodology.md#kw-portwatch)

- Matched keyword "GTA VI" in 3 of the last 72 commit messages (latest f426c79)
- Matched keyword "Rockstar" in 1 of the last 72 commit messages (latest 3ac052a)
- `README.md`:9 — Matched keyword "GTA VI"
- `README.md`:281 — Matched keyword "GTA VI"
- `README.md`:288 — Matched keyword "GTA VI"
- `README.md`:289 — Matched keyword "GTA VI"
- `README.md`:290 — Matched keyword "GTA VI"
- `README.md`:291 — Matched keyword "GTA VI"
- `README.md`:343 — Matched keyword "Rockstar"
- `README.md`:343 — Matched keyword "Take-Two"
- `docs/HANDOFF.md`:3 — Matched keyword "GTA VI"
- `docs/HANDOFF.md`:10 — Matched keyword "GTA6"
- `docs/HANDOFF.md`:87 — Matched keyword "GTA6"
- `docs/translator.md`:3 — Matched keyword "GTA VI"
- `src/gpu/exec/pipelines.inc`:52 — Matched keyword "GTA VI"
- `src/gpu/present.cpp`:103 — Matched keyword "GTA VI"
- `src/gpu/queue.cpp`:111 — Matched keyword "GTA VI"
- `tools/bringup.sh`:7 — Matched keyword "GTA6"
- `tools/build-shader-cache.ps1`:4 — Matched keyword "GTA6"
- `tools/build-shader-cache.ps1`:6 — Matched keyword "GTA6"
- `tools/play.ps1`:1 — Matched keyword "GTA VI"
- `tools/play.ps1`:5 — Matched keyword "GTA6"
- `tools/play.ps1`:25 — Matched keyword "GTA VI"
- `tools/saves.ps1`:1 — Matched keyword "GTA VI"
- `tools/saves.ps1`:32 — Matched keyword "GTA VI"

---
Generated by [VIgil](../../README.md) — Verification & Integrity Guard for Intellectual Licensing. The history of this report is the git history of this file.
