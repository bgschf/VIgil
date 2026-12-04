# ljm-233/Xbgtasix

Analyzed commit: `1cbf022` (2026-12-05) · Branch: `main` · Detected license: GNU General Public License v3.0 (GPL-3.0)

> Notice: automated static analysis. This report describes signals that were found; it is not a judgment about legality and not legal advice. Legal references are general context about U.S. law, not an assessment of this repository.
> Methodology: [docs/methodology.md](../../docs/methodology.md)

## Summary

| Category | Status |
|---|---|
| Project license | Nothing found |
| DMCA notice history | Nothing found |
| Commonly protected file types | Nothing found |
| Circumvention-related indicators | 2 findings |
| Embedded third-party code | 3 findings |
| Keyword matches | 155 findings |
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

- `docs/publish.md`:63 — Matched pattern "keygen"
- `docs/rpf9-findings.md`:62 — Matched pattern "crack"

### Embedded third-party code

#### Copyright notice naming another holder (`VENDOR-COPYRIGHT`) — 2 findings

> **Legal context:** 17 U.S.C. §1202 protects the integrity of copyright management information, such as copyright notices, against removal or alteration.

> **Common remediation:** If the file came from another project, keep its original notice intact and include that project's license text.

[About this rule](../../docs/methodology.md#vendor-copyright)

- `tools/vkd3d-xbox/opcodes_xbox_intrinsics.cpp`:1 — Copyright notice naming a holder other than the repository owner
- `tools/vkd3d-xbox/opcodes_xbox_intrinsics.hpp`:1 — Copyright notice naming a holder other than the repository owner

#### License file in a subdirectory (`VENDOR-LICENSE`) — 1 finding

> **Legal context:** 17 U.S.C. §106 and the bundled code's own license, which usually requires keeping its license text; terms and conditions for use of a work are copyright management information under §1202(c)(6).

> **Common remediation:** If the bundled code's license requires attribution, keep this file with the code and mention it in the project's documentation.

[About this rule](../../docs/methodology.md#vendor-license)

- `docs/license-and-store.md` — A license or notice file outside the repository root, which usually indicates bundled third-party code.

### Keyword matches

#### Keyword match (global list) (`KW-GLOBAL`) — 8 findings

> **Legal context:** No specific DMCA provision; such terms can accompany material distributed without the right holder's permission, which 17 U.S.C. §106 reserves to the holder.

> **Common remediation:** If the referenced material belongs to someone else, confirm that it is distributed with permission.

[About this rule](../../docs/methodology.md#kw-global)

- Matched keyword "XDK" in 1 of the last 100 commit messages (latest ecef80e)
- `LICENSE`:65 — Matched keyword "proprietary"
- `LICENSE`:670 — Matched keyword "proprietary"
- `LICENSE`:671 — Matched keyword "proprietary"
- `docs/ui-references.md`:70 — Matched keyword "XDK"
- `relay/deepseek-v4.1-flash_to_gpt-6.2-sol-20261205-0036.md`:47 — Matched keyword "XDK"
- `src/d3d12_xs/abi/part02_command_list.inc`:454 — Matched keyword "XDK"
- `src/xgameruntime/ui_extra.cpp`:64 — Matched keyword "internal use only"

#### Keyword match (game and publisher names) (`KW-PORTWATCH`) — 147 findings

> **Legal context:** 17 U.S.C. §106 reserves reproduction, derivative works and distribution to the right holder; §512(c) is the notice-and-takedown process GitHub applies. Names themselves are trademark matters, outside the DMCA.

> **Common remediation:** If the referenced material belongs to someone else, confirm that it is distributed with permission.

[About this rule](../../docs/methodology.md#kw-portwatch)

- Matched keyword "GTA6" in 9 of the last 100 commit messages (latest 14ca063)
- `docs/HANDOFF-GPT.md`:51 — Matched keyword "GTA6"
- `docs/HANDOFF-GPT.md`:136 — Matched keyword "GTA6"
- `docs/HANDOFF-GPT.md`:147 — Matched keyword "GTA6"
- `docs/HANDOFF-GPT.md`:150 — Matched keyword "GTA6"
- `docs/HANDOFF-GPT.md`:153 — Matched keyword "GTA6"
- `docs/HANDOFF.md`:47 — Matched keyword "GTA6"
- `docs/HANDOFF.md`:61 — Matched keyword "GTA6"
- `docs/NEXT-STEPS.md`:5 — Matched keyword "GTA6"
- `docs/anyps5-notes.md`:55 — Matched keyword "GTA6"
- `docs/arch-linux.md`:63 — Matched keyword "GTA6"
- `docs/arch-linux.md`:66 — Matched keyword "GTA6"
- `docs/arch-linux.md`:90 — Matched keyword "GTA6"
- `docs/asset-policy.md`:148 — Matched keyword "GTA6"
- `docs/audit-2026-11.md`:49 — Matched keyword "GTA6"
- `docs/d3d12xs-evidence.md`:193 — Matched keyword "GTA6"
- `docs/d3d12xs-evidence.md`:194 — Matched keyword "GTA6"
- `docs/d3d12xs-evidence.md`:195 — Matched keyword "GTA6"
- `docs/diff-tests.md`:144 — Matched keyword "GTA6"
- `docs/env-gotchas.md`:14 — Matched keyword "GTA6"
- `docs/env-gotchas.md`:41 — Matched keyword "GTA6"
- `docs/env-gotchas.md`:106 — Matched keyword "GTA6"
- `docs/exe-day-checklist.md`:9 — Matched keyword "GTA6"
- `docs/exe-day-checklist.md`:11 — Matched keyword "GTA6"
- `docs/gpu-memory.md`:24 — Matched keyword "GTA6"
- `docs/handle-kind-analysis.md`:1 — Matched keyword "GTA6"
- `docs/handle-kind-analysis.md`:14 — Matched keyword "GTA6"
- `docs/handle-kind-analysis.md`:15 — Matched keyword "GTA6"
- `docs/handle-kind-analysis.md`:26 — Matched keyword "GTA6"
- `docs/handle-kind-analysis.md`:27 — Matched keyword "GTA6"
- `docs/handle-kind-analysis.md`:29 — Matched keyword "GTA6"
- `docs/handle-kind-analysis.md`:42 — Matched keyword "GTA6"
- `docs/handle-kind-analysis.md`:62 — Matched keyword "GTA6"
- `docs/handle-kind-analysis.md`:64 — Matched keyword "GTA6"
- `docs/handle-kind-analysis.md`:323 — Matched keyword "GTA6"
- `docs/handle-kind-analysis.md`:368 — Matched keyword "GTA6"
- `docs/handle-kind-analysis.md`:431 — Matched keyword "GTA6"
- `docs/handle-kind-analysis.md`:432 — Matched keyword "GTA6"
- `docs/handle-kind-analysis.md`:445 — Matched keyword "GTA6"
- `docs/handoff-2026-12-04.md`:90 — Matched keyword "GTA6"
- `docs/handoff-2026-12-04.md`:197 — Matched keyword "GTA6"
- `docs/handoff-2026-12-04.md`:201 — Matched keyword "GTA6"
- `docs/how-it-runs.md`:60 — Matched keyword "GTA6"
- `docs/import-ladder.md`:3 — Matched keyword "GTA6"
- `docs/import-ladder.md`:331 — Matched keyword "GTA6"
- `docs/launcher.md`:138 — Matched keyword "GTA6"
- `docs/launcher.md`:164 — Matched keyword "GTA6"
- `docs/leonida-crossref.md`:446 — Matched keyword "GTA6"
- `docs/leonida-crossref.md`:451 — Matched keyword "GTA6"
- `docs/leonida-crossref.md`:462 — Matched keyword "GTA6"
- … and 97 more occurrences

---
Generated by [VIgil](../../README.md) — Verification & Integrity Guard for Intellectual Licensing. The history of this report is the git history of this file.
