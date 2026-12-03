# Albotterin/AWC_from_RPF9_Extractor

Analyzed commit: `7b8a76b` (2026-11-30) · Branch: `main` · Detected license: MIT License (MIT)

> Notice: automated static analysis. This report describes signals that were found; it is not a judgment about legality and not legal advice. Legal references are general context about U.S. law, not an assessment of this repository.
> Methodology: [docs/methodology.md](../../docs/methodology.md)

## Summary

| Category | Status |
|---|---|
| Project license | Nothing found |
| DMCA notice history | Nothing found |
| Commonly protected file types | 21 findings |
| Circumvention-related indicators | Nothing found |
| Embedded third-party code | 1 finding |
| Keyword matches | 63 findings |
| Copied snippets | Not evaluated |
| Dependency licenses | Not evaluated |
| Subjective analysis (fair use, etc.) | Not evaluated |

## Details

### Project license

#### Detected project license (`LIC-INFO`) — informational

> **Legal context:** 17 U.S.C. §106 gives the copyright holder exclusive rights; a license grants others permission to use the work under stated terms.

[About this rule](../../docs/methodology.md#lic-info)

- `LICENSE` — Detected license: MIT License (MIT)

### Commonly protected file types

#### Font file (`ASSET-FONT`) — 1 finding

> **Legal context:** 17 U.S.C. §106 gives copyright holders exclusive rights to reproduce and distribute their works; on GitHub these rights are usually enforced through §512(c) notices.

> **Common remediation:** If the font is not openly licensed, replace it with an openly licensed font or remove it; otherwise keep its license file next to it.

[About this rule](../../docs/methodology.md#asset-font)

- `radio/android/assets/PoiretOne-Regular.ttf` — Font file (matched by extension)

#### Screenshot or gameplay image (`ASSET-SCREENSHOT`) — 20 findings

> **Legal context:** 17 U.S.C. §106 gives copyright holders exclusive rights to reproduce and distribute their works; on GitHub these rights are usually enforced through §512(c) notices.

> **Common remediation:** If the image shows a third-party game, keeping it in the repository is commonly weighed against linking to or describing the result instead.

[About this rule](../../docs/methodology.md#asset-screenshot)

- `extractor/docs/screenshots/01-main.png` — Screenshot or gameplay image (matched by path)
- `extractor/docs/screenshots/02-player.png` — Screenshot or gameplay image (matched by path)
- `extractor/docs/screenshots/03-extracting.png` — Screenshot or gameplay image (matched by path)
- `extractor/docs/screenshots/04-german.png` — Screenshot or gameplay image (matched by path)
- `extractor/docs/screenshots/05-groups.png` — Screenshot or gameplay image (matched by path)
- `extractor/docs/screenshots/08-main-stations.png` — Screenshot or gameplay image (matched by path)
- `extractor/docs/screenshots/09-stations.png` — Screenshot or gameplay image (matched by path)
- `extractor/docs/screenshots/10-stations-de.png` — Screenshot or gameplay image (matched by path)
- `extractor/docs/screenshots/11-score-folder-de.png` — Screenshot or gameplay image (matched by path)
- `extractor/docs/screenshots/11-score-folder.png` — Screenshot or gameplay image (matched by path)
- `radio/docs/screenshots/06-radio.png` — Screenshot or gameplay image (matched by path)
- `radio/docs/screenshots/07-radio-setup.png` — Screenshot or gameplay image (matched by path)
- `radio/docs/screenshots/08-app-podcasts.png` — Screenshot or gameplay image (matched by path)
- `radio/docs/screenshots/09-app-radio-de.png` — Screenshot or gameplay image (matched by path)
- `radio/docs/screenshots/09-app-radio.png` — Screenshot or gameplay image (matched by path)
- `radio/docs/screenshots/10-app-player-de.png` — Screenshot or gameplay image (matched by path)
- `radio/docs/screenshots/10-app-player.png` — Screenshot or gameplay image (matched by path)
- `radio/docs/screenshots/11-app-ondemand-de.png` — Screenshot or gameplay image (matched by path)
- `radio/docs/screenshots/11-app-ondemand.png` — Screenshot or gameplay image (matched by path)
- `radio/docs/screenshots/awc_radio_stations_table.png` — Screenshot or gameplay image (matched by path)

### Embedded third-party code

#### Copyright notice naming another holder (`VENDOR-COPYRIGHT`) — 1 finding

> **Legal context:** 17 U.S.C. §1202 protects the integrity of copyright management information, such as copyright notices, against removal or alteration.

> **Common remediation:** If the file came from another project, keep its original notice intact and include that project's license text.

[About this rule](../../docs/methodology.md#vendor-copyright)

- `radio/android/assets/PoiretOne-OFL.txt`:1 — Copyright notice naming a holder other than the repository owner

### Keyword matches

#### Keyword match (global list) (`KW-GLOBAL`) — 3 findings

> **Legal context:** No specific DMCA provision; such terms can accompany material distributed without the right holder's permission, which 17 U.S.C. §106 reserves to the holder.

> **Common remediation:** If the referenced material belongs to someone else, confirm that it is distributed with permission.

[About this rule](../../docs/methodology.md#kw-global)

- `DISCLAIMER.md`:78 — Matched keyword "leaked"
- `radio/android/test/org/awctool/radio/EngineTest.java`:142 — Matched keyword "leaked"
- `radio/android/test/org/awctool/radio/EngineTest.java`:368 — Matched keyword "leaked"

#### Keyword match (game and publisher names) (`KW-PORTWATCH`) — 60 findings

> **Legal context:** 17 U.S.C. §106 reserves reproduction, derivative works and distribution to the right holder; §512(c) is the notice-and-takedown process GitHub applies. Names themselves are trademark matters, outside the DMCA.

> **Common remediation:** If the referenced material belongs to someone else, confirm that it is distributed with permission.

[About this rule](../../docs/methodology.md#kw-portwatch)

- Matched keyword "Vice City" in 1 of the last 53 commit messages (latest 55a580e)
- `DISCLAIMER.de.md`:102 — Matched keyword "Rockstar"
- `DISCLAIMER.de.md`:102 — Matched keyword "Take-Two"
- `DISCLAIMER.de.md`:104 — Matched keyword "Grand Theft Auto"
- `DISCLAIMER.md`:98 — Matched keyword "Rockstar"
- `DISCLAIMER.md`:98 — Matched keyword "Take-Two"
- `DISCLAIMER.md`:99 — Matched keyword "Grand Theft Auto"
- `README.de.md`:170 — Matched keyword "Vice City"
- `README.de.md`:246 — Matched keyword "Rockstar"
- `README.de.md`:246 — Matched keyword "Take-Two"
- `README.md`:168 — Matched keyword "Vice City"
- `README.md`:242 — Matched keyword "Rockstar"
- `README.md`:242 — Matched keyword "Take-Two"
- `extractor/README.de.md`:33 — Matched keyword "Rockstar"
- `extractor/README.de.md`:72 — Matched keyword "Rockstar"
- `extractor/README.de.md`:72 — Matched keyword "Take-Two"
- `extractor/README.md`:35 — Matched keyword "RAGE engine"
- `extractor/README.md`:35 — Matched keyword "Rockstar"
- `extractor/README.md`:76 — Matched keyword "Rockstar"
- `extractor/README.md`:76 — Matched keyword "Take-Two"
- `extractor/awc_credits.py`:44 — Matched keyword "Vice City"
- `extractor/awc_gamedata.py`:39 — Matched keyword "Vice City"
- `extractor/awc_gamedata.py`:56 — Matched keyword "Vice City"
- `extractor/awc_gamedata.py`:96 — Matched keyword "Vice City"
- `extractor/awc_icons.py`:29 — Matched keyword "Vice City"
- `extractor/awc_icons.py`:35 — Matched keyword "Vice City"
- `radio/README.de.md`:71 — Matched keyword "Vice City"
- `radio/README.de.md`:128 — Matched keyword "Vice City"
- `radio/README.de.md`:142 — Matched keyword "Grand Theft Auto"
- `radio/README.de.md`:248 — Matched keyword "Rockstar"
- `radio/README.de.md`:248 — Matched keyword "Take-Two"
- `radio/README.md`:68 — Matched keyword "Vice City"
- `radio/README.md`:123 — Matched keyword "Vice City"
- `radio/README.md`:139 — Matched keyword "Grand Theft Auto"
- `radio/README.md`:242 — Matched keyword "Rockstar"
- `radio/README.md`:242 — Matched keyword "Take-Two"
- `radio/android/java/org/awctool/radio/Ui.java`:40 — Matched keyword "Vice City"
- `radio/android/make_logo.py`:2 — Matched keyword "GTA VI"
- `radio/android/make_logo.py`:2 — Matched keyword "Rockstar"
- `radio/android/test/robo/org/awctool/radio/PodcastTest.java`:117 — Matched keyword "Vice City"
- `radio/android/test/robo/org/awctool/radio/PodcastTest.java`:339 — Matched keyword "Vice City"
- `radio/android/test/robo/org/awctool/radio/ScreenshotTest.java`:208 — Matched keyword "Vice City"
- `radio/awc_album.py`:21 — Matched keyword "Grand Theft Auto"
- `radio/docs/RADIO-PROGRESS.de.md`:38 — Matched keyword "Vice City"
- `radio/docs/RADIO-PROGRESS.de.md`:39 — Matched keyword "Vice City"
- `radio/docs/RADIO-PROGRESS.de.md`:90 — Matched keyword "Vice City"
- `radio/docs/RADIO-PROGRESS.de.md`:94 — Matched keyword "Vice City"
- `radio/docs/RADIO-PROGRESS.de.md`:102 — Matched keyword "Grand Theft Auto"
- `radio/docs/RADIO-PROGRESS.de.md`:143 — Matched keyword "Vice City"
- `radio/docs/RADIO-PROGRESS.de.md`:144 — Matched keyword "Vice City"
- … and 10 more occurrences

---
Generated by [VIgil](../../README.md) — Verification & Integrity Guard for Intellectual Licensing. The history of this report is the git history of this file.
