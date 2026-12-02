# VIgil methodology

> Notice: automated static analysis. This report describes signals that were found; it is not a judgment about legality and not legal advice.

VIgil clones the default branch of each listed repository (current state only, no history) and applies the rules below.
Reports show the rule, the file path and line, and a file hash where useful. They never reproduce file contents.
A finding describes a signal; it does not mean that anything is unlawful.

_This file is generated from `rules/catalog.yml`._

## Project license

<a id="lic-info"></a>
### `LIC-INFO` Detected project license

The license that GitHub detected for this repository.

Informational. A clear license tells users under which terms the project's own code is offered.

<a id="lic-unrecognized"></a>
### `LIC-UNRECOGNIZED` License file not recognized

A license file exists, but GitHub could not match it to a known license.

Custom or modified license texts make the terms harder for users to determine automatically.

<a id="lic-none"></a>
### `LIC-NONE` No license found

No license file was found at the repository root and GitHub reports no license.

Without a license, the terms under which others may use the code are not stated.

## DMCA notice history

<a id="dmca-repo"></a>
### `DMCA-REPO` Repository mentioned in a DMCA notice

This repository's URL appears in a notice published in the github/dmca repository.

GitHub publishes the DMCA notices it processes. A mention is a matter of public record; it does not say whether the notice was valid or what action was taken.

<a id="dmca-owner"></a>
### `DMCA-OWNER` Owner mentioned in a DMCA notice

The repository owner's GitHub URL appears in a published notice (this repository itself is not named in it).

Notices sometimes target several repositories of the same account. A mention is informational only.

<a id="dmca-parent"></a>
### `DMCA-PARENT` Parent repository mentioned in a DMCA notice

The repository this one was forked from appears in a published notice.

GitHub may process notices against an entire fork network, so notices naming the parent can be relevant to forks.

## Commonly protected file types

<a id="asset-rom"></a>
### `ASSET-ROM` Console ROM or disc image

A file whose extension or signature matches a game console ROM or disc image format.

These formats frequently contain commercially published games. Homebrew, test and public-domain files use the same formats, so a finding only describes the file type.

<a id="asset-firmware"></a>
### `ASSET-FIRMWARE` Firmware or BIOS image

A file whose name or extension matches common firmware or BIOS image naming.

Device firmware and BIOS images are often distributed under restrictive terms.

<a id="asset-font"></a>
### `ASSET-FONT` Font file

A font file. Fonts accompanied by an open font license in the same folder are annotated.

Many commercial fonts may not be redistributed; many others are openly licensed.

<a id="asset-media"></a>
### `ASSET-MEDIA` Audio or video file

An audio or video file.

Music and video are frequent subjects of copyright notices. Many media files are original or openly licensed.

<a id="asset-binary"></a>
### `ASSET-BINARY` Executable or compiled binary

An executable, library or package file, identified by extension or file signature.

Compiled third-party software committed to a repository may be subject to its own license terms.

## Circumvention-related indicators

<a id="circ-keyword"></a>
### `CIRC-KEYWORD` Circumvention-related term or key format

A term or text pattern commonly associated with bypassing technical protection measures.

Section 1201 of the DMCA concerns circumvention of technological protection measures. Such terms also appear in security research, documentation and unrelated contexts.

<a id="circ-keyfile"></a>
### `CIRC-KEYFILE` Key file name

A file whose name matches files that commonly store console or media decryption keys.

Distribution of decryption keys has been the subject of DMCA notices. Only the file name is checked.

## Embedded third-party code

<a id="vendor-license"></a>
### `VENDOR-LICENSE` License file in a subdirectory

A license or notice file outside the repository root, which usually indicates bundled third-party code.

Informational. Bundled code carries its own license terms that users may need to be aware of.

<a id="vendor-copyright"></a>
### `VENDOR-COPYRIGHT` Copyright notice naming another holder

A copyright notice near the top of a file names a holder other than the repository owner.

Informational. Indicates code originally authored by others; this is common and usually licensed.

## Keyword matches

<a id="kw-global"></a>
### `KW-GLOBAL` Keyword match (global list)

A keyword from VIgil's global keyword list was found.

The global list contains terms that sometimes accompany material distributed without permission (for example "leaked" or "confidential"). The terms also appear in many unrelated contexts.

<a id="kw-repo"></a>
### `KW-REPO` Keyword match (repository list)

A keyword configured specifically for this repository was found.

Repository-specific keywords (for example names of third-party works or brands) are set by the VIgil maintainer and listed publicly in repos.yml.

## Not evaluated

- Copied snippets
- Dependency licenses
- Subjective analysis (fair use, etc.)

Subjective questions such as fair use, ownership, or whether similar code was copied require human judgment and are outside the scope of VIgil.
