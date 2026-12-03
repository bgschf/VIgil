# JamesCicada/GTAVI-Recomp

Analyzed commit: `647789e` (2026-11-27) · Branch: `main` · Detected license: GNU General Public License v2.0 (GPL-2.0)

> Notice: automated static analysis. This report describes signals that were found; it is not a judgment about legality and not legal advice. Legal references are general context about U.S. law, not an assessment of this repository.
> Methodology: [docs/methodology.md](../../docs/methodology.md)

## Summary

| Category | Status |
|---|---|
| Project license | Nothing found |
| DMCA notice history | 1 finding |
| Commonly protected file types | Nothing found |
| Circumvention-related indicators | 8 findings |
| Embedded third-party code | Nothing found |
| Keyword matches | 325 findings |
| Copied snippets | Not evaluated |
| Dependency licenses | Not evaluated |
| Subjective analysis (fair use, etc.) | Not evaluated |

## Details

### Project license

#### Detected project license (`LIC-INFO`) — informational

> **Legal context:** 17 U.S.C. §106 gives the copyright holder exclusive rights; a license grants others permission to use the work under stated terms.

[About this rule](../../docs/methodology.md#lic-info)

- `LICENSE` — Detected license: GNU General Public License v2.0 (GPL-2.0)

### DMCA notice history

#### Owner mentioned in a DMCA notice (`DMCA-OWNER`) — 1 finding

> **Legal context:** 17 U.S.C. §512(c) notice-and-takedown process, as applied by GitHub's DMCA Takedown Policy.

[About this rule](../../docs/methodology.md#dmca-owner)

- Mentioned in GitHub DMCA notice dated 2026-02-27: https://github.com/github/dmca/blob/master/2026/02/2026-02-27-hypixel-2.md

### Circumvention-related indicators

#### Circumvention-related term or key format (`CIRC-KEYWORD`) — 8 findings

> **Legal context:** 17 U.S.C. §1201(a)(2) and §1201(b)(1) concern offering or trafficking in technology primarily designed to circumvent technological protection measures. The periodic exemptions adopted under §1201(a)(1)(C) cover only the act of circumvention, not distributing such technology; a few narrow statutory provisions (for example §1201(f) on interoperability) treat specific cases differently.

> **Common remediation:** If the code or text is designed to bypass a technological protection measure, maintainers commonly remove it from the repository and from its git history.

[About this rule](../../docs/methodology.md#circ-keyword)

- `TODO.md`:72 — Matched pattern "decrypted-executable"
- `docs/adr/0003-build-on-anyps5-relinker.md`:51 — Matched pattern "decrypted-executable"
- `docs/adr/0003-build-on-anyps5-relinker.md`:83 — Matched pattern "decrypted-executable"
- `docs/community/discord.md`:183 — Matched pattern "decrypted-executable"
- `docs/research/limitations-and-risks.md`:19 — Matched pattern "decrypted-executable"
- `docs/research/phase-1-research-report.md`:97 — Matched pattern "decrypted-executable"
- `docs/research/phase-1-research-report.md`:246 — Matched pattern "decrypted-executable"
- `docs/research/phase-1-research-report.md`:285 — Matched pattern "decrypted-executable"

### Keyword matches

#### Keyword match (global list) (`KW-GLOBAL`) — 15 findings

> **Legal context:** No specific DMCA provision; such terms can accompany material distributed without the right holder's permission, which 17 U.S.C. §106 reserves to the holder.

> **Common remediation:** If the referenced material belongs to someone else, confirm that it is distributed with permission.

[About this rule](../../docs/methodology.md#kw-global)

- `CONTRIBUTE.md`:58 — Matched keyword "proprietary"
- `CONTRIBUTE.md`:59 — Matched keyword "leaked"
- `CONTRIBUTE.md`:185 — Matched keyword "proprietary"
- `CONTRIBUTE.md`:201 — Matched keyword "proprietary"
- `CONTRIBUTE.md`:202 — Matched keyword "leaked"
- `CONTRIBUTE.md`:204 — Matched keyword "proprietary"
- `CONTRIBUTE.md`:207 — Matched keyword "proprietary"
- `LICENSE`:53 — Matched keyword "proprietary"
- `LICENSE`:335 — Matched keyword "proprietary"
- `LICENSE`:336 — Matched keyword "proprietary"
- `README.md`:19 — Matched keyword "leaked"
- `README.md`:236 — Matched keyword "proprietary"
- `docs/README.md`:23 — Matched keyword "leaked"
- `docs/community/discord.md`:119 — Matched keyword "leaked"
- `docs/research/phase-1-research-report.md`:49 — Matched keyword "leaked"

#### Keyword match (game and publisher names) (`KW-PORTWATCH`) — 310 findings

> **Legal context:** 17 U.S.C. §106 reserves reproduction, derivative works and distribution to the right holder; §512(c) is the notice-and-takedown process GitHub applies. Names themselves are trademark matters, outside the DMCA.

> **Common remediation:** If the referenced material belongs to someone else, confirm that it is distributed with permission.

[About this rule](../../docs/methodology.md#kw-portwatch)

- Matched keyword "GTA VI" in 2 of the last 100 commit messages (latest 7f55439)
- Matched keyword "GTAVI" in 5 of the last 100 commit messages (latest fecef10)
- `.clang-format`:25 — Matched keyword "GTAVI"
- `CMakeLists.txt`:6 — Matched keyword "GTA VI"
- `CMakeLists.txt`:31 — Matched keyword "GTAVI"
- `CMakeLists.txt`:32 — Matched keyword "GTAVI"
- `CMakeLists.txt`:56 — Matched keyword "GTAVI"
- `CONTRIBUTE.md`:3 — Matched keyword "GTA VI"
- `CONTRIBUTE.md`:6 — Matched keyword "Grand Theft Auto"
- `CONTRIBUTE.md`:173 — Matched keyword "GTAVI"
- `CONTRIBUTE.md`:201 — Matched keyword "GTA VI"
- `CONTRIBUTE.md`:202 — Matched keyword "Rockstar"
- `README.md`:1 — Matched keyword "GTA VI"
- `README.md`:3 — Matched keyword "Grand Theft Auto"
- `README.md`:9 — Matched keyword "GTA VI"
- `README.md`:14 — Matched keyword "GTA VI"
- `README.md`:20 — Matched keyword "GTA VI"
- `README.md`:31 — Matched keyword "GTA VI"
- `README.md`:36 — Matched keyword "GTAVI"
- `README.md`:56 — Matched keyword "GTA VI"
- `README.md`:89 — Matched keyword "GTA VI"
- `README.md`:122 — Matched keyword "GTA VI"
- `README.md`:133 — Matched keyword "GTA VI"
- `README.md`:149 — Matched keyword "GTAVI"
- `README.md`:151 — Matched keyword "GTAVI"
- `README.md`:156 — Matched keyword "GTAVI"
- `README.md`:186 — Matched keyword "GTA VI"
- `README.md`:190 — Matched keyword "GTA VI"
- `README.md`:195 — Matched keyword "GTA VI"
- `README.md`:229 — Matched keyword "Rockstar"
- `README.md`:229 — Matched keyword "Take-Two"
- `README.md`:232 — Matched keyword "GTA VI"
- `README.md`:232 — Matched keyword "Grand Theft Auto"
- `README.md`:235 — Matched keyword "GTA VI"
- `README.md`:248 — Matched keyword "GTAVI"
- `README.md`:249 — Matched keyword "GTAVI"
- `README.md`:250 — Matched keyword "GTAVI"
- `README.md`:260 — Matched keyword "GTA VI"
- `README.md`:260 — Matched keyword "Rockstar"
- `README.md`:268 — Matched keyword "GTA VI"
- `TODO.md`:3 — Matched keyword "GTA VI"
- `TODO.md`:13 — Matched keyword "GTA VI"
- `TODO.md`:16 — Matched keyword "GTA VI"
- `TODO.md`:18 — Matched keyword "GTA VI"
- `TODO.md`:20 — Matched keyword "GTAVI"
- `TODO.md`:49 — Matched keyword "GTA VI"
- `TODO.md`:76 — Matched keyword "GTA VI"
- `TODO.md`:93 — Matched keyword "GTAVI"
- `TODO.md`:111 — Matched keyword "GTAVI"
- `TODO.md`:131 — Matched keyword "GTAVI"
- … and 260 more occurrences

---
Generated by [VIgil](../../README.md) — Verification & Integrity Guard for Intellectual Licensing. The history of this report is the git history of this file.
