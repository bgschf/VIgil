# lynxnathan/rage-tools-vi

Analyzed commit: `2982ad9` (2026-12-28) · Branch: `main` · Detected license: MIT License (MIT)

> Notice: automated static analysis. This report describes signals that were found; it is not a judgment about legality and not legal advice. Legal references are general context about U.S. law, not an assessment of this repository.
> Methodology: [docs/methodology.md](../../docs/methodology.md)

## Summary

| Category | Status |
|---|---|
| Project license | Nothing found |
| DMCA notice history | Nothing found |
| Commonly protected file types | Nothing found |
| Circumvention-related indicators | 5 findings |
| Embedded third-party code | 3 findings |
| Keyword matches | 128 findings |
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

#### Circumvention-related term or key format (`CIRC-KEYWORD`) — 5 findings

> **Legal context:** 17 U.S.C. §1201(a)(2) and §1201(b)(1) concern offering or trafficking in technology primarily designed to circumvent technological protection measures. The periodic exemptions adopted under §1201(a)(1)(C) cover only the act of circumvention, not distributing such technology; a few narrow statutory provisions (for example §1201(f) on interoperability) treat specific cases differently.

> **Common remediation:** If the code or text is designed to bypass a technological protection measure, maintainers commonly remove it from the repository and from its git history.

[About this rule](../../docs/methodology.md#circ-keyword)

- `handoff/textures/textures-0x2010-shotgun_glass_crack_decals-512.png` — Matched pattern "crack"
- `investigation.md`:9792 — Matched pattern "denuvo"
- `investigation.md`:12054 — Matched pattern "crack"
- `investigation.md`:12055 — Matched pattern "crack"
- `tools/protection_audit.py`:32 — Matched pattern "denuvo"

### Embedded third-party code

#### Copyright notice naming another holder (`VENDOR-COPYRIGHT`) — 1 finding

> **Legal context:** 17 U.S.C. §1202 protects the integrity of copyright management information, such as copyright notices, against removal or alteration.

> **Common remediation:** If the file came from another project, keep its original notice intact and include that project's license text.

[About this rule](../../docs/methodology.md#vendor-copyright)

- `tools/vendor/three/three.module.min.js`:3 — Copyright notice naming a holder other than the repository owner

#### License file in a subdirectory (`VENDOR-LICENSE`) — 2 findings

> **Legal context:** 17 U.S.C. §106 and the bundled code's own license, which usually requires keeping its license text; terms and conditions for use of a work are copyright management information under §1202(c)(6).

> **Common remediation:** If the bundled code's license requires attribution, keep this file with the code and mention it in the project's documentation.

[About this rule](../../docs/methodology.md#vendor-license)

- `tools/vendor/fsr/LICENSE.txt` — A license or notice file outside the repository root, which usually indicates bundled third-party code.
- `tools/vendor/three/LICENSE` — A license or notice file outside the repository root, which usually indicates bundled third-party code.

### Keyword matches

#### Keyword match (global list) (`KW-GLOBAL`) — 4 findings

> **Legal context:** No specific DMCA provision; such terms can accompany material distributed without the right holder's permission, which 17 U.S.C. §106 reserves to the holder.

> **Common remediation:** If the referenced material belongs to someone else, confirm that it is distributed with permission.

[About this rule](../../docs/methodology.md#kw-global)

- Matched keyword "leaked" in 1 of the last 100 commit messages (latest f1459cb)
- `investigation.md`:15476 — Matched keyword "leaked"
- `investigation.md`:15479 — Matched keyword "leaked"
- `plan.md`:650 — Matched keyword "leaked"

#### Keyword match (game and publisher names) (`KW-PORTWATCH`) — 124 findings

> **Legal context:** 17 U.S.C. §106 reserves reproduction, derivative works and distribution to the right holder; §512(c) is the notice-and-takedown process GitHub applies. Names themselves are trademark matters, outside the DMCA.

> **Common remediation:** If the referenced material belongs to someone else, confirm that it is distributed with permission.

[About this rule](../../docs/methodology.md#kw-portwatch)

- `.agents/skills/quicklook-character/SKILL.md`:16 — Matched keyword "GTA6"
- `CREDITS.md`:3 — Matched keyword "Rockstar"
- `CREDITS.md`:15 — Matched keyword "GTA VI"
- `CREDITS.md`:25 — Matched keyword "GTA VI"
- `CREDITS.md`:25 — Matched keyword "Rockstar"
- `README.md`:3 — Matched keyword "GTA VI"
- `docs/MODTOOL.md`:494 — Matched keyword "GTA6"
- `docs/data/rig-names.md`:4 — Matched keyword "Rockstar"
- `docs/extraction/audio.md`:3 — Matched keyword "GTA VI"
- `docs/extraction/downloads-corpus.md`:3 — Matched keyword "GTA6"
- `docs/index.md`:3 — Matched keyword "GTA VI"
- `docs/reference/character-skeleton.md`:3 — Matched keyword "GTA6"
- `docs/reference/community-2026-12.md`:11 — Matched keyword "GTA VI"
- `docs/reference/community-2026-12.md`:14 — Matched keyword "GTA VI"
- `docs/reference/tools.md`:34 — Matched keyword "GTA VI"
- `docs/reference/tools.md`:36 — Matched keyword "GTA VI"
- `docs/reference/tools.md`:72 — Matched keyword "GTA VI"
- `explorer/src/indexer.rs`:339 — Matched keyword "GTA6"
- `handoff/anim-index-pilot.md`:8 — Matched keyword "GTA6"
- `handoff/anim-index-pilot.md`:28 — Matched keyword "GTA6"
- `handoff/anim-index-pilot.md`:43 — Matched keyword "GTA6"
- `handoff/audio-awc-decode.md`:1 — Matched keyword "GTA VI"
- `handoff/audio-awc-decode.md`:3 — Matched keyword "GTA6"
- `handoff/audio-awc-decode.md`:9 — Matched keyword "GTA VI"
- `handoff/audio-awc-decode.md`:69 — Matched keyword "GTA VI"
- `handoff/audio-awc.md`:3 — Matched keyword "GTA6"
- `handoff/audio-awc.md`:39 — Matched keyword "GTA VI"
- `handoff/boot-thread-resume.md`:76 — Matched keyword "GTA6"
- `handoff/boot-thread-resume.md`:80 — Matched keyword "GTA6"
- `handoff/boot-thread-resume.md`:86 — Matched keyword "GTA6"
- `handoff/story000-bvh4-control.md`:4 — Matched keyword "GTA6"
- `handoff/story000-bvh4-control.md`:28 — Matched keyword "GTA6"
- `handoff/story000-bvh4-entry-proof.md`:78 — Matched keyword "GTA6"
- `investigation.md`:1863 — Matched keyword "GTA VI"
- `investigation.md`:1867 — Matched keyword "GTA VI"
- `investigation.md`:1869 — Matched keyword "GTA VI"
- `investigation.md`:1909 — Matched keyword "GTA VI"
- `investigation.md`:5136 — Matched keyword "GTA VI"
- `investigation.md`:5139 — Matched keyword "GTA VI"
- `investigation.md`:5164 — Matched keyword "GTA VI"
- `investigation.md`:5200 — Matched keyword "GTA VI"
- `investigation.md`:5283 — Matched keyword "GTA VI"
- `investigation.md`:6418 — Matched keyword "GTA VI"
- `investigation.md`:6471 — Matched keyword "GTA6"
- `investigation.md`:6511 — Matched keyword "GTA VI"
- `investigation.md`:6513 — Matched keyword "GTA6"
- `investigation.md`:6565 — Matched keyword "GTA6"
- `investigation.md`:6990 — Matched keyword "GTA VI"
- `investigation.md`:6992 — Matched keyword "Rockstar"
- `investigation.md`:10282 — Matched keyword "GTA6"
- … and 74 more occurrences

---
Generated by [VIgil](../../README.md) — Verification & Integrity Guard for Intellectual Licensing. The history of this report is the git history of this file.
