# nullbrik/RageForge

Analyzed commit: `a1e5fc9` (2026-11-27) · Branch: `main` · Detected license: GNU Lesser General Public License v3.0 (LGPL-3.0)

> Notice: automated static analysis. This report describes signals that were found; it is not a judgment about legality and not legal advice. Legal references are general context about U.S. law, not an assessment of this repository.
> Methodology: [docs/methodology.md](../../docs/methodology.md)

## Summary

| Category | Status |
|---|---|
| Project license | Nothing found |
| DMCA notice history | Nothing found |
| Commonly protected file types | Nothing found |
| Circumvention-related indicators | Nothing found |
| Embedded third-party code | 16 findings |
| Keyword matches | 21 findings |
| Copied snippets | Not evaluated |
| Dependency licenses | Not evaluated |
| Subjective analysis (fair use, etc.) | Not evaluated |

## Details

### Project license

#### Detected project license (`LIC-INFO`) — informational

> **Legal context:** 17 U.S.C. §106 gives the copyright holder exclusive rights; a license grants others permission to use the work under stated terms.

[About this rule](../../docs/methodology.md#lic-info)

- `COPYING` — Detected license: GNU Lesser General Public License v3.0 (LGPL-3.0)

### Embedded third-party code

#### Copyright notice naming another holder (`VENDOR-COPYRIGHT`) — 16 findings

> **Legal context:** 17 U.S.C. §1202 protects the integrity of copyright management information, such as copyright notices, against removal or alteration.

> **Common remediation:** If the file came from another project, keep its original notice intact and include that project's license text.

[About this rule](../../docs/methodology.md#vendor-copyright)

- `Directory.Build.props`:10 — Copyright notice naming a holder other than the repository owner
- `THIRD_PARTY_NOTICES.md`:25 — Copyright notice naming a holder other than the repository owner
- `licenses/ANGLE-LICENSE.txt`:1 — Copyright notice naming a holder other than the repository owner
- `licenses/Avalonia-LICENSE.txt`:3 — Copyright notice naming a holder other than the repository owner
- `licenses/CommunityToolkit-LICENSE.txt`:3 — Copyright notice naming a holder other than the repository owner
- `licenses/Concentus-LICENSE.txt`:1 — Copyright notice naming a holder other than the repository owner
- `licenses/Inter-OFL-1.1.txt`:1 — Copyright notice naming a holder other than the repository owner
- `licenses/MicroCom-LICENSE.txt`:3 — Copyright notice naming a holder other than the repository owner
- `licenses/NAudio-LICENSE.txt`:1 — Copyright notice naming a holder other than the repository owner
- `licenses/SharpZipLib-LICENSE.txt`:1 — Copyright notice naming a holder other than the repository owner
- `licenses/SkiaSharp-HarfBuzzSharp-THIRD-PARTY-NOTICES.txt`:15 — Copyright notice naming a holder other than the repository owner
- `licenses/SkiaSharp-LICENSE.txt`:1 — Copyright notice naming a holder other than the repository owner
- `licenses/Tmds.DBus-LICENSE.txt`:1 — Copyright notice naming a holder other than the repository owner
- `licenses/dotnet-runtime-LICENSE.txt`:3 — Copyright notice naming a holder other than the repository owner
- `licenses/dotnet-runtime-THIRD-PARTY-NOTICES.txt`:14 — Copyright notice naming a holder other than the repository owner
- `licenses/silicon-rans-LICENSE.txt`:3 — Copyright notice naming a holder other than the repository owner

### Keyword matches

#### Keyword match (global list) (`KW-GLOBAL`) — 6 findings

> **Legal context:** No specific DMCA provision; such terms can accompany material distributed without the right holder's permission, which 17 U.S.C. §106 reserves to the holder.

> **Common remediation:** If the referenced material belongs to someone else, confirm that it is distributed with permission.

[About this rule](../../docs/methodology.md#kw-global)

- `COPYING`:65 — Matched keyword "proprietary"
- `COPYING`:670 — Matched keyword "proprietary"
- `COPYING`:671 — Matched keyword "proprietary"
- `LEGAL.md`:32 — Matched keyword "leaked"
- `LEGAL.md`:44 — Matched keyword "proprietary"
- `licenses/SkiaSharp-HarfBuzzSharp-THIRD-PARTY-NOTICES.txt`:1811 — Matched keyword "proprietary"

#### Keyword match (game and publisher names) (`KW-PORTWATCH`) — 15 findings

> **Legal context:** 17 U.S.C. §106 reserves reproduction, derivative works and distribution to the right holder; §512(c) is the notice-and-takedown process GitHub applies. Names themselves are trademark matters, outside the DMCA.

> **Common remediation:** If the referenced material belongs to someone else, confirm that it is distributed with permission.

[About this rule](../../docs/methodology.md#kw-portwatch)

- Matched keyword "GTA6" in repository topics
- Matched keyword "GTAVI" in repository topics
- Matched keyword "RAGE engine" in repository description
- Matched keyword "Rockstar" in repository description
- `LEGAL.md`:5 — Matched keyword "RAGE engine"
- `LEGAL.md`:5 — Matched keyword "Rockstar"
- `LEGAL.md`:5 — Matched keyword "Take-Two"
- `LEGAL.md`:34 — Matched keyword "Rockstar"
- `README.md`:3 — Matched keyword "Grand Theft Auto"
- `README.md`:3 — Matched keyword "RAGE engine"
- `README.md`:137 — Matched keyword "Rockstar"
- `README.md`:137 — Matched keyword "Take-Two"
- `docs/RPF9.md`:1 — Matched keyword "GTA VI"
- `docs/RPF9.md`:15 — Matched keyword "GTA VI"
- `src/RageForge.Cli/UserCommands.cs`:37 — Matched keyword "RAGE engine"

---
Generated by [VIgil](../../README.md) — Verification & Integrity Guard for Intellectual Licensing. The history of this report is the git history of this file.
