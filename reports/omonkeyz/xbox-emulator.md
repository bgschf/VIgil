# omonkeyz/xbox-emulator

Analyzed commit: `a618736` (2026-11-25) · Branch: `main` · Detected license: GNU General Public License v3.0 (GPL-3.0)

> Notice: automated static analysis. This report describes signals that were found; it is not a judgment about legality and not legal advice. Legal references are general context about U.S. law, not an assessment of this repository.
> Methodology: [docs/methodology.md](../../docs/methodology.md)

## Summary

| Category | Status |
|---|---|
| Project license | Nothing found |
| DMCA notice history | Nothing found |
| Commonly protected file types | Nothing found |
| Circumvention-related indicators | 1 finding |
| Embedded third-party code | 10 findings |
| Keyword matches | 32 findings |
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

#### Circumvention-related term or key format (`CIRC-KEYWORD`) — 1 finding

> **Legal context:** 17 U.S.C. §1201(a)(2) and §1201(b)(1) concern offering or trafficking in technology primarily designed to circumvent technological protection measures. The periodic exemptions adopted under §1201(a)(1)(C) cover only the act of circumvention, not distributing such technology; a few narrow statutory provisions (for example §1201(f) on interoperability) treat specific cases differently.

> **Common remediation:** If the code or text is designed to bypass a technological protection measure, maintainers commonly remove it from the repository and from its git history.

[About this rule](../../docs/methodology.md#circ-keyword)

- `crates/compat/advapi32legacy/src/passwordless.rs`:18 — Matched pattern "aacs-key-assignment"

### Embedded third-party code

#### Copyright notice naming another holder (`VENDOR-COPYRIGHT`) — 1 finding

> **Legal context:** 17 U.S.C. §1202 protects the integrity of copyright management information, such as copyright notices, against removal or alteration.

> **Common remediation:** If the file came from another project, keep its original notice intact and include that project's license text.

[About this rule](../../docs/methodology.md#vendor-copyright)

- `crates/tombox-xshader/tests/isa_table/gfx1013.txt`:29 — Copyright notice naming a holder other than the repository owner

#### License file in a subdirectory (`VENDOR-LICENSE`) — 9 findings

> **Legal context:** 17 U.S.C. §106 and the bundled code's own license, which usually requires keeping its license text; terms and conditions for use of a work are copyright management information under §1202(c)(6).

> **Common remediation:** If the bundled code's license requires attribution, keep this file with the code and mention it in the project's documentation.

[About this rule](../../docs/methodology.md#vendor-license)

- `THIRD_PARTY/LICENSE-TuxBox-APACHE-2.0.txt` — A license or notice file outside the repository root, which usually indicates bundled third-party code.
- `crates/compat/opus/COPYING` — A license or notice file outside the repository root, which usually indicates bundled third-party code.
- `crates/compat/opus/NOTICE` — A license or notice file outside the repository root, which usually indicates bundled third-party code.
- `crates/compat/xcrdapi/src/bcpack/LICENSE-bcpack-rs-APACHE.txt` — A license or notice file outside the repository root, which usually indicates bundled third-party code.
- `crates/compat/xcrdapi/src/bcpack/LICENSE-bcpack-rs-MIT.txt` — A license or notice file outside the repository root, which usually indicates bundled third-party code.
- `crates/compat/xcrdapi/src/bcpack/LICENSE-silicon-rans-MIT.txt` — A license or notice file outside the repository root, which usually indicates bundled third-party code.
- `crates/compat/xma/COPYING.LGPLv2.1` — A license or notice file outside the repository root, which usually indicates bundled third-party code.
- `crates/compat/xma/NOTICE` — A license or notice file outside the repository root, which usually indicates bundled third-party code.
- `crates/tombox-xshader/src/trans32/LICENSE-rocjitsu.txt` — A license or notice file outside the repository root, which usually indicates bundled third-party code.

### Keyword matches

#### Keyword match (global list) (`KW-GLOBAL`) — 27 findings

> **Legal context:** No specific DMCA provision; such terms can accompany material distributed without the right holder's permission, which 17 U.S.C. §106 reserves to the holder.

> **Common remediation:** If the referenced material belongs to someone else, confirm that it is distributed with permission.

[About this rule](../../docs/methodology.md#kw-global)

- `LICENSE`:65 — Matched keyword "proprietary"
- `LICENSE`:670 — Matched keyword "proprietary"
- `LICENSE`:671 — Matched keyword "proprietary"
- `crates/compat/d3d12_xs/src/blend_probe.rs`:262 — Matched keyword "leaked"
- `crates/compat/d3d12_xs/src/device_x.rs`:190 — Matched keyword "leaked"
- `crates/compat/d3d12_xs/src/device_x.rs`:191 — Matched keyword "leaked"
- `crates/compat/d3d12_xs/src/device_x.rs`:192 — Matched keyword "leaked"
- `crates/compat/pixrt/src/transport_stream.rs`:120 — Matched keyword "XDK"
- `crates/compat/pixrt10/tests/transport_stream.rs`:181 — Matched keyword "XDK"
- `crates/compat/xma/COPYING.LGPLv2.1`:328 — Matched keyword "proprietary"
- `crates/compat/xtfeventserver/exports.txt`:1 — Matched keyword "leaked"
- `crates/compat/xtfpix/exports.txt`:4 — Matched keyword "leaked"
- `crates/compat/xtfpix/src/api.rs`:275 — Matched keyword "XDK"
- `crates/compat/xtfpix/src/api.rs`:286 — Matched keyword "XDK"
- `crates/compat/xtfpix/src/pix_client.rs`:1004 — Matched keyword "XDK"
- `crates/compat/xtfpix/src/pix_client.rs`:1042 — Matched keyword "XDK"
- `crates/compat/xtfpix/src/pix_client_tests.rs`:619 — Matched keyword "XDK"
- `crates/compat/xtfpix/src/pix_client_tests.rs`:620 — Matched keyword "XDK"
- `crates/compat/xtfpix/src/pix_client_tests.rs`:621 — Matched keyword "XDK"
- `crates/compat/xtfpix/src/pix_client_tests.rs`:626 — Matched keyword "XDK"
- `crates/compat/xtfpix/src/pix_client_tests.rs`:627 — Matched keyword "XDK"
- `crates/compat/xtfpix/src/pix_client_tests.rs`:629 — Matched keyword "XDK"
- `crates/compat/xtfpix/src/server.rs`:35 — Matched keyword "XDK"
- `crates/compat/xtfpix/src/server_tests.rs`:419 — Matched keyword "XDK"
- `tools/progress/data/emulator_exports.json`:4860 — Matched keyword "leaked"
- `tools/progress/data/emulator_exports.json`:4896 — Matched keyword "leaked"
- `tools/progress/progress.json`:837 — Matched keyword "leaked"

#### Keyword match (game and publisher names) (`KW-PORTWATCH`) — 5 findings

> **Legal context:** 17 U.S.C. §106 reserves reproduction, derivative works and distribution to the right holder; §512(c) is the notice-and-takedown process GitHub applies. Names themselves are trademark matters, outside the DMCA.

> **Common remediation:** If the referenced material belongs to someone else, confirm that it is distributed with permission.

[About this rule](../../docs/methodology.md#kw-portwatch)

- `README.md`:56 — Matched keyword "Grand Theft Auto"
- `docs/BLOCKERS.md`:493 — Matched keyword "GTA VI"
- `docs/BLOCKERS.md`:494 — Matched keyword "GTA VI"
- `tools/progress/progress.json`:852 — Matched keyword "Grand Theft Auto"
- `tools/progress/summary.json`:40 — Matched keyword "Grand Theft Auto"

---
Generated by [VIgil](../../README.md) — Verification & Integrity Guard for Intellectual Licensing. The history of this report is the git history of this file.
