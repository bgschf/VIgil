# rpatty-dev/PercyScarlett

Analyzed commit: `0c7868b` (2026-11-29) · Branch: `main` · Detected license: GNU General Public License v2.0 (GPL-2.0)

> Notice: automated static analysis. This report describes signals that were found; it is not a judgment about legality and not legal advice. Legal references are general context about U.S. law, not an assessment of this repository.
> Methodology: [docs/methodology.md](../../docs/methodology.md)

## Summary

| Category | Status |
|---|---|
| Project license | Nothing found |
| DMCA notice history | Nothing found |
| Commonly protected file types | 3 findings |
| Circumvention-related indicators | Nothing found |
| Embedded third-party code | 8 findings |
| Keyword matches | 120 findings |
| Copied snippets | Not evaluated |
| Dependency licenses | Not evaluated |
| Subjective analysis (fair use, etc.) | Not evaluated |

## Details

### Project license

#### Detected project license (`LIC-INFO`) — informational

> **Legal context:** 17 U.S.C. §106 gives the copyright holder exclusive rights; a license grants others permission to use the work under stated terms.

[About this rule](../../docs/methodology.md#lic-info)

- `LICENSE` — Detected license: GNU General Public License v2.0 (GPL-2.0)

### Commonly protected file types

#### Font file (`ASSET-FONT`) — 2 findings

> **Legal context:** 17 U.S.C. §106 gives copyright holders exclusive rights to reproduce and distribute their works; on GitHub these rights are usually enforced through §512(c) notices.

> **Common remediation:** If the font is not openly licensed, replace it with an openly licensed font or remove it; otherwise keep its license file next to it.

[About this rule](../../docs/methodology.md#asset-font)

- `assets/fonts/PercyPRO-Regular.ttf` — Font file (matched by extension) — an open font license file is present in the same folder
- `assets/fonts/PercyPRO-SemiBold.ttf` — Font file (matched by extension) — an open font license file is present in the same folder

#### Screenshot or gameplay image (`ASSET-SCREENSHOT`) — 1 finding

> **Legal context:** 17 U.S.C. §106 gives copyright holders exclusive rights to reproduce and distribute their works; on GitHub these rights are usually enforced through §512(c) notices.

> **Common remediation:** If the image shows a third-party game, keeping it in the repository is commonly weighed against linking to or describing the result instead.

[About this rule](../../docs/methodology.md#asset-screenshot)

- `docs/proof/minecraft_ingame_percy.png` — Screenshot or gameplay image (matched by path)

### Embedded third-party code

#### Copyright notice naming another holder (`VENDOR-COPYRIGHT`) — 6 findings

> **Legal context:** 17 U.S.C. §1202 protects the integrity of copyright management information, such as copyright notices, against removal or alteration.

> **Common remediation:** If the file came from another project, keep its original notice intact and include that project's license text.

[About this rule](../../docs/methodology.md#vendor-copyright)

- `PercyPort/crates/percyport-formats/src/texture.rs`:19 — Copyright notice naming a holder other than the repository owner
- `PercyPort/crates/percyport-shader/src/gfx10/opcodes.rs`:4 — Copyright notice naming a holder other than the repository owner
- `assets/fonts/OFL.txt`:3 — Copyright notice naming a holder other than the repository owner
- `crates/xcurl/src/lib.rs`:8 — Copyright notice naming a holder other than the repository owner
- `runtime/victory/crates/victory-formats/src/texture.rs`:19 — Copyright notice naming a holder other than the repository owner
- `runtime/victory/crates/victory-shader/src/gfx10/opcodes.rs`:4 — Copyright notice naming a holder other than the repository owner

#### License file in a subdirectory (`VENDOR-LICENSE`) — 2 findings

> **Legal context:** 17 U.S.C. §106 and the bundled code's own license, which usually requires keeping its license text; terms and conditions for use of a work are copyright management information under §1202(c)(6).

> **Common remediation:** If the bundled code's license requires attribution, keep this file with the code and mention it in the project's documentation.

[About this rule](../../docs/methodology.md#vendor-license)

- `PercyPort/LICENSE` — A license or notice file outside the repository root, which usually indicates bundled third-party code.
- `runtime/victory/LICENSE` — A license or notice file outside the repository root, which usually indicates bundled third-party code.

### Keyword matches

#### Keyword match (global list) (`KW-GLOBAL`) — 23 findings

> **Legal context:** No specific DMCA provision; such terms can accompany material distributed without the right holder's permission, which 17 U.S.C. §106 reserves to the holder.

> **Common remediation:** If the referenced material belongs to someone else, confirm that it is distributed with permission.

[About this rule](../../docs/methodology.md#kw-global)

- `LICENSE`:53 — Matched keyword "proprietary"
- `LICENSE`:335 — Matched keyword "proprietary"
- `LICENSE`:336 — Matched keyword "proprietary"
- `PercyPort/.gitignore`:2 — Matched keyword "proprietary"
- `PercyPort/LICENSE`:65 — Matched keyword "proprietary"
- `PercyPort/LICENSE`:670 — Matched keyword "proprietary"
- `PercyPort/LICENSE`:671 — Matched keyword "proprietary"
- `PercyPort/crates/percyport-loader/src/thunks.rs`:37 — Matched keyword "leaked"
- `PercyPort/crates/percyport-loader/src/thunks.rs`:133 — Matched keyword "leaked"
- `PercyPort/crates/percyport-loader/src/tls.rs`:141 — Matched keyword "leaked"
- `PercyPort/docs/asset-policy.md`:5 — Matched keyword "proprietary"
- `crates/d3d12_xs/src/lib.rs`:1135 — Matched keyword "leaked"
- `crates/d3d12_xs/src/lib.rs`:3612 — Matched keyword "leaked"
- `crates/d3d12_xs/src/lib.rs`:3614 — Matched keyword "leaked"
- `docs/index.html`:248 — Matched keyword "proprietary"
- `runtime/victory/.gitignore`:2 — Matched keyword "proprietary"
- `runtime/victory/LICENSE`:65 — Matched keyword "proprietary"
- `runtime/victory/LICENSE`:670 — Matched keyword "proprietary"
- `runtime/victory/LICENSE`:671 — Matched keyword "proprietary"
- `runtime/victory/crates/victory-loader/src/thunks.rs`:37 — Matched keyword "leaked"
- `runtime/victory/crates/victory-loader/src/thunks.rs`:134 — Matched keyword "leaked"
- `runtime/victory/crates/victory-loader/src/tls.rs`:141 — Matched keyword "leaked"
- `runtime/victory/docs/asset-policy.md`:5 — Matched keyword "proprietary"

#### Keyword match (supply-your-own-copy instructions) (`KW-OWNCOPY`) — 5 findings

> **Legal context:** 17 U.S.C. §106 (reproduction and distribution of the game files) and §512(c) notice-and-takedown, as applied by GitHub's DMCA Takedown Policy.

> **Common remediation:** If the project only works with one specific copyrighted game build, documenting where its files come from is commonly reviewed together with the rest of the README.

[About this rule](../../docs/methodology.md#kw-owncopy)

- `PercyPort/percyport.example.toml`:7 — Matched keyword "your own dump"
- `docs/PROLOGUE.md`:3 — Matched keyword "your own dump"
- `docs/PROLOGUE.md`:9 — Matched keyword "your own dump"
- `runtime/victory/victory.example.toml`:7 — Matched keyword "your own dump"
- `scripts/play-prologue.ps1`:1 — Matched keyword "your own dump"

#### Keyword match (game and publisher names) (`KW-PORTWATCH`) — 92 findings

> **Legal context:** 17 U.S.C. §106 reserves reproduction, derivative works and distribution to the right holder; §512(c) is the notice-and-takedown process GitHub applies. Names themselves are trademark matters, outside the DMCA.

> **Common remediation:** If the referenced material belongs to someone else, confirm that it is distributed with permission.

[About this rule](../../docs/methodology.md#kw-portwatch)

- Matched keyword "GTA VI" in 3 of the last 83 commit messages (latest cedbdf1)
- Matched keyword "GTA6" in 2 of the last 83 commit messages (latest dbabf79)
- Matched keyword "GTA6" in repository topics
- Matched keyword "GTAVI" in repository topics
- `PercyPort/README.md`:3 — Matched keyword "Grand Theft Auto"
- `PercyPort/apps/percyport/src/run.rs`:194 — Matched keyword "Grand Theft Auto"
- `PercyPort/apps/percyport/src/run.rs`:226 — Matched keyword "Grand Theft Auto"
- `PercyPort/crates/percyport-core/src/config.rs`:16 — Matched keyword "Grand Theft Auto"
- `PercyPort/crates/percyport-game/Cargo.toml`:3 — Matched keyword "Grand Theft Auto"
- `PercyPort/crates/percyport-game/src/lib.rs`:1 — Matched keyword "Grand Theft Auto"
- `PercyPort/crates/percyport-game/src/lib.rs`:8 — Matched keyword "Grand Theft Auto"
- `PercyPort/crates/percyport-gpu/src/console.rs`:20 — Matched keyword "Grand Theft Auto"
- `PercyPort/crates/percyport-gpu/src/descriptor.rs`:37 — Matched keyword "Grand Theft Auto"
- `PercyPort/crates/percyport-gpu/src/descriptor.rs`:76 — Matched keyword "Grand Theft Auto"
- `PercyPort/crates/percyport-gpu/src/descriptor.rs`:776 — Matched keyword "Grand Theft Auto"
- `PercyPort/crates/percyport-gpu/src/device.rs`:32 — Matched keyword "Grand Theft Auto"
- `PercyPort/crates/percyport-gpu/src/device.rs`:96 — Matched keyword "Grand Theft Auto"
- `PercyPort/crates/percyport-gpu/src/device.rs`:162 — Matched keyword "Grand Theft Auto"
- `PercyPort/crates/percyport-gpu/src/device.rs`:437 — Matched keyword "Grand Theft Auto"
- `PercyPort/crates/percyport-gpu/src/dxgi.rs`:222 — Matched keyword "Grand Theft Auto"
- `PercyPort/crates/percyport-gpu/src/fence.rs`:165 — Matched keyword "Grand Theft Auto"
- `PercyPort/crates/percyport-gpu/src/frame.rs`:5 — Matched keyword "Grand Theft Auto"
- `PercyPort/crates/percyport-gpu/src/list.rs`:35 — Matched keyword "Grand Theft Auto"
- `PercyPort/crates/percyport-gpu/src/list.rs`:109 — Matched keyword "Grand Theft Auto"
- `PercyPort/crates/percyport-gpu/src/list.rs`:882 — Matched keyword "Grand Theft Auto"
- `PercyPort/crates/percyport-gpu/src/list.rs`:1287 — Matched keyword "Grand Theft Auto"
- `PercyPort/crates/percyport-gpu/src/list.rs`:1297 — Matched keyword "Grand Theft Auto"
- `PercyPort/crates/percyport-gpu/src/list.rs`:1354 — Matched keyword "Grand Theft Auto"
- `PercyPort/crates/percyport-gpu/src/pipeline.rs`:7 — Matched keyword "Grand Theft Auto"
- `PercyPort/crates/percyport-gpu/src/pipeline.rs`:457 — Matched keyword "Grand Theft Auto"
- `PercyPort/crates/percyport-gpu/src/primitive.rs`:3 — Matched keyword "Grand Theft Auto"
- `PercyPort/crates/percyport-gpu/src/queue.rs`:419 — Matched keyword "Grand Theft Auto"
- `PercyPort/crates/percyport-gpu/src/queue.rs`:501 — Matched keyword "Grand Theft Auto"
- `PercyPort/crates/percyport-gpu/src/queue.rs`:569 — Matched keyword "Grand Theft Auto"
- `PercyPort/crates/percyport-gpu/src/resource.rs`:181 — Matched keyword "Grand Theft Auto"
- `PercyPort/crates/percyport-gpu/src/resource.rs`:575 — Matched keyword "Grand Theft Auto"
- `PercyPort/crates/percyport-gpu/src/resource.rs`:825 — Matched keyword "Grand Theft Auto"
- `PercyPort/crates/percyport-gpu/src/resource.rs`:1061 — Matched keyword "Grand Theft Auto"
- `PercyPort/crates/percyport-gpu/src/resource.rs`:1382 — Matched keyword "Grand Theft Auto"
- `PercyPort/crates/percyport-gpu/src/resource.rs`:1445 — Matched keyword "Grand Theft Auto"
- `PercyPort/crates/percyport-gpu/src/resource.rs`:1495 — Matched keyword "Grand Theft Auto"
- `PercyPort/crates/percyport-gpu/src/resource.rs`:1816 — Matched keyword "GTA VI"
- `PercyPort/crates/percyport-gpu/src/root.rs`:150 — Matched keyword "Grand Theft Auto"
- `PercyPort/crates/percyport-hle/src/modules/audio.rs`:15 — Matched keyword "Grand Theft Auto"
- `PercyPort/crates/percyport-hle/src/modules/display.rs`:39 — Matched keyword "Grand Theft Auto"
- `PercyPort/crates/percyport-hle/src/modules/dstorage.rs`:4 — Matched keyword "Grand Theft Auto"
- `PercyPort/crates/percyport-hle/src/modules/dstorage.rs`:34 — Matched keyword "Grand Theft Auto"
- `PercyPort/crates/percyport-hle/src/modules/dstorage.rs`:174 — Matched keyword "Grand Theft Auto"
- `PercyPort/crates/percyport-hle/src/modules/dstorage.rs`:219 — Matched keyword "Grand Theft Auto"
- `PercyPort/crates/percyport-hle/src/modules/dstorage.rs`:292 — Matched keyword "Grand Theft Auto"
- … and 42 more occurrences

---
Generated by [VIgil](../../README.md) — Verification & Integrity Guard for Intellectual Licensing. The history of this report is the git history of this file.
