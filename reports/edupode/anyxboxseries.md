# edupode/anyxboxseries

Analyzed commit: `9ca2d05` (2026-11-25) · Branch: `main` · Detected license: Other (NOASSERTION)

> Notice: automated static analysis. This report describes signals that were found; it is not a judgment about legality and not legal advice. Legal references are general context about U.S. law, not an assessment of this repository.
> Methodology: [docs/methodology.md](../../docs/methodology.md)

## Summary

| Category | Status |
|---|---|
| Project license | 1 finding |
| DMCA notice history | Nothing found |
| Commonly protected file types | 45 findings |
| Circumvention-related indicators | Nothing found |
| Embedded third-party code | 5 findings |
| Keyword matches | 144 findings |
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

#### Audio or video file (`ASSET-MEDIA`) — 16 findings

> **Legal context:** 17 U.S.C. §106 gives copyright holders exclusive rights to reproduce and distribute their works; on GitHub these rights are usually enforced through §512(c) notices.

> **Common remediation:** If the file is not original or openly licensed, remove it from the repository and from its git history; otherwise document its source and license next to it.

[About this rule](../../docs/methodology.md#asset-media)

- `NetRumble-Windows/assets/audio/Asteroid/Asteroid_Touch.wav` — Audio or video file (matched by extension)
- `NetRumble-Windows/assets/audio/Explosion/Explosion_Large.wav` — Audio or video file (matched by extension)
- `NetRumble-Windows/assets/audio/Explosion/Explosion_Medium.wav` — Audio or video file (matched by extension)
- `NetRumble-Windows/assets/audio/Explosion/Explosion_Shockwave.wav` — Audio or video file (matched by extension)
- `NetRumble-Windows/assets/audio/Laser/Laser_Fire0.wav` — Audio or video file (matched by extension)
- `NetRumble-Windows/assets/audio/Laser/Laser_Fire1.wav` — Audio or video file (matched by extension)
- `NetRumble-Windows/assets/audio/Laser/Laser_Fire2.wav` — Audio or video file (matched by extension)
- `NetRumble-Windows/assets/audio/Menu/Menu_Scroll.wav` — Audio or video file (matched by extension)
- `NetRumble-Windows/assets/audio/Menu/Menu_Select.wav` — Audio or video file (matched by extension)
- `NetRumble-Windows/assets/audio/Music/OneStepBeyond.mp3` — Audio or video file (matched by extension)
- `NetRumble-Windows/assets/audio/Player/Player_Spawn.wav` — Audio or video file (matched by extension)
- `NetRumble-Windows/assets/audio/PowerUp/PowerUp_Spawn.wav` — Audio or video file (matched by extension)
- `NetRumble-Windows/assets/audio/PowerUp/PowerUp_Touch.wav` — Audio or video file (matched by extension)
- `NetRumble-Windows/assets/audio/Rocket/Rocket.wav` — Audio or video file (matched by extension)
- `NetRumble-Windows/assets/audio/Rocket/Rocket_Fire0.wav` — Audio or video file (matched by extension)
- `NetRumble-Windows/assets/audio/Rocket/Rocket_Fire1.wav` — Audio or video file (matched by extension)

#### Screenshot or gameplay image (`ASSET-SCREENSHOT`) — 29 findings

> **Legal context:** 17 U.S.C. §106 gives copyright holders exclusive rights to reproduce and distribute their works; on GitHub these rights are usually enforced through §512(c) notices.

> **Common remediation:** If the image shows a third-party game, keeping it in the repository is commonly weighed against linking to or describing the result instead.

[About this rule](../../docs/methodology.md#asset-screenshot)

- `NetRumble-Windows/assets/textures/Gameplay/Asteroids/Asteroid0.png` — Screenshot or gameplay image (matched by path)
- `NetRumble-Windows/assets/textures/Gameplay/Asteroids/Asteroid1.png` — Screenshot or gameplay image (matched by path)
- `NetRumble-Windows/assets/textures/Gameplay/Asteroids/Asteroid2.png` — Screenshot or gameplay image (matched by path)
- `NetRumble-Windows/assets/textures/Gameplay/Barriers/Barrier_End.png` — Screenshot or gameplay image (matched by path)
- `NetRumble-Windows/assets/textures/Gameplay/Barriers/Barrier_Horizontal.png` — Screenshot or gameplay image (matched by path)
- `NetRumble-Windows/assets/textures/Gameplay/Barriers/Barrier_Vertical.png` — Screenshot or gameplay image (matched by path)
- `NetRumble-Windows/assets/textures/Gameplay/Particles/Particle_Default.png` — Screenshot or gameplay image (matched by path)
- `NetRumble-Windows/assets/textures/Gameplay/Particles/Particle_Smoke.png` — Screenshot or gameplay image (matched by path)
- `NetRumble-Windows/assets/textures/Gameplay/Particles/Particle_Spark.png` — Screenshot or gameplay image (matched by path)
- `NetRumble-Windows/assets/textures/Gameplay/PowerUps/PowerUp_DoubleLaser.png` — Screenshot or gameplay image (matched by path)
- `NetRumble-Windows/assets/textures/Gameplay/PowerUps/PowerUp_Rocket.png` — Screenshot or gameplay image (matched by path)
- `NetRumble-Windows/assets/textures/Gameplay/PowerUps/PowerUp_TripleLaser.png` — Screenshot or gameplay image (matched by path)
- `NetRumble-Windows/assets/textures/Gameplay/Projectiles/Projectile_Laser.png` — Screenshot or gameplay image (matched by path)
- `NetRumble-Windows/assets/textures/Gameplay/Projectiles/Projectile_Mine.png` — Screenshot or gameplay image (matched by path)
- `NetRumble-Windows/assets/textures/Gameplay/Projectiles/Projectile_Rocket.png` — Screenshot or gameplay image (matched by path)
- `NetRumble-Windows/assets/textures/Gameplay/Ships/Ship0/Ship0_Base.png` — Screenshot or gameplay image (matched by path)
- `NetRumble-Windows/assets/textures/Gameplay/Ships/Ship0/Ship0_Overlay.png` — Screenshot or gameplay image (matched by path)
- `NetRumble-Windows/assets/textures/Gameplay/Ships/Ship0/Ship0_Silhouette.png` — Screenshot or gameplay image (matched by path)
- `NetRumble-Windows/assets/textures/Gameplay/Ships/Ship1/Ship1_Base.png` — Screenshot or gameplay image (matched by path)
- `NetRumble-Windows/assets/textures/Gameplay/Ships/Ship1/Ship1_Overlay.png` — Screenshot or gameplay image (matched by path)
- `NetRumble-Windows/assets/textures/Gameplay/Ships/Ship1/Ship1_Silhouette.png` — Screenshot or gameplay image (matched by path)
- `NetRumble-Windows/assets/textures/Gameplay/Ships/Ship2/Ship2_Base.png` — Screenshot or gameplay image (matched by path)
- `NetRumble-Windows/assets/textures/Gameplay/Ships/Ship2/Ship2_Overlay.png` — Screenshot or gameplay image (matched by path)
- `NetRumble-Windows/assets/textures/Gameplay/Ships/Ship2/Ship2_Silhouette.png` — Screenshot or gameplay image (matched by path)
- `NetRumble-Windows/assets/textures/Gameplay/Ships/Ship3/Ship3_Base.png` — Screenshot or gameplay image (matched by path)
- `NetRumble-Windows/assets/textures/Gameplay/Ships/Ship3/Ship3_Overlay.png` — Screenshot or gameplay image (matched by path)
- `NetRumble-Windows/assets/textures/Gameplay/Ships/Ship3/Ship3_Silhouette.png` — Screenshot or gameplay image (matched by path)
- `NetRumble-Windows/assets/textures/Gameplay/Ships/ShipShield/ShipShield_Base.png` — Screenshot or gameplay image (matched by path)
- `NetRumble-Windows/assets/textures/Gameplay/Ships/ShipShield/ShipShield_Move.png` — Screenshot or gameplay image (matched by path)

### Embedded third-party code

#### Copyright notice naming another holder (`VENDOR-COPYRIGHT`) — 2 findings

> **Legal context:** 17 U.S.C. §1202 protects the integrity of copyright management information, such as copyright notices, against removal or alteration.

> **Common remediation:** If the file came from another project, keep its original notice intact and include that project's license text.

[About this rule](../../docs/methodology.md#vendor-copyright)

- `victory/victory-fxceless-visual-comparison/crates/victory-formats/src/texture.rs`:19 — Copyright notice naming a holder other than the repository owner
- `victory/victory-fxceless-visual-comparison/crates/victory-shader/src/gfx10/opcodes.rs`:4 — Copyright notice naming a holder other than the repository owner

#### License file in a subdirectory (`VENDOR-LICENSE`) — 3 findings

> **Legal context:** 17 U.S.C. §106 and the bundled code's own license, which usually requires keeping its license text; terms and conditions for use of a work are copyright management information under §1202(c)(6).

> **Common remediation:** If the bundled code's license requires attribution, keep this file with the code and mention it in the project's documentation.

[About this rule](../../docs/methodology.md#vendor-license)

- `NetRumble-Windows/LICENSE` — A license or notice file outside the repository root, which usually indicates bundled third-party code.
- `native/third_party/xbox2windows/LICENSE` — A license or notice file outside the repository root, which usually indicates bundled third-party code.
- `victory/victory-fxceless-visual-comparison/LICENSE` — A license or notice file outside the repository root, which usually indicates bundled third-party code.

### Keyword matches

#### Keyword match (global list) (`KW-GLOBAL`) — 14 findings

> **Legal context:** No specific DMCA provision; such terms can accompany material distributed without the right holder's permission, which 17 U.S.C. §106 reserves to the holder.

> **Common remediation:** If the referenced material belongs to someone else, confirm that it is distributed with permission.

[About this rule](../../docs/methodology.md#kw-global)

- `NetRumble-Windows/docs/gameplay-reference.md`:256 — Matched keyword "proprietary"
- `NetRumble-Windows/scripts/autoload/net_manager.gd`:3812 — Matched keyword "leaked"
- `NetRumble-Windows/tools/tests/pregame_flow_tests.gd`:7681 — Matched keyword "leaked"
- `NetRumble-Windows/tools/tests/pregame_flow_tests.gd`:7684 — Matched keyword "leaked"
- `NetRumble-Windows/tools/tests/pregame_flow_tests.gd`:7686 — Matched keyword "leaked"
- `NetRumble-Windows/tools/tests/save_tests.gd`:1041 — Matched keyword "leaked"
- `victory/victory-fxceless-visual-comparison/.gitignore`:2 — Matched keyword "proprietary"
- `victory/victory-fxceless-visual-comparison/LICENSE`:65 — Matched keyword "proprietary"
- `victory/victory-fxceless-visual-comparison/LICENSE`:670 — Matched keyword "proprietary"
- `victory/victory-fxceless-visual-comparison/LICENSE`:671 — Matched keyword "proprietary"
- `victory/victory-fxceless-visual-comparison/crates/victory-loader/src/thunks.rs`:37 — Matched keyword "leaked"
- `victory/victory-fxceless-visual-comparison/crates/victory-loader/src/thunks.rs`:133 — Matched keyword "leaked"
- `victory/victory-fxceless-visual-comparison/crates/victory-loader/src/tls.rs`:141 — Matched keyword "leaked"
- `victory/victory-fxceless-visual-comparison/docs/asset-policy.md`:5 — Matched keyword "proprietary"

#### Keyword match (supply-your-own-copy instructions) (`KW-OWNCOPY`) — 1 finding

> **Legal context:** 17 U.S.C. §106 (reproduction and distribution of the game files) and §512(c) notice-and-takedown, as applied by GitHub's DMCA Takedown Policy.

> **Common remediation:** If the project only works with one specific copyrighted game build, documenting where its files come from is commonly reviewed together with the rest of the README.

[About this rule](../../docs/methodology.md#kw-owncopy)

- `victory/victory-fxceless-visual-comparison/victory.example.toml`:7 — Matched keyword "your own dump"

#### Keyword match (game and publisher names) (`KW-PORTWATCH`) — 129 findings

> **Legal context:** 17 U.S.C. §106 reserves reproduction, derivative works and distribution to the right holder; §512(c) is the notice-and-takedown process GitHub applies. Names themselves are trademark matters, outside the DMCA.

> **Common remediation:** If the referenced material belongs to someone else, confirm that it is distributed with permission.

[About this rule](../../docs/methodology.md#kw-portwatch)

- `.planning/2026-11-22-leonida-contribution-and-audit/progress.md`:239 — Matched keyword "GTA 6"
- `.planning/2026-11-22-leonida-contribution-and-audit/progress.md`:261 — Matched keyword "GTA 6"
- `.planning/2026-11-22-leonida-contribution-and-audit/progress.md`:267 — Matched keyword "GTA 6"
- `CHANGELOG.md`:19 — Matched keyword "GTA VI"
- `INICIAR-AGORA.cmd`:23 — Matched keyword "GTA VI"
- `README.md`:8 — Matched keyword "GTA VI"
- `README.md`:24 — Matched keyword "GTA VI"
- `README.md`:26 — Matched keyword "GTA VI"
- `SCARLETT_TEST_GOAL.md`:1 — Matched keyword "GTA VI"
- `SCARLETT_TEST_GOAL.md`:4 — Matched keyword "GTA VI"
- `SCARLETT_TEST_GOAL.md`:31 — Matched keyword "GTA VI"
- `SCARLETT_TEST_GOAL.md`:41 — Matched keyword "GTA VI"
- `SCARLETT_TEST_GOAL.md`:56 — Matched keyword "GTA VI"
- `SCARLETT_TEST_GOAL.md`:60 — Matched keyword "GTA VI"
- `SCARLETT_TEST_GOAL.md`:76 — Matched keyword "GTA 6"
- `SCARLETT_TEST_GOAL.md`:78 — Matched keyword "GTA VI"
- `SCARLETT_TEST_GOAL.md`:91 — Matched keyword "GTA VI"
- `SCARLETT_TEST_GOAL.md`:94 — Matched keyword "GTA VI"
- `SCARLETT_TEST_GOAL.md`:98 — Matched keyword "GTA VI"
- `SCARLETT_TEST_GOAL.md`:103 — Matched keyword "GTA VI"
- `SCARLETT_TEST_GOAL.md`:115 — Matched keyword "GTA VI"
- `SCARLETT_TEST_GOAL.md`:124 — Matched keyword "GTA VI"
- `SCARLETT_TEST_GOAL.md`:125 — Matched keyword "GTA VI"
- `SCARLETT_TEST_GOAL.md`:133 — Matched keyword "GTA VI"
- `SCARLETT_TEST_GOAL.md`:138 — Matched keyword "GTA VI"
- `SCARLETT_TEST_GOAL.md`:140 — Matched keyword "GTA VI"
- `SCARLETT_TEST_GOAL.md`:142 — Matched keyword "GTA VI"
- `SCARLETT_TEST_GOAL.md`:143 — Matched keyword "GTA6"
- `SCARLETT_TEST_GOAL.md`:145 — Matched keyword "GTA6"
- `docs/COMPATIBILITY.md`:5 — Matched keyword "GTA VI"
- `docs/COMPATIBILITY.md`:7 — Matched keyword "GTA VI"
- `docs/COMPATIBILITY.md`:82 — Matched keyword "GTA VI"
- `docs/status.html`:125 — Matched keyword "GTA VI"
- `docs/status.html`:128 — Matched keyword "GTA VI"
- `docs/status.html`:170 — Matched keyword "GTA VI"
- `docs/status.html`:213 — Matched keyword "GTA VI"
- `docs/status.html`:231 — Matched keyword "GTA VI"
- `victory/victory-fxceless-visual-comparison/README.md`:3 — Matched keyword "Grand Theft Auto"
- `victory/victory-fxceless-visual-comparison/apps/victory/src/run.rs`:189 — Matched keyword "Grand Theft Auto"
- `victory/victory-fxceless-visual-comparison/crates/victory-core/src/config.rs`:16 — Matched keyword "Grand Theft Auto"
- `victory/victory-fxceless-visual-comparison/crates/victory-game/Cargo.toml`:3 — Matched keyword "Grand Theft Auto"
- `victory/victory-fxceless-visual-comparison/crates/victory-game/src/lib.rs`:1 — Matched keyword "Grand Theft Auto"
- `victory/victory-fxceless-visual-comparison/crates/victory-game/src/lib.rs`:8 — Matched keyword "Grand Theft Auto"
- `victory/victory-fxceless-visual-comparison/crates/victory-gpu/src/console.rs`:20 — Matched keyword "Grand Theft Auto"
- `victory/victory-fxceless-visual-comparison/crates/victory-gpu/src/descriptor.rs`:37 — Matched keyword "Grand Theft Auto"
- `victory/victory-fxceless-visual-comparison/crates/victory-gpu/src/descriptor.rs`:76 — Matched keyword "Grand Theft Auto"
- `victory/victory-fxceless-visual-comparison/crates/victory-gpu/src/descriptor.rs`:760 — Matched keyword "Grand Theft Auto"
- `victory/victory-fxceless-visual-comparison/crates/victory-gpu/src/device.rs`:32 — Matched keyword "Grand Theft Auto"
- `victory/victory-fxceless-visual-comparison/crates/victory-gpu/src/device.rs`:96 — Matched keyword "Grand Theft Auto"
- `victory/victory-fxceless-visual-comparison/crates/victory-gpu/src/device.rs`:162 — Matched keyword "Grand Theft Auto"
- … and 79 more occurrences

---
Generated by [VIgil](../../README.md) — Verification & Integrity Guard for Intellectual Licensing. The history of this report is the git history of this file.
