# edupode/anyxboxseries

Analyzed commit: `a77f33a` (2027-01-01) · Branch: `main` · Detected license: GNU General Public License v3.0 (GPL-3.0)

> Notice: automated static analysis. This report describes signals that were found; it is not a judgment about legality and not legal advice. Legal references are general context about U.S. law, not an assessment of this repository.
> Methodology: [docs/methodology.md](../../docs/methodology.md)

## Summary

| Category | Status |
|---|---|
| Project license | Nothing found |
| DMCA notice history | Nothing found |
| Commonly protected file types | 46 findings |
| Circumvention-related indicators | 8 findings |
| Embedded third-party code | 12 findings |
| Keyword matches | 242 findings |
| Copied snippets | Not evaluated |
| Dependency licenses | Not evaluated |
| Subjective analysis (fair use, etc.) | Not evaluated |

## Details

### Project license

#### Detected project license (`LIC-INFO`) — informational

> **Legal context:** 17 U.S.C. §106 gives the copyright holder exclusive rights; a license grants others permission to use the work under stated terms.

[About this rule](../../docs/methodology.md#lic-info)

- `LICENSE` — Detected license: GNU General Public License v3.0 (GPL-3.0)

### Commonly protected file types

#### Audio or video file (`ASSET-MEDIA`) — 16 findings

> **Legal context:** 17 U.S.C. §106 gives copyright holders exclusive rights to reproduce and distribute their works; on GitHub these rights are usually enforced through §512(c) notices.

> **Common remediation:** If the file is not original or openly licensed, remove it from the repository and from its git history; otherwise document its source and license next to it.

[About this rule](../../docs/methodology.md#asset-media)

- `Old/NetRumble-Windows/assets/audio/Asteroid/Asteroid_Touch.wav` — Audio or video file (matched by extension)
- `Old/NetRumble-Windows/assets/audio/Explosion/Explosion_Large.wav` — Audio or video file (matched by extension)
- `Old/NetRumble-Windows/assets/audio/Explosion/Explosion_Medium.wav` — Audio or video file (matched by extension)
- `Old/NetRumble-Windows/assets/audio/Explosion/Explosion_Shockwave.wav` — Audio or video file (matched by extension)
- `Old/NetRumble-Windows/assets/audio/Laser/Laser_Fire0.wav` — Audio or video file (matched by extension)
- `Old/NetRumble-Windows/assets/audio/Laser/Laser_Fire1.wav` — Audio or video file (matched by extension)
- `Old/NetRumble-Windows/assets/audio/Laser/Laser_Fire2.wav` — Audio or video file (matched by extension)
- `Old/NetRumble-Windows/assets/audio/Menu/Menu_Scroll.wav` — Audio or video file (matched by extension)
- `Old/NetRumble-Windows/assets/audio/Menu/Menu_Select.wav` — Audio or video file (matched by extension)
- `Old/NetRumble-Windows/assets/audio/Music/OneStepBeyond.mp3` — Audio or video file (matched by extension)
- `Old/NetRumble-Windows/assets/audio/Player/Player_Spawn.wav` — Audio or video file (matched by extension)
- `Old/NetRumble-Windows/assets/audio/PowerUp/PowerUp_Spawn.wav` — Audio or video file (matched by extension)
- `Old/NetRumble-Windows/assets/audio/PowerUp/PowerUp_Touch.wav` — Audio or video file (matched by extension)
- `Old/NetRumble-Windows/assets/audio/Rocket/Rocket.wav` — Audio or video file (matched by extension)
- `Old/NetRumble-Windows/assets/audio/Rocket/Rocket_Fire0.wav` — Audio or video file (matched by extension)
- `Old/NetRumble-Windows/assets/audio/Rocket/Rocket_Fire1.wav` — Audio or video file (matched by extension)

#### Screenshot or gameplay image (`ASSET-SCREENSHOT`) — 30 findings

> **Legal context:** 17 U.S.C. §106 gives copyright holders exclusive rights to reproduce and distribute their works; on GitHub these rights are usually enforced through §512(c) notices.

> **Common remediation:** If the image shows a third-party game, keeping it in the repository is commonly weighed against linking to or describing the result instead.

[About this rule](../../docs/methodology.md#asset-screenshot)

- `Old/NetRumble-Windows/assets/textures/Gameplay/Asteroids/Asteroid0.png` — Screenshot or gameplay image (matched by path)
- `Old/NetRumble-Windows/assets/textures/Gameplay/Asteroids/Asteroid1.png` — Screenshot or gameplay image (matched by path)
- `Old/NetRumble-Windows/assets/textures/Gameplay/Asteroids/Asteroid2.png` — Screenshot or gameplay image (matched by path)
- `Old/NetRumble-Windows/assets/textures/Gameplay/Barriers/Barrier_End.png` — Screenshot or gameplay image (matched by path)
- `Old/NetRumble-Windows/assets/textures/Gameplay/Barriers/Barrier_Horizontal.png` — Screenshot or gameplay image (matched by path)
- `Old/NetRumble-Windows/assets/textures/Gameplay/Barriers/Barrier_Vertical.png` — Screenshot or gameplay image (matched by path)
- `Old/NetRumble-Windows/assets/textures/Gameplay/Particles/Particle_Default.png` — Screenshot or gameplay image (matched by path)
- `Old/NetRumble-Windows/assets/textures/Gameplay/Particles/Particle_Smoke.png` — Screenshot or gameplay image (matched by path)
- `Old/NetRumble-Windows/assets/textures/Gameplay/Particles/Particle_Spark.png` — Screenshot or gameplay image (matched by path)
- `Old/NetRumble-Windows/assets/textures/Gameplay/PowerUps/PowerUp_DoubleLaser.png` — Screenshot or gameplay image (matched by path)
- `Old/NetRumble-Windows/assets/textures/Gameplay/PowerUps/PowerUp_Rocket.png` — Screenshot or gameplay image (matched by path)
- `Old/NetRumble-Windows/assets/textures/Gameplay/PowerUps/PowerUp_TripleLaser.png` — Screenshot or gameplay image (matched by path)
- `Old/NetRumble-Windows/assets/textures/Gameplay/Projectiles/Projectile_Laser.png` — Screenshot or gameplay image (matched by path)
- `Old/NetRumble-Windows/assets/textures/Gameplay/Projectiles/Projectile_Mine.png` — Screenshot or gameplay image (matched by path)
- `Old/NetRumble-Windows/assets/textures/Gameplay/Projectiles/Projectile_Rocket.png` — Screenshot or gameplay image (matched by path)
- `Old/NetRumble-Windows/assets/textures/Gameplay/Ships/Ship0/Ship0_Base.png` — Screenshot or gameplay image (matched by path)
- `Old/NetRumble-Windows/assets/textures/Gameplay/Ships/Ship0/Ship0_Overlay.png` — Screenshot or gameplay image (matched by path)
- `Old/NetRumble-Windows/assets/textures/Gameplay/Ships/Ship0/Ship0_Silhouette.png` — Screenshot or gameplay image (matched by path)
- `Old/NetRumble-Windows/assets/textures/Gameplay/Ships/Ship1/Ship1_Base.png` — Screenshot or gameplay image (matched by path)
- `Old/NetRumble-Windows/assets/textures/Gameplay/Ships/Ship1/Ship1_Overlay.png` — Screenshot or gameplay image (matched by path)
- `Old/NetRumble-Windows/assets/textures/Gameplay/Ships/Ship1/Ship1_Silhouette.png` — Screenshot or gameplay image (matched by path)
- `Old/NetRumble-Windows/assets/textures/Gameplay/Ships/Ship2/Ship2_Base.png` — Screenshot or gameplay image (matched by path)
- `Old/NetRumble-Windows/assets/textures/Gameplay/Ships/Ship2/Ship2_Overlay.png` — Screenshot or gameplay image (matched by path)
- `Old/NetRumble-Windows/assets/textures/Gameplay/Ships/Ship2/Ship2_Silhouette.png` — Screenshot or gameplay image (matched by path)
- `Old/NetRumble-Windows/assets/textures/Gameplay/Ships/Ship3/Ship3_Base.png` — Screenshot or gameplay image (matched by path)
- `Old/NetRumble-Windows/assets/textures/Gameplay/Ships/Ship3/Ship3_Overlay.png` — Screenshot or gameplay image (matched by path)
- `Old/NetRumble-Windows/assets/textures/Gameplay/Ships/Ship3/Ship3_Silhouette.png` — Screenshot or gameplay image (matched by path)
- `Old/NetRumble-Windows/assets/textures/Gameplay/Ships/ShipShield/ShipShield_Base.png` — Screenshot or gameplay image (matched by path)
- `Old/NetRumble-Windows/assets/textures/Gameplay/Ships/ShipShield/ShipShield_Move.png` — Screenshot or gameplay image (matched by path)
- `engine/launcher/screenshot.png` — Screenshot or gameplay image (matched by path)

### Circumvention-related indicators

#### Circumvention-related term or key format (`CIRC-KEYWORD`) — 8 findings

> **Legal context:** 17 U.S.C. §1201(a)(2) and §1201(b)(1) concern offering or trafficking in technology primarily designed to circumvent technological protection measures. The periodic exemptions adopted under §1201(a)(1)(C) cover only the act of circumvention, not distributing such technology; a few narrow statutory provisions (for example §1201(f) on interoperability) treat specific cases differently.

> **Common remediation:** If the code or text is designed to bypass a technological protection measure, maintainers commonly remove it from the repository and from its git history.

[About this rule](../../docs/methodology.md#circ-keyword)

- `trainer/catalog/README.md`:18 — Matched pattern "keygen"
- `trainer/docs/superpowers/plans/2026-12-09-julias-trainer-mod-loader.md`:81 — Matched pattern "keygen"
- `trainer/docs/superpowers/plans/2026-12-09-julias-trainer-mod-loader.md`:98 — Matched pattern "keygen"
- `trainer/launcher/SaveProgress.cs`:186 — Matched pattern "crack"
- `trainer/launcher/SaveProgressData.cs`:530 — Matched pattern "crack"
- `trainer/tools/CatalogTool.cs`:3 — Matched pattern "keygen"
- `trainer/tools/CatalogTool.cs`:34 — Matched pattern "keygen"
- `trainer/tools/CatalogTool.cs`:72 — Matched pattern "keygen"

### Embedded third-party code

#### Copyright notice naming another holder (`VENDOR-COPYRIGHT`) — 5 findings

> **Legal context:** 17 U.S.C. §1202 protects the integrity of copyright management information, such as copyright notices, against removal or alteration.

> **Common remediation:** If the file came from another project, keep its original notice intact and include that project's license text.

[About this rule](../../docs/methodology.md#vendor-copyright)

- `Old/victory/victory-fxceless-visual-comparison/crates/victory-formats/src/texture.rs`:19 — Copyright notice naming a holder other than the repository owner
- `Old/victory/victory-fxceless-visual-comparison/crates/victory-shader/src/gfx10/opcodes.rs`:4 — Copyright notice naming a holder other than the repository owner
- `engine/crates/victory-formats/src/texture.rs`:19 — Copyright notice naming a holder other than the repository owner
- `engine/crates/victory-shader/src/gfx10/opcodes.rs`:4 — Copyright notice naming a holder other than the repository owner
- `trainer/FlyingCars-LICENSE.txt`:3 — Copyright notice naming a holder other than the repository owner

#### License file in a subdirectory (`VENDOR-LICENSE`) — 7 findings

> **Legal context:** 17 U.S.C. §106 and the bundled code's own license, which usually requires keeping its license text; terms and conditions for use of a work are copyright management information under §1202(c)(6).

> **Common remediation:** If the bundled code's license requires attribution, keep this file with the code and mention it in the project's documentation.

[About this rule](../../docs/methodology.md#vendor-license)

- `Old/LICENSE` — A license or notice file outside the repository root, which usually indicates bundled third-party code.
- `Old/NetRumble-Windows/LICENSE` — A license or notice file outside the repository root, which usually indicates bundled third-party code.
- `Old/native/third_party/xbox2windows/LICENSE` — A license or notice file outside the repository root, which usually indicates bundled third-party code.
- `Old/victory/victory-fxceless-visual-comparison/LICENSE` — A license or notice file outside the repository root, which usually indicates bundled third-party code.
- `engine/LICENSE` — A license or notice file outside the repository root, which usually indicates bundled third-party code.
- `trainer/LICENSE` — A license or notice file outside the repository root, which usually indicates bundled third-party code.
- `trainer/tools/rpf9-xbox/LICENSE` — A license or notice file outside the repository root, which usually indicates bundled third-party code.

### Keyword matches

#### Keyword match (global list) (`KW-GLOBAL`) — 32 findings

> **Legal context:** No specific DMCA provision; such terms can accompany material distributed without the right holder's permission, which 17 U.S.C. §106 reserves to the holder.

> **Common remediation:** If the referenced material belongs to someone else, confirm that it is distributed with permission.

[About this rule](../../docs/methodology.md#kw-global)

- `LICENSE`:65 — Matched keyword "proprietary"
- `LICENSE`:670 — Matched keyword "proprietary"
- `LICENSE`:671 — Matched keyword "proprietary"
- `Old/NetRumble-Windows/docs/gameplay-reference.md`:256 — Matched keyword "proprietary"
- `Old/NetRumble-Windows/scripts/autoload/net_manager.gd`:3812 — Matched keyword "leaked"
- `Old/NetRumble-Windows/tools/tests/pregame_flow_tests.gd`:7681 — Matched keyword "leaked"
- `Old/NetRumble-Windows/tools/tests/pregame_flow_tests.gd`:7684 — Matched keyword "leaked"
- `Old/NetRumble-Windows/tools/tests/pregame_flow_tests.gd`:7686 — Matched keyword "leaked"
- `Old/NetRumble-Windows/tools/tests/save_tests.gd`:1041 — Matched keyword "leaked"
- `Old/victory/victory-fxceless-visual-comparison/.gitignore`:2 — Matched keyword "proprietary"
- `Old/victory/victory-fxceless-visual-comparison/LICENSE`:65 — Matched keyword "proprietary"
- `Old/victory/victory-fxceless-visual-comparison/LICENSE`:670 — Matched keyword "proprietary"
- `Old/victory/victory-fxceless-visual-comparison/LICENSE`:671 — Matched keyword "proprietary"
- `Old/victory/victory-fxceless-visual-comparison/crates/victory-loader/src/thunks.rs`:37 — Matched keyword "leaked"
- `Old/victory/victory-fxceless-visual-comparison/crates/victory-loader/src/thunks.rs`:133 — Matched keyword "leaked"
- `Old/victory/victory-fxceless-visual-comparison/crates/victory-loader/src/tls.rs`:141 — Matched keyword "leaked"
- `Old/victory/victory-fxceless-visual-comparison/docs/asset-policy.md`:5 — Matched keyword "proprietary"
- `engine/.gitignore`:2 — Matched keyword "proprietary"
- `engine/LICENSE`:65 — Matched keyword "proprietary"
- `engine/LICENSE`:670 — Matched keyword "proprietary"
- `engine/LICENSE`:671 — Matched keyword "proprietary"
- `engine/crates/victory-loader/src/thunks.rs`:37 — Matched keyword "leaked"
- `engine/crates/victory-loader/src/thunks.rs`:134 — Matched keyword "leaked"
- `engine/crates/victory-loader/src/tls.rs`:141 — Matched keyword "leaked"
- `engine/docs/asset-policy.md`:5 — Matched keyword "proprietary"
- `engine/linux/README.md`:24 — Matched keyword "proprietary"
- `engine/scripts/new-release-key.ps1`:4 — Matched keyword "leaked"
- `engine/server/hardware-worker/README.md`:18 — Matched keyword "leaked"
- `trainer/LICENSE`:85 — Matched keyword "proprietary"
- `trainer/LICENSE`:690 — Matched keyword "proprietary"
- `trainer/LICENSE`:691 — Matched keyword "proprietary"
- `trainer/docs/superpowers/specs/2026-12-09-mod-catalog-design.md`:58 — Matched keyword "leaked"

#### Keyword match (supply-your-own-copy instructions) (`KW-OWNCOPY`) — 20 findings

> **Legal context:** 17 U.S.C. §106 (reproduction and distribution of the game files) and §512(c) notice-and-takedown, as applied by GitHub's DMCA Takedown Policy.

> **Common remediation:** If the project only works with one specific copyrighted game build, documenting where its files come from is commonly reviewed together with the rest of the README.

[About this rule](../../docs/methodology.md#kw-owncopy)

- `Old/victory/victory-fxceless-visual-comparison/victory.example.toml`:7 — Matched keyword "your own dump"
- `engine/LEGAL.md`:20 — Matched keyword "legally obtained copy"
- `engine/Play-VIctory.cmd`:9 — Matched keyword "legally obtained copy"
- `engine/README.md`:61 — Matched keyword "legally obtained copy"
- `engine/README.md`:399 — Matched keyword "legally obtained copy"
- `engine/README.md`:536 — Matched keyword "legally obtained copy"
- `engine/apps/victory/src/play.rs`:799 — Matched keyword "your own dump"
- `engine/docs/CODE-SIGNING-POLICY.md`:21 — Matched keyword "legally obtained copy"
- `engine/docs/GUIDE-30FPS.md`:8 — Matched keyword "legally obtained copy"
- `engine/docs/GUIDE-30FPS.md`:30 — Matched keyword "legally obtained copy"
- `engine/docs/README-foxhound.md`:8 — Matched keyword "legally obtained copy"
- `engine/docs/README-foxhound.md`:45 — Matched keyword "legally obtained copy"
- `engine/linux/README.md`:8 — Matched keyword "legally obtained copy"
- `engine/linux/julia-launcher.py`:57 — Matched keyword "legally obtained copy"
- `engine/linux/play.sh`:401 — Matched keyword "legally obtained copy"
- `engine/victory.example.toml`:7 — Matched keyword "your own dump"
- `trainer/LEGAL.md`:24 — Matched keyword "legally obtained copy"
- `trainer/README.md`:184 — Matched keyword "legally obtained copy"
- `trainer/docs/index.html`:137 — Matched keyword "legally obtained copy"
- `trainer/tools/rpf9-xbox/README.md`:17 — Matched keyword "your own dump"

#### Keyword match (game and publisher names) (`KW-PORTWATCH`) — 190 findings

> **Legal context:** 17 U.S.C. §106 reserves reproduction, derivative works and distribution to the right holder; §512(c) is the notice-and-takedown process GitHub applies. Names themselves are trademark matters, outside the DMCA.

> **Common remediation:** If the referenced material belongs to someone else, confirm that it is distributed with permission.

[About this rule](../../docs/methodology.md#kw-portwatch)

- Matched keyword "GTA VI" in 1 of the last 100 commit messages (latest 5e2eb5a)
- Matched keyword "GTA VI" in repository description
- `Old/.planning/2026-11-22-leonida-contribution-and-audit/progress.md`:239 — Matched keyword "GTA 6"
- `Old/.planning/2026-11-22-leonida-contribution-and-audit/progress.md`:261 — Matched keyword "GTA 6"
- `Old/.planning/2026-11-22-leonida-contribution-and-audit/progress.md`:267 — Matched keyword "GTA 6"
- `Old/CHANGELOG.md`:11 — Matched keyword "GTA VI"
- `Old/CHANGELOG.md`:30 — Matched keyword "GTA VI"
- `Old/INICIAR-AGORA.cmd`:23 — Matched keyword "GTA VI"
- `Old/README.md`:5 — Matched keyword "GTA VI"
- `Old/README.md`:73 — Matched keyword "GTA VI"
- `Old/README.md`:116 — Matched keyword "GTA VI"
- `Old/SCARLETT_TEST_GOAL.md`:1 — Matched keyword "GTA VI"
- `Old/SCARLETT_TEST_GOAL.md`:4 — Matched keyword "GTA VI"
- `Old/SCARLETT_TEST_GOAL.md`:31 — Matched keyword "GTA VI"
- `Old/SCARLETT_TEST_GOAL.md`:41 — Matched keyword "GTA VI"
- `Old/SCARLETT_TEST_GOAL.md`:56 — Matched keyword "GTA VI"
- `Old/SCARLETT_TEST_GOAL.md`:60 — Matched keyword "GTA VI"
- `Old/SCARLETT_TEST_GOAL.md`:76 — Matched keyword "GTA 6"
- `Old/SCARLETT_TEST_GOAL.md`:78 — Matched keyword "GTA VI"
- `Old/SCARLETT_TEST_GOAL.md`:91 — Matched keyword "GTA VI"
- `Old/SCARLETT_TEST_GOAL.md`:94 — Matched keyword "GTA VI"
- `Old/SCARLETT_TEST_GOAL.md`:98 — Matched keyword "GTA VI"
- `Old/SCARLETT_TEST_GOAL.md`:103 — Matched keyword "GTA VI"
- `Old/SCARLETT_TEST_GOAL.md`:115 — Matched keyword "GTA VI"
- `Old/SCARLETT_TEST_GOAL.md`:124 — Matched keyword "GTA VI"
- `Old/SCARLETT_TEST_GOAL.md`:125 — Matched keyword "GTA VI"
- `Old/SCARLETT_TEST_GOAL.md`:133 — Matched keyword "GTA VI"
- `Old/SCARLETT_TEST_GOAL.md`:138 — Matched keyword "GTA VI"
- `Old/SCARLETT_TEST_GOAL.md`:140 — Matched keyword "GTA VI"
- `Old/SCARLETT_TEST_GOAL.md`:142 — Matched keyword "GTA VI"
- `Old/SCARLETT_TEST_GOAL.md`:143 — Matched keyword "GTA6"
- `Old/SCARLETT_TEST_GOAL.md`:145 — Matched keyword "GTA6"
- `Old/docs/COMPATIBILITY.md`:5 — Matched keyword "GTA VI"
- `Old/docs/COMPATIBILITY.md`:7 — Matched keyword "GTA VI"
- `Old/docs/COMPATIBILITY.md`:82 — Matched keyword "GTA VI"
- `Old/docs/LAYER.md`:3 — Matched keyword "GTA VI"
- `Old/docs/LAYER.md`:19 — Matched keyword "GTA VI"
- `Old/docs/LAYER.md`:21 — Matched keyword "GTA VI"
- `Old/docs/status.html`:125 — Matched keyword "GTA VI"
- `Old/docs/status.html`:128 — Matched keyword "GTA VI"
- `Old/docs/status.html`:170 — Matched keyword "GTA VI"
- `Old/docs/status.html`:213 — Matched keyword "GTA VI"
- `Old/docs/status.html`:231 — Matched keyword "GTA VI"
- `Old/victory/victory-fxceless-visual-comparison/README.md`:3 — Matched keyword "Grand Theft Auto"
- `Old/victory/victory-fxceless-visual-comparison/apps/victory/src/run.rs`:189 — Matched keyword "Grand Theft Auto"
- `Old/victory/victory-fxceless-visual-comparison/crates/victory-core/src/config.rs`:16 — Matched keyword "Grand Theft Auto"
- `Old/victory/victory-fxceless-visual-comparison/crates/victory-game/Cargo.toml`:3 — Matched keyword "Grand Theft Auto"
- `Old/victory/victory-fxceless-visual-comparison/crates/victory-game/src/lib.rs`:1 — Matched keyword "Grand Theft Auto"
- `Old/victory/victory-fxceless-visual-comparison/crates/victory-game/src/lib.rs`:8 — Matched keyword "Grand Theft Auto"
- `Old/victory/victory-fxceless-visual-comparison/crates/victory-gpu/src/console.rs`:20 — Matched keyword "Grand Theft Auto"
- … and 140 more occurrences

---
Generated by [VIgil](../../README.md) — Verification & Integrity Guard for Intellectual Licensing. The history of this report is the git history of this file.
