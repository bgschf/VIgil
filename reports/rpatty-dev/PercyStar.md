# rpatty-dev/PercyStar

Analyzed commit: `27e8eac` (2026-12-07) · Branch: `main` · Detected license: Other (NOASSERTION)

> Notice: automated static analysis. This report describes signals that were found; it is not a judgment about legality and not legal advice. Legal references are general context about U.S. law, not an assessment of this repository.
> Methodology: [docs/methodology.md](../../docs/methodology.md)

## Summary

| Category | Status |
|---|---|
| Project license | 1 finding |
| DMCA notice history | Nothing found |
| Commonly protected file types | 4 findings |
| Circumvention-related indicators | 22 findings |
| Embedded third-party code | Nothing found |
| Keyword matches | 34 findings |
| Copied snippets | Not evaluated |
| Dependency licenses | Not evaluated |
| Subjective analysis (fair use, etc.) | Not evaluated |

## Details

### Project license

#### License file not recognized (`LIC-UNRECOGNIZED`) — 1 finding

> **Legal context:** 17 U.S.C. §106 — beyond limitations such as fair use (§107), the permissions others have depend largely on the license terms, so unclear terms leave users unsure of what is allowed.

> **Common remediation:** If the custom wording is not intentional, consider adopting a recognized license text unchanged.

[About this rule](../../docs/methodology.md#lic-unrecognized)

- `LICENSE` — A license file exists, but GitHub could not match it to a known license.

### Commonly protected file types

#### Audio or video file (`ASSET-MEDIA`) — 4 findings

> **Legal context:** 17 U.S.C. §106 gives copyright holders exclusive rights to reproduce and distribute their works; on GitHub these rights are usually enforced through §512(c) notices.

> **Common remediation:** If the file is not original or openly licensed, remove it from the repository and from its git history; otherwise document its source and license next to it.

[About this rule](../../docs/methodology.md#asset-media)

- `assets/promo.mp4` — Audio or video file (matched by extension)
- `promo/assets/car_clay.mp4` — Audio or video file (matched by extension)
- `promo/assets/car_tex.mp4` — Audio or video file (matched by extension)
- `promo/assets/car_wire.mp4` — Audio or video file (matched by extension)

### Circumvention-related indicators

#### Circumvention-related term or key format (`CIRC-KEYWORD`) — 22 findings

> **Legal context:** 17 U.S.C. §1201(a)(2) and §1201(b)(1) concern offering or trafficking in technology primarily designed to circumvent technological protection measures. The periodic exemptions adopted under §1201(a)(1)(C) cover only the act of circumvention, not distributing such technology; a few narrow statutory provisions (for example §1201(f) on interoperability) treat specific cases differently.

> **Common remediation:** If the code or text is designed to bypass a technological protection measure, maintainers commonly remove it from the repository and from its git history.

[About this rule](../../docs/methodology.md#circ-keyword)

- `docs/breakthroughs.json`:15 — Matched pattern "crack"
- `docs/breakthroughs.json`:82 — Matched pattern "crack"
- `docs/breakthroughs.json`:109 — Matched pattern "crack"
- `docs/breakthroughs.json`:112 — Matched pattern "crack"
- `docs/breakthroughs.json`:113 — Matched pattern "crack"
- `docs/breakthroughs.json`:138 — Matched pattern "crack"
- `docs/breakthroughs.json`:141 — Matched pattern "crack"
- `docs/breakthroughs.json`:166 — Matched pattern "crack"
- `docs/breakthroughs.json`:168 — Matched pattern "crack"
- `docs/breakthroughs.json`:180 — Matched pattern "crack"
- `docs/breakthroughs.json`:181 — Matched pattern "crack"
- `docs/breakthroughs.json`:194 — Matched pattern "crack"
- `docs/breakthroughs.json`:208 — Matched pattern "crack"
- `docs/breakthroughs.json`:209 — Matched pattern "crack"
- `docs/breakthroughs.json`:210 — Matched pattern "crack"
- `docs/breakthroughs.json`:214 — Matched pattern "crack"
- `docs/breakthroughs.json`:223 — Matched pattern "crack"
- `docs/breakthroughs.json`:225 — Matched pattern "crack"
- `docs/breakthroughs.json`:264 — Matched pattern "crack"
- `docs/breakthroughs.json`:265 — Matched pattern "crack"
- `docs/breakthroughs.json`:566 — Matched pattern "crack"
- `docs/breakthroughs.json`:712 — Matched pattern "crack"

### Keyword matches

#### Keyword match (global list) (`KW-GLOBAL`) — 1 finding

> **Legal context:** No specific DMCA provision; such terms can accompany material distributed without the right holder's permission, which 17 U.S.C. §106 reserves to the holder.

> **Common remediation:** If the referenced material belongs to someone else, confirm that it is distributed with permission.

[About this rule](../../docs/methodology.md#kw-global)

- `README.md`:326 — Matched keyword "proprietary"

#### Keyword match (game and publisher names) (`KW-PORTWATCH`) — 33 findings

> **Legal context:** 17 U.S.C. §106 reserves reproduction, derivative works and distribution to the right holder; §512(c) is the notice-and-takedown process GitHub applies. Names themselves are trademark matters, outside the DMCA.

> **Common remediation:** If the referenced material belongs to someone else, confirm that it is distributed with permission.

[About this rule](../../docs/methodology.md#kw-portwatch)

- Matched keyword "GTA VI" in 2 of the last 100 commit messages (latest 9a58364)
- Matched keyword "GTA6" in 1 of the last 100 commit messages (latest 0a0dec3)
- `README.md`:79 — Matched keyword "GTA VI"
- `docs/bench/v1.4.8_vs_v1.5.0.txt`:1 — Matched keyword "Grand Theft Auto"
- `docs/bench/v1.4.8_vs_v1.5.0.txt`:34 — Matched keyword "Grand Theft Auto"
- `docs/breakthroughs.json`:71 — Matched keyword "GTA VI"
- `docs/breakthroughs.json`:354 — Matched keyword "GTA VI"
- `src/dat.rs`:584 — Matched keyword "GTA6"
- `src/main.rs`:1297 — Matched keyword "Grand Theft Auto"
- `src/main.rs`:3011 — Matched keyword "GTA VI"
- `src/main.rs`:4521 — Matched keyword "GTA VI"
- `src/main.rs`:6689 — Matched keyword "GTA 6"
- `src/main.rs`:6713 — Matched keyword "GTA 6"
- `src/main.rs`:6732 — Matched keyword "GTA 6"
- `src/main.rs`:7240 — Matched keyword "GTA6"
- `src/main.rs`:7243 — Matched keyword "GTA6"
- `src/main.rs`:7403 — Matched keyword "Grand Theft Auto"
- `src/map_assembler.rs`:100 — Matched keyword "Vice City"
- `src/map_assembler.rs`:251 — Matched keyword "GTA 6"
- `src/map_assembler.rs`:428 — Matched keyword "Vice City"
- `src/map_assembler.rs`:853 — Matched keyword "GTA 6"
- `src/map_assembler.rs`:876 — Matched keyword "GTA6"
- `src/map_assembler.rs`:1245 — Matched keyword "GTA 6"
- `src/map_assembler.rs`:1471 — Matched keyword "GTA 6"
- `src/map_assembler.rs`:1481 — Matched keyword "GTA 6"
- `src/map_assembler.rs`:1508 — Matched keyword "GTA 6"
- `src/map_assembler.rs`:1517 — Matched keyword "GTA 6"
- `src/model3d.rs`:95 — Matched keyword "GTA VI"
- `src/rdna2.rs`:1547 — Matched keyword "GTA VI"
- `src/tex.rs`:2 — Matched keyword "GTA VI"
- `src/tex.rs`:1435 — Matched keyword "GTA 6"
- `src/tex.rs`:1584 — Matched keyword "Rockstar"
- `src/tex.rs`:1845 — Matched keyword "GTA VI"

---
Generated by [VIgil](../../README.md) — Verification & Integrity Guard for Intellectual Licensing. The history of this report is the git history of this file.
