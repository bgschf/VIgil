# HolyRoses/gta6-explorer

Analyzed commit: `bbe8d5b` (2026-12-15) · Branch: `main` · Detected license: MIT License (MIT)

> Notice: automated static analysis. This report describes signals that were found; it is not a judgment about legality and not legal advice. Legal references are general context about U.S. law, not an assessment of this repository.
> Methodology: [docs/methodology.md](../../docs/methodology.md)

## Summary

| Category | Status |
|---|---|
| Project license | Nothing found |
| DMCA notice history | Nothing found |
| Commonly protected file types | Nothing found |
| Circumvention-related indicators | Nothing found |
| Embedded third-party code | 20 findings |
| Keyword matches | 296 findings |
| Copied snippets | Not evaluated |
| Dependency licenses | Not evaluated |
| Subjective analysis (fair use, etc.) | Not evaluated |

## Details

### Project license

#### Detected project license (`LIC-INFO`) — informational

> **Legal context:** 17 U.S.C. §106 gives the copyright holder exclusive rights; a license grants others permission to use the work under stated terms.

[About this rule](../../docs/methodology.md#lic-info)

- `LICENSE` — Detected license: MIT License (MIT)

### Embedded third-party code

#### Copyright notice naming another holder (`VENDOR-COPYRIGHT`) — 15 findings

> **Legal context:** 17 U.S.C. §1202 protects the integrity of copyright management information, such as copyright notices, against removal or alteration.

> **Common remediation:** If the file came from another project, keep its original notice intact and include that project's license text.

[About this rule](../../docs/methodology.md#vendor-copyright)

- `LICENSES/bc7decomp-MIT.txt`:3 — Copyright notice naming a holder other than the repository owner
- `LICENSES/bcdec-MIT.txt`:6 — Copyright notice naming a holder other than the repository owner
- `LICENSES/bcpack-rs-MIT.txt`:3 — Copyright notice naming a holder other than the repository owner
- `LICENSES/bcpack-rs-THIRD_PARTY_NOTICES.md`:14 — Copyright notice naming a holder other than the repository owner
- `LICENSES/forge9-MIT.txt`:3 — Copyright notice naming a holder other than the repository owner
- `THIRD_PARTY_NOTICES.md`:8 — Copyright notice naming a holder other than the repository owner
- `gta6x/bc/bc7.py`:4 — Copyright notice naming a holder other than the repository owner
- `gta6x/bc/bcpack/decoder.py`:7 — Copyright notice naming a holder other than the repository owner
- `gta6x/bc/bcpack/rans_fast.py`:6 — Copyright notice naming a holder other than the repository owner
- `gta6x/bc/bcpack/tables.py`:3 — Copyright notice naming a holder other than the repository owner
- `gta6x/bc/tables/bc7.py`:3 — Copyright notice naming a holder other than the repository owner
- `gta6x/rpf9.py`:6 — Copyright notice naming a holder other than the repository owner
- `gta6x/rpf9_crypto.py`:3 — Copyright notice naming a holder other than the repository owner
- `gta6x/rpf9_payload.py`:5 — Copyright notice naming a holder other than the repository owner
- `tests/data/bcpack_synthetic_v1/licenses/THIRD_PARTY_NOTICES.md`:14 — Copyright notice naming a holder other than the repository owner

#### License file in a subdirectory (`VENDOR-LICENSE`) — 5 findings

> **Legal context:** 17 U.S.C. §106 and the bundled code's own license, which usually requires keeping its license text; terms and conditions for use of a work are copyright management information under §1202(c)(6).

> **Common remediation:** If the bundled code's license requires attribution, keep this file with the code and mention it in the project's documentation.

[About this rule](../../docs/methodology.md#vendor-license)

- `tests/data/bcpack_synthetic_v1/LICENSE` — A license or notice file outside the repository root, which usually indicates bundled third-party code.
- `tests/data/bcpack_synthetic_v1/licenses/LICENSE-APACHE` — A license or notice file outside the repository root, which usually indicates bundled third-party code.
- `tests/data/bcpack_synthetic_v1/licenses/LICENSE-MIT` — A license or notice file outside the repository root, which usually indicates bundled third-party code.
- `tests/data/bcpack_synthetic_v1/licenses/LICENSE-bcdec` — A license or notice file outside the repository root, which usually indicates bundled third-party code.
- `tests/data/bcpack_synthetic_v1/licenses/LICENSE-gta6x` — A license or notice file outside the repository root, which usually indicates bundled third-party code.

### Keyword matches

#### Keyword match (game and publisher names) (`KW-PORTWATCH`) — 296 findings

> **Legal context:** 17 U.S.C. §106 reserves reproduction, derivative works and distribution to the right holder; §512(c) is the notice-and-takedown process GitHub applies. Names themselves are trademark matters, outside the DMCA.

> **Common remediation:** If the referenced material belongs to someone else, confirm that it is distributed with permission.

[About this rule](../../docs/methodology.md#kw-portwatch)

- Matched keyword "GTA VI" in 1 of the last 1 commit messages (latest bbe8d5b)
- Matched keyword "GTA VI" in repository description
- `.gitignore`:67 — Matched keyword "GTA6"
- `.gitignore`:68 — Matched keyword "GTA6"
- `.gitignore`:72 — Matched keyword "GTA6"
- `.gitignore`:73 — Matched keyword "GTA6"
- `.gitignore`:74 — Matched keyword "GTA6"
- `.gitignore`:75 — Matched keyword "GTA6"
- `.gitignore`:105 — Matched keyword "GTA6"
- `.gitignore`:106 — Matched keyword "GTA6"
- `README.md`:1 — Matched keyword "GTA VI"
- `README.md`:3 — Matched keyword "GTA VI"
- `README.md`:34 — Matched keyword "GTA6"
- `README.md`:35 — Matched keyword "GTA6"
- `README.md`:37 — Matched keyword "GTA6"
- `README.md`:157 — Matched keyword "GTA6"
- `README.md`:471 — Matched keyword "GTA6"
- `README.md`:472 — Matched keyword "GTA6"
- `README.md`:473 — Matched keyword "GTA6"
- `gta6x/__init__.py`:1 — Matched keyword "GTA VI"
- `gta6x/audio.py`:21 — Matched keyword "GTA6"
- `gta6x/browse.py`:132 — Matched keyword "Rockstar"
- `gta6x/browse.py`:260 — Matched keyword "GTA VI"
- `gta6x/browse.py`:260 — Matched keyword "Rockstar"
- `gta6x/cli.py`:6925 — Matched keyword "GTA VI"
- `gta6x/cli.py`:7149 — Matched keyword "GTA VI"
- `gta6x/cli.py`:7175 — Matched keyword "GTA6"
- `gta6x/cli.py`:7183 — Matched keyword "GTA6"
- `gta6x/cli.py`:7186 — Matched keyword "GTA6"
- `gta6x/cli.py`:7266 — Matched keyword "GTA6"
- `gta6x/data/README.md`:8 — Matched keyword "Rockstar"
- `gta6x/data/radio_catalog.json`:3 — Matched keyword "GTA VI"
- `gta6x/data/radio_catalog.json`:2971 — Matched keyword "Vice City"
- `gta6x/data/radio_catalog.json`:28813 — Matched keyword "GTAVI"
- `gta6x/data/radio_catalog.json`:32803 — Matched keyword "GTAVI"
- `gta6x/data/radio_catalog.json`:33949 — Matched keyword "Vice City"
- `gta6x/data/radio_catalog.json`:34543 — Matched keyword "Vice City"
- `gta6x/data/radio_catalog.json`:34705 — Matched keyword "Vice City"
- `gta6x/data/radio_catalog.json`:34849 — Matched keyword "Vice City"
- `gta6x/data/radio_catalog.json`:34885 — Matched keyword "Vice City"
- `gta6x/data/radio_catalog.json`:35417 — Matched keyword "Vice City"
- `gta6x/data/radio_catalog.json`:35713 — Matched keyword "Vice City"
- `gta6x/data/radio_catalog.json`:35813 — Matched keyword "Vice City"
- `gta6x/data/radio_catalog.json`:35839 — Matched keyword "Vice City"
- `gta6x/data/radio_catalog.json`:36087 — Matched keyword "Vice City"
- `gta6x/data/radio_catalog.json`:36213 — Matched keyword "Vice City"
- `gta6x/data/radio_catalog.json`:36377 — Matched keyword "Vice City"
- `gta6x/data/radio_catalog.json`:36395 — Matched keyword "Vice City"
- `gta6x/data/radio_catalog.json`:36493 — Matched keyword "Vice City"
- `gta6x/data/radio_catalog.json`:36621 — Matched keyword "Vice City"
- … and 246 more occurrences

---
Generated by [VIgil](../../README.md) — Verification & Integrity Guard for Intellectual Licensing. The history of this report is the git history of this file.
