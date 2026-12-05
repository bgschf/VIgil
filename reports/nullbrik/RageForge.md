# nullbrik/RageForge

Analyzed commit: `97e8484` (2026-12-05) · Branch: `main` · Detected license: GNU Lesser General Public License v3.0 (LGPL-3.0)

> Notice: automated static analysis. This report describes signals that were found; it is not a judgment about legality and not legal advice. Legal references are general context about U.S. law, not an assessment of this repository.
> Methodology: [docs/methodology.md](../../docs/methodology.md)

## Summary

| Category | Status |
|---|---|
| Project license | Nothing found |
| DMCA notice history | Nothing found |
| Commonly protected file types | Nothing found |
| Circumvention-related indicators | 5 findings |
| Embedded third-party code | 14 findings |
| Keyword matches | 1346 findings |
| Copied snippets | Not evaluated |
| Dependency licenses | Not evaluated |
| Subjective analysis (fair use, etc.) | Not evaluated |

## Details

### Project license

#### Detected project license (`LIC-INFO`) — informational

> **Legal context:** 17 U.S.C. §106 gives the copyright holder exclusive rights; a license grants others permission to use the work under stated terms.

[About this rule](../../docs/methodology.md#lic-info)

- `COPYING` — Detected license: GNU Lesser General Public License v3.0 (LGPL-3.0)

### Circumvention-related indicators

#### Circumvention-related term or key format (`CIRC-KEYWORD`) — 5 findings

> **Legal context:** 17 U.S.C. §1201(a)(2) and §1201(b)(1) concern offering or trafficking in technology primarily designed to circumvent technological protection measures. The periodic exemptions adopted under §1201(a)(1)(C) cover only the act of circumvention, not distributing such technology; a few narrow statutory provisions (for example §1201(f) on interoperability) treat specific cases differently.

> **Common remediation:** If the code or text is designed to bypass a technological protection measure, maintainers commonly remove it from the repository and from its git history.

[About this rule](../../docs/methodology.md#circ-keyword)

- `RageForge.Gta6/Model/ShadingModelNames.cs`:9 — Matched pattern "crack"
- `RageForge.Gta6/Model/ShadingModelNames.cs`:52 — Matched pattern "crack"
- `RageForge.Gta6/Model/ShadingModelNames.cs`:64 — Matched pattern "crack"
- `RageForge.Gta6/Model/ShadingModels.cs`:72 — Matched pattern "crack"
- `RageForge.Gta6/World/SurfaceInference.cs`:119 — Matched pattern "crack"

### Embedded third-party code

#### Copyright notice naming another holder (`VENDOR-COPYRIGHT`) — 14 findings

> **Legal context:** 17 U.S.C. §1202 protects the integrity of copyright management information, such as copyright notices, against removal or alteration.

> **Common remediation:** If the file came from another project, keep its original notice intact and include that project's license text.

[About this rule](../../docs/methodology.md#vendor-copyright)

- `Directory.Build.props`:10 — Copyright notice naming a holder other than the repository owner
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

#### Keyword match (game and publisher names) (`KW-PORTWATCH`) — 1340 findings

> **Legal context:** 17 U.S.C. §106 reserves reproduction, derivative works and distribution to the right holder; §512(c) is the notice-and-takedown process GitHub applies. Names themselves are trademark matters, outside the DMCA.

> **Common remediation:** If the referenced material belongs to someone else, confirm that it is distributed with permission.

[About this rule](../../docs/methodology.md#kw-portwatch)

- Matched keyword "GTA VI" in 5 of the last 100 commit messages (latest 1009833)
- Matched keyword "GTA6" in 10 of the last 100 commit messages (latest ce95833)
- Matched keyword "GTA6" in repository topics
- Matched keyword "GTAVI" in repository topics
- Matched keyword "RAGE engine" in repository description
- Matched keyword "Rockstar" in repository description
- `CONTRIBUTING.md`:21 — Matched keyword "GTA6"
- `LEGAL.md`:5 — Matched keyword "RAGE engine"
- `LEGAL.md`:5 — Matched keyword "Rockstar"
- `LEGAL.md`:5 — Matched keyword "Take-Two"
- `LEGAL.md`:34 — Matched keyword "Rockstar"
- `README.md`:3 — Matched keyword "RAGE engine"
- `README.md`:4 — Matched keyword "Grand Theft Auto"
- `README.md`:13 — Matched keyword "GTA VI"
- `README.md`:26 — Matched keyword "GTA VI"
- `README.md`:66 — Matched keyword "GTA VI"
- `README.md`:88 — Matched keyword "GTA VI"
- `README.md`:103 — Matched keyword "GTA VI"
- `README.md`:138 — Matched keyword "GTA VI"
- `README.md`:156 — Matched keyword "Rockstar"
- `README.md`:156 — Matched keyword "Take-Two"
- `README.md`:167 — Matched keyword "GTA VI"
- `RageForge.Cli/AnimCommands.cs`:3 — Matched keyword "GTA6"
- `RageForge.Cli/AnimCommands.cs`:4 — Matched keyword "GTA6"
- `RageForge.Cli/AnimCommands.cs`:5 — Matched keyword "GTA6"
- `RageForge.Cli/AnimCommands.cs`:23 — Matched keyword "GTA6"
- `RageForge.Cli/AudioCommands.cs`:8 — Matched keyword "GTA6"
- `RageForge.Cli/AudioCommands.cs`:9 — Matched keyword "GTA6"
- `RageForge.Cli/AudioCommands.cs`:10 — Matched keyword "GTA6"
- `RageForge.Cli/AudioCommands.cs`:11 — Matched keyword "GTA6"
- `RageForge.Cli/AudioCommands.cs`:12 — Matched keyword "GTA6"
- `RageForge.Cli/AudioCommands.cs`:13 — Matched keyword "GTA6"
- `RageForge.Cli/AudioCommands.cs`:57 — Matched keyword "GTA6"
- `RageForge.Cli/EnvironmentCommands.Env.cs`:5 — Matched keyword "GTA6"
- `RageForge.Cli/EnvironmentCommands.Env.cs`:6 — Matched keyword "GTA6"
- `RageForge.Cli/EnvironmentCommands.Inland.cs`:4 — Matched keyword "GTA6"
- `RageForge.Cli/EnvironmentCommands.Inland.cs`:5 — Matched keyword "GTA6"
- `RageForge.Cli/EnvironmentCommands.Ocean.cs`:5 — Matched keyword "GTA6"
- `RageForge.Cli/EnvironmentCommands.Ocean.cs`:6 — Matched keyword "GTA6"
- `RageForge.Cli/EnvironmentCommands.Particles.cs`:4 — Matched keyword "GTA6"
- `RageForge.Cli/EnvironmentCommands.Particles.cs`:5 — Matched keyword "GTA6"
- `RageForge.Cli/EnvironmentCommands.Probes.cs`:4 — Matched keyword "GTA6"
- `RageForge.Cli/EnvironmentCommands.Probes.cs`:5 — Matched keyword "GTA6"
- `RageForge.Cli/EnvironmentCommands.Shapes.cs`:5 — Matched keyword "GTA6"
- `RageForge.Cli/EnvironmentCommands.Shapes.cs`:6 — Matched keyword "GTA6"
- `RageForge.Cli/EnvironmentCommands.Timecycle.cs`:4 — Matched keyword "GTA6"
- `RageForge.Cli/EnvironmentCommands.Timecycle.cs`:5 — Matched keyword "GTA6"
- `RageForge.Cli/EnvironmentCommands.Water.cs`:5 — Matched keyword "GTA6"
- `RageForge.Cli/EnvironmentCommands.Water.cs`:6 — Matched keyword "GTA6"
- `RageForge.Cli/EnvironmentCommands.cs`:5 — Matched keyword "GTA6"
- … and 1290 more occurrences

---
Generated by [VIgil](../../README.md) — Verification & Integrity Guard for Intellectual Licensing. The history of this report is the git history of this file.
