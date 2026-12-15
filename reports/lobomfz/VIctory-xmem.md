# lobomfz/VIctory-xmem

Analyzed commit: `bc754df` (2026-12-15) · Branch: `main` · Detected license: GNU General Public License v3.0 (GPL-3.0)

> Notice: automated static analysis. This report describes signals that were found; it is not a judgment about legality and not legal advice. Legal references are general context about U.S. law, not an assessment of this repository.
> Methodology: [docs/methodology.md](../../docs/methodology.md)

## Summary

| Category | Status |
|---|---|
| Project license | Nothing found |
| DMCA notice history | Nothing found |
| Commonly protected file types | Nothing found |
| Circumvention-related indicators | Nothing found |
| Embedded third-party code | 4 findings |
| Keyword matches | 81 findings |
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

#### Copyright notice naming another holder (`VENDOR-COPYRIGHT`) — 4 findings

> **Legal context:** 17 U.S.C. §1202 protects the integrity of copyright management information, such as copyright notices, against removal or alteration.

> **Common remediation:** If the file came from another project, keep its original notice intact and include that project's license text.

[About this rule](../../docs/methodology.md#vendor-copyright)

- `THIRD-PARTY.md`:11 — Copyright notice naming a holder other than the repository owner
- `crates/victory-formats/src/texture.rs`:21 — Copyright notice naming a holder other than the repository owner
- `crates/victory-formats/src/texture/patterns.rs`:7 — Copyright notice naming a holder other than the repository owner
- `crates/victory-shader/src/gfx10/opcodes.rs`:4 — Copyright notice naming a holder other than the repository owner

### Keyword matches

#### Keyword match (global list) (`KW-GLOBAL`) — 18 findings

> **Legal context:** No specific DMCA provision; such terms can accompany material distributed without the right holder's permission, which 17 U.S.C. §106 reserves to the holder.

> **Common remediation:** If the referenced material belongs to someone else, confirm that it is distributed with permission.

[About this rule](../../docs/methodology.md#kw-global)

- `.gitignore`:2 — Matched keyword "proprietary"
- `LICENSE`:65 — Matched keyword "proprietary"
- `LICENSE`:670 — Matched keyword "proprietary"
- `LICENSE`:671 — Matched keyword "proprietary"
- `crates/victory-gpu/src/port_descriptors.rs`:95 — Matched keyword "leaked"
- `crates/victory-gpu/src/port_descriptors.rs`:168 — Matched keyword "leaked"
- `crates/victory-gpu/src/port_descriptors.rs`:395 — Matched keyword "leaked"
- `crates/victory-hle/src/modules/xasync.rs`:1083 — Matched keyword "leaked"
- `crates/victory-loader/src/keyboard_events.rs`:60 — Matched keyword "leaked"
- `crates/victory-loader/src/near.rs`:41 — Matched keyword "leaked"
- `crates/victory-loader/src/recording_threads.rs`:1154 — Matched keyword "leaked"
- `crates/victory-loader/src/replay.rs`:56 — Matched keyword "leaked"
- `crates/victory-loader/src/replay.rs`:100 — Matched keyword "leaked"
- `crates/victory-loader/src/thunks.rs`:37 — Matched keyword "leaked"
- `crates/victory-loader/src/thunks.rs`:134 — Matched keyword "leaked"
- `crates/victory-loader/src/tls.rs`:154 — Matched keyword "leaked"
- `crates/victory-loader/src/tls.rs`:161 — Matched keyword "leaked"
- `docs/STABILITY-RETROSPECTIVE-STAGES-1-39.md`:135 — Matched keyword "proprietary"

#### Keyword match (supply-your-own-copy instructions) (`KW-OWNCOPY`) — 3 findings

> **Legal context:** 17 U.S.C. §106 (reproduction and distribution of the game files) and §512(c) notice-and-takedown, as applied by GitHub's DMCA Takedown Policy.

> **Common remediation:** If the project only works with one specific copyrighted game build, documenting where its files come from is commonly reviewed together with the rest of the README.

[About this rule](../../docs/methodology.md#kw-owncopy)

- `README.md`:76 — Matched keyword "your own dump"
- `README.md`:89 — Matched keyword "your own dump"
- `victory.example.toml`:7 — Matched keyword "your own dump"

#### Keyword match (game and publisher names) (`KW-PORTWATCH`) — 60 findings

> **Legal context:** 17 U.S.C. §106 reserves reproduction, derivative works and distribution to the right holder; §512(c) is the notice-and-takedown process GitHub applies. Names themselves are trademark matters, outside the DMCA.

> **Common remediation:** If the referenced material belongs to someone else, confirm that it is distributed with permission.

[About this rule](../../docs/methodology.md#kw-portwatch)

- Matched keyword "GTA6" in 1 of the last 100 commit messages (latest 5a95bf4)
- Matched keyword "Vice City" in 1 of the last 100 commit messages (latest 273e25d)
- `.claude/session-summary.md`:20 — Matched keyword "Vice City"
- `README.md`:661 — Matched keyword "Vice City"
- `THIRD-PARTY.md`:34 — Matched keyword "GTA VI"
- `apps/victory/src/run.rs`:449 — Matched keyword "Grand Theft Auto"
- `apps/victory/src/run.rs`:987 — Matched keyword "Grand Theft Auto"
- `config/mods-catalog.json`:470 — Matched keyword "GTA6"
- `config/mods-catalog.json`:471 — Matched keyword "GTA6"
- `config/mods-catalog.json`:486 — Matched keyword "GTA6"
- `config/mods-catalog.json`:511 — Matched keyword "GTA6"
- `config/mods-catalog.json`:512 — Matched keyword "GTA6"
- `config/mods-catalog.json`:531 — Matched keyword "Vice City"
- `config/mods-catalog.json`:534 — Matched keyword "GTA6"
- `config/mods-catalog.json`:536 — Matched keyword "GTA6"
- `config/mods-catalog.json`:619 — Matched keyword "GTA VI"
- `config/mods-catalog.json`:807 — Matched keyword "Vice City"
- `config/mods-catalog.json`:808 — Matched keyword "Vice City"
- `config/mods-catalog.json`:1107 — Matched keyword "Vice City"
- `config/native-keys.default.txt`:1 — Matched keyword "GTA VI"
- `crates/victory-gpu/src/compose.rs`:3 — Matched keyword "Grand Theft Auto"
- `crates/victory-gpu/src/queue.rs`:965 — Matched keyword "GTA VI"
- `crates/victory-hle/src/modules/files.rs`:88 — Matched keyword "GTA6"
- `crates/victory-hle/src/modules/lifecycle.rs`:439 — Matched keyword "Grand Theft Auto"
- `crates/victory-hle/src/modules/xmem.rs`:216 — Matched keyword "Grand Theft Auto"
- `crates/victory-hle/src/modules/xmem.rs`:1054 — Matched keyword "Grand Theft Auto"
- `crates/victory-loader/src/frame_rate.rs`:2 — Matched keyword "Grand Theft Auto"
- `docs/ARCHITECTURE-PERF.md`:6348 — Matched keyword "GTA VI"
- `docs/ARCHITECTURE-PERF.md`:6638 — Matched keyword "Vice City"
- `docs/INVESTIGATION-MAIN-REGRESSIONS-2026-12-09.md`:230 — Matched keyword "Vice City"
- `docs/STABILITY-RETROSPECTIVE-STAGES-1-39.md`:135 — Matched keyword "Rockstar"
- `launcher/tests/test_benchmark.py`:196 — Matched keyword "GTA VI"
- `launcher/tests/test_mods.py`:136 — Matched keyword "GTA6"
- `launcher/tests/test_mods.py`:154 — Matched keyword "GTA6"
- `launcher/tests/test_mods.py`:160 — Matched keyword "GTA6"
- `launcher/tests/test_run_conf.py`:74 — Matched keyword "GTA6"
- `launcher/tests/test_run_conf.py`:92 — Matched keyword "GTA6"
- `launcher/tests/test_run_conf.py`:159 — Matched keyword "GTA VI"
- `launcher/tests/test_run_conf.py`:160 — Matched keyword "GTA VI"
- `launcher/tests/test_run_conf.py`:196 — Matched keyword "GTA6"
- `launcher/tests/test_run_conf.py`:231 — Matched keyword "GTA6"
- `launcher/tests/test_run_conf.py`:244 — Matched keyword "GTA6"
- `launcher/tests/test_run_conf.py`:305 — Matched keyword "GTA6"
- `launcher/victory_launcher/core/mods_catalog.json`:470 — Matched keyword "GTA6"
- `launcher/victory_launcher/core/mods_catalog.json`:471 — Matched keyword "GTA6"
- `launcher/victory_launcher/core/mods_catalog.json`:486 — Matched keyword "GTA6"
- `launcher/victory_launcher/core/mods_catalog.json`:511 — Matched keyword "GTA6"
- `launcher/victory_launcher/core/mods_catalog.json`:512 — Matched keyword "GTA6"
- `launcher/victory_launcher/core/mods_catalog.json`:531 — Matched keyword "Vice City"
- `launcher/victory_launcher/core/mods_catalog.json`:534 — Matched keyword "GTA6"
- … and 10 more occurrences

---
Generated by [VIgil](../../README.md) — Verification & Integrity Guard for Intellectual Licensing. The history of this report is the git history of this file.
