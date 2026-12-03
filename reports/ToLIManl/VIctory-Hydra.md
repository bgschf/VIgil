# ToLIManl/VIctory-Hydra

Analyzed commit: `60d36c7` (2026-12-03) · Branch: `main` · Detected license: GNU General Public License v3.0 (GPL-3.0)

> Notice: automated static analysis. This report describes signals that were found; it is not a judgment about legality and not legal advice. Legal references are general context about U.S. law, not an assessment of this repository.
> Methodology: [docs/methodology.md](../../docs/methodology.md)

## Summary

| Category | Status |
|---|---|
| Project license | Nothing found |
| DMCA notice history | Nothing found |
| Commonly protected file types | Nothing found |
| Circumvention-related indicators | 1 finding |
| Embedded third-party code | 2 findings |
| Keyword matches | 57 findings |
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

- `.github/workflows/spam.yml`:52 — Matched pattern "crack"

### Embedded third-party code

#### Copyright notice naming another holder (`VENDOR-COPYRIGHT`) — 2 findings

> **Legal context:** 17 U.S.C. §1202 protects the integrity of copyright management information, such as copyright notices, against removal or alteration.

> **Common remediation:** If the file came from another project, keep its original notice intact and include that project's license text.

[About this rule](../../docs/methodology.md#vendor-copyright)

- `crates/victory-formats/src/texture.rs`:19 — Copyright notice naming a holder other than the repository owner
- `crates/victory-shader/src/gfx10/opcodes.rs`:4 — Copyright notice naming a holder other than the repository owner

### Keyword matches

#### Keyword match (global list) (`KW-GLOBAL`) — 17 findings

> **Legal context:** No specific DMCA provision; such terms can accompany material distributed without the right holder's permission, which 17 U.S.C. §106 reserves to the holder.

> **Common remediation:** If the referenced material belongs to someone else, confirm that it is distributed with permission.

[About this rule](../../docs/methodology.md#kw-global)

- `.github/ISSUE_TEMPLATE/bug_report.yml`:9 — Matched keyword "proprietary"
- `.github/ISSUE_TEMPLATE/config.yml`:8 — Matched keyword "proprietary"
- `.gitignore`:2 — Matched keyword "proprietary"
- `LICENSE`:65 — Matched keyword "proprietary"
- `LICENSE`:670 — Matched keyword "proprietary"
- `LICENSE`:671 — Matched keyword "proprietary"
- `crates/victory-gpu/src/heap_hooks.rs`:341 — Matched keyword "leaked"
- `crates/victory-gpu/src/heap_hooks.rs`:399 — Matched keyword "leaked"
- `crates/victory-gpu/src/heap_hooks.rs`:573 — Matched keyword "leaked"
- `crates/victory-gpu/src/heap_hooks.rs`:593 — Matched keyword "leaked"
- `crates/victory-hle/src/modules/xasync.rs`:2716 — Matched keyword "leaked"
- `crates/victory-hle/src/modules/xasync.rs`:2772 — Matched keyword "leaked"
- `crates/victory-hle/src/modules/xasync.rs`:2862 — Matched keyword "leaked"
- `crates/victory-loader/src/thunks.rs`:37 — Matched keyword "leaked"
- `crates/victory-loader/src/thunks.rs`:134 — Matched keyword "leaked"
- `crates/victory-loader/src/tls.rs`:142 — Matched keyword "leaked"
- `docs/asset-policy.md`:5 — Matched keyword "proprietary"

#### Keyword match (supply-your-own-copy instructions) (`KW-OWNCOPY`) — 8 findings

> **Legal context:** 17 U.S.C. §106 (reproduction and distribution of the game files) and §512(c) notice-and-takedown, as applied by GitHub's DMCA Takedown Policy.

> **Common remediation:** If the project only works with one specific copyrighted game build, documenting where its files come from is commonly reviewed together with the rest of the README.

[About this rule](../../docs/methodology.md#kw-owncopy)

- `README.md`:444 — Matched keyword "legally obtained copy"
- `README.md`:629 — Matched keyword "your own dump"
- `apps/victory/src/play.rs`:1263 — Matched keyword "your own dump"
- `docs/README-foxhound.md`:8 — Matched keyword "legally obtained copy"
- `docs/README-foxhound.md`:45 — Matched keyword "your own dump"
- `docs/linux-proton.md`:35 — Matched keyword "your own dump"
- `scripts/play-rig.ps1`:725 — Matched keyword "your own dump"
- `victory.example.toml`:7 — Matched keyword "your own dump"

#### Keyword match (game and publisher names) (`KW-PORTWATCH`) — 32 findings

> **Legal context:** 17 U.S.C. §106 reserves reproduction, derivative works and distribution to the right holder; §512(c) is the notice-and-takedown process GitHub applies. Names themselves are trademark matters, outside the DMCA.

> **Common remediation:** If the referenced material belongs to someone else, confirm that it is distributed with permission.

[About this rule](../../docs/methodology.md#kw-portwatch)

- Matched keyword "GTA 6" in repository description
- Matched keyword "GTA6" in 1 of the last 64 commit messages (latest 830e12a)
- Matched keyword "GTA6" in repository topics
- `.github/workflows/spam.yml`:1 — Matched keyword "GTA 6"
- `CHANGELOG.md`:69 — Matched keyword "GTA 6"
- `PLAY_FACES_FIX.cmd`:3 — Matched keyword "GTA VI"
- `PLAY_FACES_FIX.cmd`:5 — Matched keyword "GTA6"
- `PLAY_FRAMEGEN.cmd`:2 — Matched keyword "GTA VI"
- `PLAY_FRAMEGEN.cmd`:7 — Matched keyword "GTA6"
- `PLAY_FRAMEGEN.cmd`:25 — Matched keyword "GTA VI"
- `Play-VIctory.cmd`:37 — Matched keyword "GTA6"
- `README.md`:153 — Matched keyword "GTA 6"
- `Warm-Shaders.cmd`:47 — Matched keyword "GTA6"
- `apps/victory/src/play.rs`:518 — Matched keyword "GTA6"
- `apps/victory/src/play.rs`:1627 — Matched keyword "GTA6"
- `apps/victory/src/play.rs`:1628 — Matched keyword "GTA6"
- `apps/victory/src/play.rs`:1632 — Matched keyword "GTA6"
- `apps/victory/src/play.rs`:1633 — Matched keyword "GTA6"
- `crates/victory-gpu/src/compose.rs`:85 — Matched keyword "GTA6"
- `crates/victory-gpu/src/controls.rs`:9 — Matched keyword "GTA 6"
- `crates/victory-gpu/src/pipeline/make.rs`:236 — Matched keyword "GTA VI"
- `crates/victory-hle/src/modules/lifecycle.rs`:925 — Matched keyword "Grand Theft Auto"
- `crates/victory-hle/src/modules/xmem.rs`:4324 — Matched keyword "GTA 6"
- `crates/victory-hle/src/mousehook.rs`:1 — Matched keyword "Grand Theft Auto"
- `crates/victory-hle/src/mousehook.rs`:362 — Matched keyword "GTA 6"
- `crates/victory-hle/src/mousehook.rs`:400 — Matched keyword "GTA 6"
- `crates/victory-hle/src/mousehook.rs`:450 — Matched keyword "GTA 6"
- `crates/victory-loader/src/engine.rs`:4 — Matched keyword "GTA6"
- `crates/victory-shader/src/emit/lower.rs`:190 — Matched keyword "GTA6"
- `scripts/play-gta6-framegen.ps1` — Matched keyword "GTA6"
- `scripts/play-gta6-framegen.ps1`:1 — Matched keyword "GTA VI"
- `scripts/play-gta6-framegen.ps1`:186 — Matched keyword "GTA VI"

---
Generated by [VIgil](../../README.md) — Verification & Integrity Guard for Intellectual Licensing. The history of this report is the git history of this file.
