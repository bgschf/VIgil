# kc01-8/LINUX-NVIDIA-VI

Analyzed commit: `ff3a2b7` (2026-12-02) · Branch: `main` · Detected license: GNU General Public License v3.0 (GPL-3.0)

> Notice: automated static analysis. This report describes signals that were found; it is not a judgment about legality and not legal advice. Legal references are general context about U.S. law, not an assessment of this repository.
> Methodology: [docs/methodology.md](../../docs/methodology.md)

## Summary

| Category | Status |
|---|---|
| Project license | Nothing found |
| DMCA notice history | Nothing found |
| Commonly protected file types | Nothing found |
| Circumvention-related indicators | Nothing found |
| Embedded third-party code | 2 findings |
| Keyword matches | 118 findings |
| Copied snippets | Not evaluated |
| Dependency licenses | Not evaluated |
| Subjective analysis (fair use, etc.) | Not evaluated |

## Details

### Project license

#### Detected project license (`LIC-INFO`) — informational

> **Legal context:** 17 U.S.C. §106 gives the copyright holder exclusive rights; a license grants others permission to use the work under stated terms.

[About this rule](../../docs/methodology.md#lic-info)

- `LICENSE` — Detected license: GNU General Public License v3.0 (GPL-3.0)

### Embedded third-party code

#### Copyright notice naming another holder (`VENDOR-COPYRIGHT`) — 2 findings

> **Legal context:** 17 U.S.C. §1202 protects the integrity of copyright management information, such as copyright notices, against removal or alteration.

> **Common remediation:** If the file came from another project, keep its original notice intact and include that project's license text.

[About this rule](../../docs/methodology.md#vendor-copyright)

- `crates/victory-formats/src/texture.rs`:19 — Copyright notice naming a holder other than the repository owner
- `crates/victory-shader/src/gfx10/opcodes.rs`:4 — Copyright notice naming a holder other than the repository owner

### Keyword matches

#### Keyword match (global list) (`KW-GLOBAL`) — 13 findings

> **Legal context:** No specific DMCA provision; such terms can accompany material distributed without the right holder's permission, which 17 U.S.C. §106 reserves to the holder.

> **Common remediation:** If the referenced material belongs to someone else, confirm that it is distributed with permission.

[About this rule](../../docs/methodology.md#kw-global)

- `.gitignore`:2 — Matched keyword "proprietary"
- `CLAUDE.md`:7 — Matched keyword "proprietary"
- `LICENSE`:65 — Matched keyword "proprietary"
- `LICENSE`:670 — Matched keyword "proprietary"
- `LICENSE`:671 — Matched keyword "proprietary"
- `README.md`:381 — Matched keyword "proprietary"
- `crates/victory-gpu/src/descriptor/host.rs`:2340 — Matched keyword "leaked"
- `crates/victory-gpu/src/draw.rs`:2706 — Matched keyword "leaked"
- `crates/victory-hle/src/modules/dstorage.rs`:1637 — Matched keyword "leaked"
- `crates/victory-loader/src/thunks.rs`:37 — Matched keyword "leaked"
- `crates/victory-loader/src/thunks.rs`:134 — Matched keyword "leaked"
- `crates/victory-loader/src/tls.rs`:141 — Matched keyword "leaked"
- `docs/asset-policy.md`:5 — Matched keyword "proprietary"

#### Keyword match (supply-your-own-copy instructions) (`KW-OWNCOPY`) — 2 findings

> **Legal context:** 17 U.S.C. §106 (reproduction and distribution of the game files) and §512(c) notice-and-takedown, as applied by GitHub's DMCA Takedown Policy.

> **Common remediation:** If the project only works with one specific copyrighted game build, documenting where its files come from is commonly reviewed together with the rest of the README.

[About this rule](../../docs/methodology.md#kw-owncopy)

- `README.md`:439 — Matched keyword "your own dump"
- `victory.example.toml`:7 — Matched keyword "your own dump"

#### Keyword match (game and publisher names) (`KW-PORTWATCH`) — 103 findings

> **Legal context:** 17 U.S.C. §106 reserves reproduction, derivative works and distribution to the right holder; §512(c) is the notice-and-takedown process GitHub applies. Names themselves are trademark matters, outside the DMCA.

> **Common remediation:** If the referenced material belongs to someone else, confirm that it is distributed with permission.

[About this rule](../../docs/methodology.md#kw-portwatch)

- Matched keyword "Grand Theft Auto" in 1 of the last 100 commit messages (latest 5206e73)
- `apps/victory/src/run.rs`:141 — Matched keyword "Grand Theft Auto"
- `apps/victory/src/run.rs`:282 — Matched keyword "Grand Theft Auto"
- `apps/victory/src/run.rs`:334 — Matched keyword "Grand Theft Auto"
- `crates/victory-core/src/config.rs`:16 — Matched keyword "Grand Theft Auto"
- `crates/victory-game/Cargo.toml`:3 — Matched keyword "Grand Theft Auto"
- `crates/victory-game/src/lib.rs`:1 — Matched keyword "Grand Theft Auto"
- `crates/victory-game/src/lib.rs`:11 — Matched keyword "Grand Theft Auto"
- `crates/victory-gpu/src/bindless.rs`:2 — Matched keyword "Grand Theft Auto"
- `crates/victory-gpu/src/console.rs`:20 — Matched keyword "Grand Theft Auto"
- `crates/victory-gpu/src/descriptor.rs`:37 — Matched keyword "Grand Theft Auto"
- `crates/victory-gpu/src/descriptor.rs`:83 — Matched keyword "Grand Theft Auto"
- `crates/victory-gpu/src/descriptor.rs`:162 — Matched keyword "Grand Theft Auto"
- `crates/victory-gpu/src/descriptor.rs`:1021 — Matched keyword "Grand Theft Auto"
- `crates/victory-gpu/src/device.rs`:32 — Matched keyword "Grand Theft Auto"
- `crates/victory-gpu/src/device.rs`:97 — Matched keyword "Grand Theft Auto"
- `crates/victory-gpu/src/device.rs`:163 — Matched keyword "Grand Theft Auto"
- `crates/victory-gpu/src/device.rs`:478 — Matched keyword "Grand Theft Auto"
- `crates/victory-gpu/src/dxgi.rs`:230 — Matched keyword "Grand Theft Auto"
- `crates/victory-gpu/src/fence.rs`:213 — Matched keyword "Grand Theft Auto"
- `crates/victory-gpu/src/frame.rs`:5 — Matched keyword "Grand Theft Auto"
- `crates/victory-gpu/src/hold.rs`:5 — Matched keyword "Grand Theft Auto"
- `crates/victory-gpu/src/list.rs`:35 — Matched keyword "Grand Theft Auto"
- `crates/victory-gpu/src/list.rs`:109 — Matched keyword "Grand Theft Auto"
- `crates/victory-gpu/src/list.rs`:271 — Matched keyword "Grand Theft Auto"
- `crates/victory-gpu/src/list.rs`:1207 — Matched keyword "Grand Theft Auto"
- `crates/victory-gpu/src/list.rs`:1593 — Matched keyword "Grand Theft Auto"
- `crates/victory-gpu/src/list.rs`:1814 — Matched keyword "Grand Theft Auto"
- `crates/victory-gpu/src/list.rs`:1824 — Matched keyword "Grand Theft Auto"
- `crates/victory-gpu/src/list.rs`:1999 — Matched keyword "Grand Theft Auto"
- `crates/victory-gpu/src/pipeline.rs`:7 — Matched keyword "Grand Theft Auto"
- `crates/victory-gpu/src/pipeline.rs`:792 — Matched keyword "Grand Theft Auto"
- `crates/victory-gpu/src/queue.rs`:403 — Matched keyword "Grand Theft Auto"
- `crates/victory-gpu/src/queue.rs`:643 — Matched keyword "Grand Theft Auto"
- `crates/victory-gpu/src/queue.rs`:733 — Matched keyword "Grand Theft Auto"
- `crates/victory-gpu/src/queue.rs`:876 — Matched keyword "Grand Theft Auto"
- `crates/victory-gpu/src/resource.rs`:181 — Matched keyword "Grand Theft Auto"
- `crates/victory-gpu/src/resource.rs`:604 — Matched keyword "Grand Theft Auto"
- `crates/victory-gpu/src/resource.rs`:1116 — Matched keyword "Grand Theft Auto"
- `crates/victory-gpu/src/resource.rs`:1903 — Matched keyword "Grand Theft Auto"
- `crates/victory-gpu/src/resource.rs`:1966 — Matched keyword "Grand Theft Auto"
- `crates/victory-gpu/src/resource.rs`:2016 — Matched keyword "Grand Theft Auto"
- `crates/victory-gpu/src/resource.rs`:2580 — Matched keyword "GTA VI"
- `crates/victory-gpu/src/resource.rs`:3024 — Matched keyword "Grand Theft Auto"
- `crates/victory-gpu/src/root.rs`:150 — Matched keyword "Grand Theft Auto"
- `crates/victory-gpu/src/twin.rs`:3 — Matched keyword "Grand Theft Auto"
- `crates/victory-gpu/src/twin.rs`:190 — Matched keyword "Grand Theft Auto"
- `crates/victory-gpu/src/twin.rs`:571 — Matched keyword "Grand Theft Auto"
- `crates/victory-hle/src/modules/audio.rs`:15 — Matched keyword "Grand Theft Auto"
- `crates/victory-hle/src/modules/display.rs`:39 — Matched keyword "Grand Theft Auto"
- … and 53 more occurrences

---
Generated by [VIgil](../../README.md) — Verification & Integrity Guard for Intellectual Licensing. The history of this report is the git history of this file.
