# VIgil methodology

> Notice: automated static analysis. This report describes signals that were found; it is not a judgment about legality and not legal advice. Legal references are general context about U.S. law, not an assessment of this repository.

VIgil clones the default branch of each listed repository (current state only, no history) and applies the rules below.
Reports show the rule, the file path and line, and a file hash where useful. They never reproduce file contents.
A finding describes a signal; it does not mean that anything is unlawful.

_This file is generated from `rules/catalog.yml`._

## Project license

<a id="lic-info"></a>
### `LIC-INFO` Detected project license

The license that GitHub detected for this repository (on other hosts, that a license file is present).

Informational. A clear license tells users under which terms the project's own code is offered.

> **Legal context:** 17 U.S.C. §106 gives the copyright holder exclusive rights; a license grants others permission to use the work under stated terms.

<a id="lic-unrecognized"></a>
### `LIC-UNRECOGNIZED` License file not recognized

A license file exists, but GitHub could not match it to a known license.

Custom or modified license texts make the terms harder for users to determine automatically.

> **Legal context:** 17 U.S.C. §106 — beyond limitations such as fair use (§107), the permissions others have depend largely on the license terms, so unclear terms leave users unsure of what is allowed.

> **Common remediation:** If the custom wording is not intentional, consider adopting a recognized license text unchanged.

<a id="lic-none"></a>
### `LIC-NONE` No license found

No license file was found at the repository root and GitHub reports no license.

Without a license, the terms under which others may use the code are not stated.

> **Legal context:** 17 U.S.C. §106 — without a license, the default is that the copyright owner reserves all exclusive rights.

> **Common remediation:** If the project is meant to be reused or forked, add a recognized license file at the repository root.

## DMCA notice history

<a id="dmca-repo"></a>
### `DMCA-REPO` Repository mentioned in a DMCA notice

This repository's URL appears in a notice published in the github/dmca repository.

GitHub publishes the DMCA notices it processes. A mention is a matter of public record; it does not say whether the notice was valid or what action was taken.

> **Legal context:** 17 U.S.C. §512(c) sets out the notice-and-takedown process service providers such as GitHub follow; §512(g) provides for counter-notices. GitHub applies it through its DMCA Takedown Policy.

> **Common remediation:** If the notice applies to current content, GitHub's process allows removing the identified material or, if the notice is believed mistaken, filing a counter-notice under §512(g).

<a id="dmca-owner"></a>
### `DMCA-OWNER` Owner mentioned in a DMCA notice

The repository owner's GitHub URL appears in a published notice (this repository itself is not named in it).

Notices sometimes target several repositories of the same account. A mention is informational only.

> **Legal context:** 17 U.S.C. §512(c) notice-and-takedown process, as applied by GitHub's DMCA Takedown Policy.

<a id="dmca-parent"></a>
### `DMCA-PARENT` Parent repository mentioned in a DMCA notice

The repository this one was forked from, or the root of its fork network, appears in a published notice.

GitHub may process notices against an entire fork network (the notices of 2026-12-01 covered networks of thousands of forks), so notices naming the parent or the network root can be relevant to forks.

> **Legal context:** 17 U.S.C. §512(c) and §512(g); GitHub's DMCA Takedown Policy allows a notice to cover a whole fork network when the notice says so.

> **Common remediation:** If the material named in the parent's notice is also present in this fork, the same options apply: remove it or file a counter-notice.

## Commonly protected file types

<a id="asset-rom"></a>
### `ASSET-ROM` Console ROM or disc image

A file whose extension or signature matches a game console ROM or disc image format.

These formats frequently contain commercially published games. Homebrew, test and public-domain files use the same formats, so a finding only describes the file type.

> **Legal context:** 17 U.S.C. §106 gives copyright holders exclusive rights to reproduce and distribute their works; on GitHub these rights are usually enforced through §512(c) notices.

> **Common remediation:** If the file is not original or openly licensed, remove it from the repository and from its git history; otherwise document its source and license next to it.

<a id="asset-firmware"></a>
### `ASSET-FIRMWARE` Firmware or BIOS image

A file whose name or extension matches common firmware or BIOS image naming.

Device firmware and BIOS images are often distributed under restrictive terms.

> **Legal context:** 17 U.S.C. §106 gives copyright holders exclusive rights to reproduce and distribute their works; on GitHub these rights are usually enforced through §512(c) notices.

> **Common remediation:** If the file is not original or openly licensed, remove it from the repository and from its git history; otherwise document its source and license next to it.

<a id="asset-font"></a>
### `ASSET-FONT` Font file

A font file. Fonts accompanied by an open font license in the same folder are annotated.

Many commercial fonts may not be redistributed; many others are openly licensed.

> **Legal context:** 17 U.S.C. §106 gives copyright holders exclusive rights to reproduce and distribute their works; on GitHub these rights are usually enforced through §512(c) notices.

> **Common remediation:** If the font is not openly licensed, replace it with an openly licensed font or remove it; otherwise keep its license file next to it.

<a id="asset-media"></a>
### `ASSET-MEDIA` Audio or video file

An audio or video file.

Music and video are frequent subjects of copyright notices. Many media files are original or openly licensed.

> **Legal context:** 17 U.S.C. §106 gives copyright holders exclusive rights to reproduce and distribute their works; on GitHub these rights are usually enforced through §512(c) notices.

> **Common remediation:** If the file is not original or openly licensed, remove it from the repository and from its git history; otherwise document its source and license next to it.

<a id="asset-screenshot"></a>
### `ASSET-SCREENSHOT` Screenshot or gameplay image

An image file whose path names it as a screenshot or a gameplay / in-game capture.

Only the path is checked, never the image; many screenshots show a project's own interface. The DMCA notices published on 2026-12-01 against projects in this context cited in-game screenshots in the repositories.

> **Legal context:** 17 U.S.C. §106 gives copyright holders exclusive rights to reproduce and distribute their works; on GitHub these rights are usually enforced through §512(c) notices.

> **Common remediation:** If the image shows a third-party game, keeping it in the repository is commonly weighed against linking to or describing the result instead.

<a id="asset-gamedata"></a>
### `ASSET-GAMEDATA` Game data archive or console package

A file whose extension matches a game engine data format (for example RAGE archives, textures, models, audio or scripts) or a console application package.

These formats normally hold a game's own assets or a packaged console build. Tools and test suites sometimes include small synthetic samples in the same formats.

> **Legal context:** 17 U.S.C. §106 gives copyright holders exclusive rights to reproduce and distribute their works; on GitHub these rights are usually enforced through §512(c) notices.

> **Common remediation:** If the file is not original or openly licensed, remove it from the repository and from its git history; otherwise document its source and license next to it.

<a id="asset-binary"></a>
### `ASSET-BINARY` Executable or compiled binary

An executable, library or package file, identified by extension or file signature.

Compiled third-party software committed to a repository may be subject to its own license terms.

> **Legal context:** 17 U.S.C. §106 gives copyright holders exclusive rights to reproduce and distribute their works; on GitHub these rights are usually enforced through §512(c) notices.

> **Common remediation:** If the binary is third-party or built from someone else's code, distribute it only as its license allows (or fetch it at build time) and document its source.

## Circumvention-related indicators

<a id="circ-keyword"></a>
### `CIRC-KEYWORD` Circumvention-related term or key format

A term or text pattern commonly associated with bypassing technical protection measures.

Section 1201 of the DMCA concerns circumvention of technological protection measures. Such terms also appear in security research, documentation and unrelated contexts.

> **Legal context:** 17 U.S.C. §1201(a)(2) and §1201(b)(1) concern offering or trafficking in technology primarily designed to circumvent technological protection measures. The periodic exemptions adopted under §1201(a)(1)(C) cover only the act of circumvention, not distributing such technology; a few narrow statutory provisions (for example §1201(f) on interoperability) treat specific cases differently.

> **Common remediation:** If the code or text is designed to bypass a technological protection measure, maintainers commonly remove it from the repository and from its git history.

<a id="circ-keyfile"></a>
### `CIRC-KEYFILE` Key file name

A file whose name matches files that commonly store console or media decryption keys.

Distribution of decryption keys has been the subject of DMCA notices. Only the file name is checked.

> **Legal context:** 17 U.S.C. §1201(a)(2) and §1201(b)(1) concern offering or trafficking in technology primarily designed to circumvent technological protection measures. The periodic exemptions adopted under §1201(a)(1)(C) cover only the act of circumvention, not distributing such technology; a few narrow statutory provisions (for example §1201(f) on interoperability) treat specific cases differently.

> **Common remediation:** If the file contains real keys or decryption data, keep it out of the repository and its git history and have users supply their own.

## Embedded third-party code

<a id="vendor-license"></a>
### `VENDOR-LICENSE` License file in a subdirectory

A license or notice file outside the repository root, which usually indicates bundled third-party code.

Informational. Bundled code carries its own license terms that users may need to be aware of.

> **Legal context:** 17 U.S.C. §106 and the bundled code's own license, which usually requires keeping its license text; terms and conditions for use of a work are copyright management information under §1202(c)(6).

> **Common remediation:** If the bundled code's license requires attribution, keep this file with the code and mention it in the project's documentation.

<a id="vendor-copyright"></a>
### `VENDOR-COPYRIGHT` Copyright notice naming another holder

A copyright notice near the top of a file names a holder other than the repository owner.

Informational. Indicates code originally authored by others; this is common and usually licensed.

> **Legal context:** 17 U.S.C. §1202 protects the integrity of copyright management information, such as copyright notices, against removal or alteration.

> **Common remediation:** If the file came from another project, keep its original notice intact and include that project's license text.

## Keyword matches

<a id="kw-global"></a>
### `KW-GLOBAL` Keyword match (global list)

A keyword from VIgil's global keyword list was found.

The global list contains terms that sometimes accompany material distributed without permission (for example "leaked" or "confidential"). The terms also appear in many unrelated contexts.

> **Legal context:** No specific DMCA provision; such terms can accompany material distributed without the right holder's permission, which 17 U.S.C. §106 reserves to the holder.

> **Common remediation:** If the referenced material belongs to someone else, confirm that it is distributed with permission.

<a id="kw-portwatch"></a>
### `KW-PORTWATCH` Keyword match (game and publisher names)

A game title, location, publisher or engine name from the PortWatch VI context was found.

Names of the game, its publisher and its engine are expected in projects about it; they are listed so readers can see where third-party names are referenced. The DMCA notices published on 2026-12-01 against projects in this context quoted repository descriptions, README text and commit messages naming the game as evidence of what the code is for. A name alone is not a copy of anything.

> **Legal context:** 17 U.S.C. §106 reserves reproduction, derivative works and distribution to the right holder; §512(c) is the notice-and-takedown process GitHub applies. Names themselves are trademark matters, outside the DMCA.

> **Common remediation:** If the referenced material belongs to someone else, confirm that it is distributed with permission.

<a id="kw-owncopy"></a>
### `KW-OWNCOPY` Keyword match (supply-your-own-copy instructions)

An instruction to supply the game or its files from your own copy was found.

Emulators and compatibility projects commonly tell users to provide their own game files. In the DMCA notices published on 2026-12-01 against projects in this context, such instructions were quoted by the sender; they do not by themselves change what a repository contains.

> **Legal context:** 17 U.S.C. §106 (reproduction and distribution of the game files) and §512(c) notice-and-takedown, as applied by GitHub's DMCA Takedown Policy.

> **Common remediation:** If the project only works with one specific copyrighted game build, documenting where its files come from is commonly reviewed together with the rest of the README.

<a id="kw-repo"></a>
### `KW-REPO` Keyword match (repository list)

A keyword configured specifically for this repository was found.

Repository-specific keywords (for example names of third-party works or brands) are set by the VIgil maintainer and listed publicly in repos.yml.

> **Legal context:** No specific DMCA provision; such terms can accompany material distributed without the right holder's permission, which 17 U.S.C. §106 reserves to the holder.

> **Common remediation:** If the referenced material belongs to someone else, confirm that it is distributed with permission.

## Not evaluated

- Copied snippets
- Dependency licenses
- Subjective analysis (fair use, etc.)

Subjective questions such as fair use, ownership, or whether similar code was copied require human judgment and are outside the scope of VIgil.
