# brcly/TuxBox

Analyzed commit: `c1139ab` (2026-12-02) · Branch: `main` · Detected license: Apache License 2.0 (Apache-2.0)

> Notice: automated static analysis. This report describes signals that were found; it is not a judgment about legality and not legal advice. Legal references are general context about U.S. law, not an assessment of this repository.
> Methodology: [docs/methodology.md](../../docs/methodology.md)

## Summary

| Category | Status |
|---|---|
| Project license | Nothing found |
| DMCA notice history | Nothing found |
| Commonly protected file types | Nothing found |
| Circumvention-related indicators | 1 finding |
| Embedded third-party code | 6 findings |
| Keyword matches | 21 findings |
| Copied snippets | Not evaluated |
| Dependency licenses | Not evaluated |
| Subjective analysis (fair use, etc.) | Not evaluated |

## Details

### Project license

#### Detected project license (`LIC-INFO`) — informational

Legal context: 17 U.S.C. §106 gives the copyright holder exclusive rights; a license grants others permission to use the work under stated terms.

[About this rule](../../docs/methodology.md#lic-info)

- `LICENSE` — Detected license: Apache License 2.0 (Apache-2.0)

### Circumvention-related indicators

#### Circumvention-related term or key format (`CIRC-KEYWORD`) — 1 finding

Legal context: 17 U.S.C. §1201(a)(2) and §1201(b)(1) concern offering or trafficking in technology primarily designed to circumvent technological protection measures. The periodic exemptions adopted under §1201(a)(1)(C) cover only the act of circumvention, not distributing such technology; a few narrow statutory provisions (for example §1201(f) on interoperability) treat specific cases differently.

Common remediation: If the code or text is designed to bypass a technological protection measure, maintainers commonly remove it from the repository and from its git history.

[About this rule](../../docs/methodology.md#circ-keyword)

- `runtime/d3d12/src/commands/submit.rs`:240 — Matched pattern "aacs-key-assignment"

### Embedded third-party code

#### Copyright notice naming another holder (`VENDOR-COPYRIGHT`) — 5 findings

Legal context: 17 U.S.C. §1202 protects the integrity of copyright management information, such as copyright notices, against removal or alteration.

Common remediation: If the file came from another project, keep its original notice intact and include that project's license text.

[About this rule](../../docs/methodology.md#vendor-copyright)

- `docs/licenses/amd/isa-MIT.txt`:3 — Copyright notice naming a holder other than the repository owner
- `docs/licenses/silicon-rans/MIT.txt`:3 — Copyright notice naming a holder other than the repository owner
- `runtime/dxbc/src/rdna2/opcodes.rs`:5 — Copyright notice naming a holder other than the repository owner
- `runtime/xcrdapi/codec/gen_models.py`:30 — Copyright notice naming a holder other than the repository owner
- `runtime/xcrdapi/codec/src/models.rs`:6 — Copyright notice naming a holder other than the repository owner

#### License file in a subdirectory (`VENDOR-LICENSE`) — 1 finding

Legal context: 17 U.S.C. §106 and the bundled code's own license, which usually requires keeping its license text; terms and conditions for use of a work are copyright management information under §1202(c)(6).

Common remediation: If the bundled code's license requires attribution, keep this file with the code and mention it in the project's documentation.

[About this rule](../../docs/methodology.md#vendor-license)

- `tools/shader-compiler/NOTICE` — A license or notice file outside the repository root, which usually indicates bundled third-party code.

### Keyword matches

#### Keyword match (global list) (`KW-GLOBAL`) — 5 findings

Legal context: No specific DMCA provision; such terms can accompany material distributed without the right holder's permission, which 17 U.S.C. §106 reserves to the holder.

Common remediation: If the referenced material belongs to someone else, confirm that it is distributed with permission.

[About this rule](../../docs/methodology.md#kw-global)

- `.devcontainer/README.md`:71 — Matched keyword "proprietary"
- `runtime/d3d12/frame_event_guest.cpp`:141 — Matched keyword "leaked"
- `runtime/d3d12/frame_event_guest.cpp`:143 — Matched keyword "leaked"
- `runtime/d3d12/src/commands/memory_wait.rs`:633 — Matched keyword "leaked"
- `runtime/d3d12/src/tests/device/placement/readers.rs`:32 — Matched keyword "leaked"

#### Keyword match (game and publisher names) (`KW-PORTWATCH`) — 16 findings

Legal context: No specific DMCA provision; such terms can accompany material distributed without the right holder's permission, which 17 U.S.C. §106 reserves to the holder.

Common remediation: If the referenced material belongs to someone else, confirm that it is distributed with permission.

[About this rule](../../docs/methodology.md#kw-portwatch)

- `README.md`:32 — Matched keyword "GTA VI"
- `README.md`:40 — Matched keyword "GTA VI"
- `README.md`:41 — Matched keyword "GTA VI"
- `README.md`:69 — Matched keyword "GTA VI"
- `docs/LIBRARIES.md`:23 — Matched keyword "GTA6"
- `docs/LIBRARIES.md`:25 — Matched keyword "GTA6"
- `docs/PROGRESS.md`:15 — Matched keyword "GTA VI"
- `docs/PROJECTSCARLETT.md`:1 — Matched keyword "GTA VI"
- `docs/PROJECTSCARLETT.md`:3 — Matched keyword "GTA VI"
- `docs/PROJECTSCARLETT.md`:31 — Matched keyword "GTA6"
- `docs/PROJECTSCARLETT.md`:237 — Matched keyword "GTA VI"
- `runtime/d3d12/src/lib.rs`:65 — Matched keyword "GTA6"
- `runtime/d3d12/src/lib.rs`:74 — Matched keyword "GTA6"
- `runtime/d3d12/src/tests/factory_profile.rs`:52 — Matched keyword "GTA6"
- `runtime/d3d12/src/tests/factory_profile.rs`:53 — Matched keyword "GTA6"
- `tests/test_graphics_profile.py`:82 — Matched keyword "GTA6"

---
Generated by [VIgil](../../README.md) — Verification & Integrity Guard for Intellectual Licensing. The history of this report is the git history of this file.
