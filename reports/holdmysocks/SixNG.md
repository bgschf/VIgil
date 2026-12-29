# holdmysocks/SixNG

Analyzed commit: `a9159d2` (2026-12-28) · Branch: `master` · Detected license: GNU General Public License v3.0 (GPL-3.0)

> Notice: automated static analysis. This report describes signals that were found; it is not a judgment about legality and not legal advice. Legal references are general context about U.S. law, not an assessment of this repository.
> Methodology: [docs/methodology.md](../../docs/methodology.md)

## Summary

| Category | Status |
|---|---|
| Project license | Nothing found |
| DMCA notice history | Nothing found |
| Commonly protected file types | Nothing found |
| Circumvention-related indicators | 14 findings |
| Embedded third-party code | 1 finding |
| Keyword matches | 88 findings |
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

#### Circumvention-related term or key format (`CIRC-KEYWORD`) — 14 findings

> **Legal context:** 17 U.S.C. §1201(a)(2) and §1201(b)(1) concern offering or trafficking in technology primarily designed to circumvent technological protection measures. The periodic exemptions adopted under §1201(a)(1)(C) cover only the act of circumvention, not distributing such technology; a few narrow statutory provisions (for example §1201(f) on interoperability) treat specific cases differently.

> **Common remediation:** If the code or text is designed to bypass a technological protection measure, maintainers commonly remove it from the repository and from its git history.

[About this rule](../../docs/methodology.md#circ-keyword)

- `crates/sixng-core/src/export.rs`:2942 — Matched pattern "crack"
- `crates/sixng-core/src/export.rs`:2952 — Matched pattern "crack"
- `crates/sixng-core/src/material.rs`:49 — Matched pattern "crack"
- `crates/sixng-core/src/material.rs`:393 — Matched pattern "crack"
- `crates/sixng-core/src/material.rs`:394 — Matched pattern "crack"
- `crates/sixng-core/src/material.rs`:395 — Matched pattern "crack"
- `crates/sixng-core/src/material.rs`:396 — Matched pattern "crack"
- `crates/sixng-core/src/surface.rs`:234 — Matched pattern "crack"
- `crates/sixng-core/src/surface.rs`:251 — Matched pattern "crack"
- `crates/sixng-core/src/surface.rs`:651 — Matched pattern "crack"
- `crates/sixng-core/src/vehlivery.rs`:379 — Matched pattern "crack"
- `crates/sixng-core/src/vehstickers.rs`:108 — Matched pattern "crack"
- `crates/sixng-core/src/vehstickers.rs`:162 — Matched pattern "crack"
- `crates/sixng-core/src/vehstickers.rs`:1098 — Matched pattern "crack"

### Embedded third-party code

#### Copyright notice naming another holder (`VENDOR-COPYRIGHT`) — 1 finding

> **Legal context:** 17 U.S.C. §1202 protects the integrity of copyright management information, such as copyright notices, against removal or alteration.

> **Common remediation:** If the file came from another project, keep its original notice intact and include that project's license text.

[About this rule](../../docs/methodology.md#vendor-copyright)

- `THIRD_PARTY_NOTICES.md`:11 — Copyright notice naming a holder other than the repository owner

### Keyword matches

#### Keyword match (global list) (`KW-GLOBAL`) — 40 findings

> **Legal context:** No specific DMCA provision; such terms can accompany material distributed without the right holder's permission, which 17 U.S.C. §106 reserves to the holder.

> **Common remediation:** If the referenced material belongs to someone else, confirm that it is distributed with permission.

[About this rule](../../docs/methodology.md#kw-global)

- `LICENSE`:65 — Matched keyword "proprietary"
- `LICENSE`:670 — Matched keyword "proprietary"
- `LICENSE`:671 — Matched keyword "proprietary"
- `crates/sixng-core/src/bodyshape.rs`:1832 — Matched keyword "leaked"
- `crates/sixng-core/src/bodyshape.rs`:1834 — Matched keyword "leaked"
- `crates/sixng-core/src/fabric.rs`:461 — Matched keyword "leaked"
- `crates/sixng-core/src/fabric.rs`:462 — Matched keyword "leaked"
- `crates/sixng-core/src/fabric.rs`:463 — Matched keyword "leaked"
- `crates/sixng-core/src/fabric.rs`:2490 — Matched keyword "leaked"
- `crates/sixng-core/src/fabric.rs`:2491 — Matched keyword "leaked"
- `crates/sixng-core/src/fabric.rs`:2492 — Matched keyword "leaked"
- `crates/sixng-core/src/haircards.rs`:3228 — Matched keyword "leaked"
- `crates/sixng-core/src/hairlink.rs`:275 — Matched keyword "leaked"
- `crates/sixng-core/src/hairlink.rs`:276 — Matched keyword "leaked"
- `crates/sixng-core/src/hairlink.rs`:279 — Matched keyword "leaked"
- `crates/sixng-core/src/hairlink.rs`:350 — Matched keyword "leaked"
- `crates/sixng-core/src/hairlink.rs`:351 — Matched keyword "leaked"
- `crates/sixng-core/src/hairlink.rs`:354 — Matched keyword "leaked"
- `crates/sixng-core/src/names.rs`:402 — Matched keyword "leaked"
- `crates/sixng-core/src/names.rs`:403 — Matched keyword "leaked"
- `crates/sixng-core/src/names.rs`:404 — Matched keyword "leaked"
- `crates/sixng-core/src/pedtint.rs`:438 — Matched keyword "leaked"
- `crates/sixng-core/src/pedtint.rs`:439 — Matched keyword "leaked"
- `crates/sixng-core/src/pedtint.rs`:440 — Matched keyword "leaked"
- `crates/sixng-core/src/shops.rs`:1464 — Matched keyword "leaked"
- `crates/sixng-core/src/shops.rs`:1467 — Matched keyword "leaked"
- `crates/sixng-core/src/shops.rs`:1473 — Matched keyword "leaked"
- `crates/sixng-core/src/shops.rs`:1620 — Matched keyword "leaked"
- `crates/sixng-core/src/shops.rs`:1623 — Matched keyword "leaked"
- `crates/sixng-core/src/shops.rs`:1625 — Matched keyword "leaked"
- `crates/sixng-core/src/skinoverlay.rs`:467 — Matched keyword "leaked"
- `crates/sixng-core/src/skinoverlay.rs`:468 — Matched keyword "leaked"
- `crates/sixng-core/src/skinoverlay.rs`:469 — Matched keyword "leaked"
- `crates/sixng-core/src/skinoverlay.rs`:568 — Matched keyword "leaked"
- `crates/sixng-core/src/skinoverlay.rs`:569 — Matched keyword "leaked"
- `crates/sixng-core/src/skinoverlay.rs`:570 — Matched keyword "leaked"
- `crates/sixng-core/src/ttpf.rs`:554 — Matched keyword "leaked"
- `crates/sixng-core/src/ttpf.rs`:555 — Matched keyword "leaked"
- `crates/sixng-core/src/ttpf.rs`:556 — Matched keyword "leaked"
- `crates/sixng-core/src/wardrobe.rs`:840 — Matched keyword "leaked"

#### Keyword match (game and publisher names) (`KW-PORTWATCH`) — 48 findings

> **Legal context:** 17 U.S.C. §106 reserves reproduction, derivative works and distribution to the right holder; §512(c) is the notice-and-takedown process GitHub applies. Names themselves are trademark matters, outside the DMCA.

> **Common remediation:** If the referenced material belongs to someone else, confirm that it is distributed with permission.

[About this rule](../../docs/methodology.md#kw-portwatch)

- Matched keyword "GTA VI" in repository description
- `README.md`:7 — Matched keyword "GTA VI"
- `README.md`:98 — Matched keyword "GTA VI"
- `README.md`:233 — Matched keyword "GTA6"
- `THIRD_PARTY_NOTICES.md`:176 — Matched keyword "GTA6"
- `THIRD_PARTY_NOTICES.md`:178 — Matched keyword "GTA6"
- `THIRD_PARTY_NOTICES.md`:179 — Matched keyword "GTA6"
- `THIRD_PARTY_NOTICES.md`:184 — Matched keyword "GTA6"
- `assets/logo/sixng_banner.svg`:28 — Matched keyword "GTA VI"
- `crates/sixng-cli/src/main.rs`:19 — Matched keyword "GTA VI"
- `crates/sixng-cli/src/main.rs`:1379 — Matched keyword "GTA VI"
- `crates/sixng-cli/src/main.rs`:1768 — Matched keyword "GTA6"
- `crates/sixng-cli/src/main.rs`:2389 — Matched keyword "GTA VI"
- `crates/sixng-core/src/carparks.rs`:4 — Matched keyword "GTA VI"
- `crates/sixng-core/src/elevators.rs`:4 — Matched keyword "GTA VI"
- `crates/sixng-core/src/enum_values.txt`:6 — Matched keyword "GTA6"
- `crates/sixng-core/src/gameshapes.rs`:1 — Matched keyword "GTA VI"
- `crates/sixng-core/src/lib.rs`:1 — Matched keyword "GTA VI"
- `crates/sixng-core/src/lights.rs`:206 — Matched keyword "GTA VI"
- `crates/sixng-core/src/meta7a.rs`:187 — Matched keyword "GTA VI"
- `crates/sixng-core/src/movenet.rs`:67 — Matched keyword "GTA VI"
- `crates/sixng-core/src/names.rs`:34 — Matched keyword "GTA6"
- `crates/sixng-core/src/names.rs`:115 — Matched keyword "GTA VI"
- `crates/sixng-core/src/names.rs`:324 — Matched keyword "GTA6"
- `crates/sixng-core/src/names.rs`:416 — Matched keyword "GTA6"
- `crates/sixng-core/src/names.rs`:443 — Matched keyword "GTA6"
- `crates/sixng-core/src/names.rs`:446 — Matched keyword "GTA6"
- `crates/sixng-core/src/names.rs`:503 — Matched keyword "GTA6"
- `crates/sixng-core/src/outfit.rs`:1673 — Matched keyword "GTA VI"
- `crates/sixng-core/src/rpf9.rs`:1 — Matched keyword "GTA VI"
- `crates/sixng-core/src/vehexport.rs`:162 — Matched keyword "GTA VI"
- `crates/sixng-core/src/vehexport.rs`:529 — Matched keyword "GTA VI"
- `crates/sixng-core/src/vehplates.rs`:1 — Matched keyword "GTA VI"
- `crates/sixng-core/src/vehplates.rs`:88 — Matched keyword "GTA VI"
- `crates/sixng-core/src/vehplates.rs`:104 — Matched keyword "GTA VI"
- `crates/sixng-gui/src/map3d.rs`:208 — Matched keyword "Rockstar"
- `crates/sixng-gui/src/map3d.rs`:211 — Matched keyword "Rockstar"
- `crates/sixng-gui/src/model_view.rs`:11038 — Matched keyword "GTA VI"
- `crates/sixng-gui/src/model_view.rs`:13252 — Matched keyword "GTA VI"
- `crates/sixng-gui/src/model_view.rs`:13660 — Matched keyword "GTA VI"
- `crates/sixng-gui/src/model_view.rs`:13681 — Matched keyword "GTA VI"
- `crates/sixng-gui/src/model_view.rs`:24196 — Matched keyword "Rockstar"
- `crates/sixng-gui/src/pages.rs`:327 — Matched keyword "GTA VI"
- `crates/sixng-gui/src/render3d.rs`:3763 — Matched keyword "GTA VI"
- `scripts/blender_helper_constraints.py`:13 — Matched keyword "GTA VI"
- `scripts/blender_rigify.py`:168 — Matched keyword "GTA VI"
- `scripts/tests/test_blender_helper_constraints.py`:12 — Matched keyword "GTA VI"
- `scripts/tests/test_blender_simplify_armature.py`:13 — Matched keyword "GTA VI"

---
Generated by [VIgil](../../README.md) — Verification & Integrity Guard for Intellectual Licensing. The history of this report is the git history of this file.
