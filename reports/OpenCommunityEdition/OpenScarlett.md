# OpenCommunityEdition/OpenScarlett

Analyzed commit: `e043ba4` (2026-11-25) · Branch: `main` · Detected license: GNU Affero General Public License v3.0 (AGPL-3.0)

> Notice: automated static analysis. This report describes signals that were found; it is not a judgment about legality and not legal advice. Legal references are general context about U.S. law, not an assessment of this repository.
> Methodology: [docs/methodology.md](../../docs/methodology.md)

## Summary

| Category | Status |
|---|---|
| Project license | Nothing found |
| DMCA notice history | Nothing found |
| Commonly protected file types | Nothing found |
| Circumvention-related indicators | Nothing found |
| Embedded third-party code | 38 findings |
| Keyword matches | 7 findings |
| Copied snippets | Not evaluated |
| Dependency licenses | Not evaluated |
| Subjective analysis (fair use, etc.) | Not evaluated |

## Details

### Project license

#### Detected project license (`LIC-INFO`) — informational

> **Legal context:** 17 U.S.C. §106 gives the copyright holder exclusive rights; a license grants others permission to use the work under stated terms.

[About this rule](../../docs/methodology.md#lic-info)

- `LICENSE` — Detected license: GNU Affero General Public License v3.0 (AGPL-3.0)

### Embedded third-party code

#### Copyright notice naming another holder (`VENDOR-COPYRIGHT`) — 36 findings

> **Legal context:** 17 U.S.C. §1202 protects the integrity of copyright management information, such as copyright notices, against removal or alteration.

> **Common remediation:** If the file came from another project, keep its original notice intact and include that project's license text.

[About this rule](../../docs/methodology.md#vendor-copyright)

- `LICENSES/AGPL-3.0-or-later.txt`:4 — Copyright notice naming a holder other than the repository owner
- `LICENSES/LGPL-2.1-or-later.txt`:5 — Copyright notice naming a holder other than the repository owner
- `third_party/dxil-spirv-llvm-math-intrinsics.patch`:7 — Copyright notice naming a holder other than the repository owner
- `third_party/libHttpClient-task/Include/XAsync.h`:1 — Copyright notice naming a holder other than the repository owner
- `third_party/libHttpClient-task/Include/XAsyncProvider.h`:1 — Copyright notice naming a holder other than the repository owner
- `third_party/libHttpClient-task/Include/XTaskQueue.h`:1 — Copyright notice naming a holder other than the repository owner
- `third_party/libHttpClient-task/Source/Task/AsyncLib.cpp`:1 — Copyright notice naming a holder other than the repository owner
- `third_party/libHttpClient-task/Source/Task/AtomicVector.h`:2 — Copyright notice naming a holder other than the repository owner
- `third_party/libHttpClient-task/Source/Task/LocklessQueue.h`:1 — Copyright notice naming a holder other than the repository owner
- `third_party/libHttpClient-task/Source/Task/StaticArray.h`:1 — Copyright notice naming a holder other than the repository owner
- `third_party/libHttpClient-task/Source/Task/TaskQueue.cpp`:1 — Copyright notice naming a holder other than the repository owner
- `third_party/libHttpClient-task/Source/Task/TaskQueueImpl.h`:1 — Copyright notice naming a holder other than the repository owner
- `third_party/libHttpClient-task/Source/Task/TaskQueueP.h`:1 — Copyright notice naming a holder other than the repository owner
- `third_party/libHttpClient-task/Source/Task/XAsyncProviderPriv.h`:1 — Copyright notice naming a holder other than the repository owner
- `third_party/libHttpClient-task/Source/Task/XTaskQueueDiagnostics.h`:1 — Copyright notice naming a holder other than the repository owner
- `third_party/libHttpClient-task/Source/Task/XTaskQueuePriv.h`:1 — Copyright notice naming a holder other than the repository owner
- `third_party/libHttpClient-task/Source/Task/referenced_ptr.h`:1 — Copyright notice naming a holder other than the repository owner
- `third_party/zlib/adler32.c`:2 — Copyright notice naming a holder other than the repository owner
- `third_party/zlib/compress.c`:2 — Copyright notice naming a holder other than the repository owner
- `third_party/zlib/crc32.c`:2 — Copyright notice naming a holder other than the repository owner
- `third_party/zlib/deflate.c`:2 — Copyright notice naming a holder other than the repository owner
- `third_party/zlib/deflate.h`:2 — Copyright notice naming a holder other than the repository owner
- `third_party/zlib/gzguts.h`:2 — Copyright notice naming a holder other than the repository owner
- `third_party/zlib/infback.c`:2 — Copyright notice naming a holder other than the repository owner
- `third_party/zlib/inffast.c`:2 — Copyright notice naming a holder other than the repository owner
- `third_party/zlib/inffast.h`:2 — Copyright notice naming a holder other than the repository owner
- `third_party/zlib/inflate.c`:2 — Copyright notice naming a holder other than the repository owner
- `third_party/zlib/inflate.h`:2 — Copyright notice naming a holder other than the repository owner
- `third_party/zlib/inftrees.c`:2 — Copyright notice naming a holder other than the repository owner
- `third_party/zlib/inftrees.h`:2 — Copyright notice naming a holder other than the repository owner
- `third_party/zlib/trees.c`:2 — Copyright notice naming a holder other than the repository owner
- `third_party/zlib/uncompr.c`:2 — Copyright notice naming a holder other than the repository owner
- `third_party/zlib/zconf.h`:2 — Copyright notice naming a holder other than the repository owner
- `third_party/zlib/zlib.h`:4 — Copyright notice naming a holder other than the repository owner
- `third_party/zlib/zutil.c`:2 — Copyright notice naming a holder other than the repository owner
- `third_party/zlib/zutil.h`:2 — Copyright notice naming a holder other than the repository owner

#### License file in a subdirectory (`VENDOR-LICENSE`) — 2 findings

> **Legal context:** 17 U.S.C. §106 and the bundled code's own license, which usually requires keeping its license text; terms and conditions for use of a work are copyright management information under §1202(c)(6).

> **Common remediation:** If the bundled code's license requires attribution, keep this file with the code and mention it in the project's documentation.

[About this rule](../../docs/methodology.md#vendor-license)

- `third_party/libHttpClient-task/LICENSE.md` — A license or notice file outside the repository root, which usually indicates bundled third-party code.
- `third_party/zlib/LICENSE` — A license or notice file outside the repository root, which usually indicates bundled third-party code.

### Keyword matches

#### Keyword match (global list) (`KW-GLOBAL`) — 7 findings

> **Legal context:** No specific DMCA provision; such terms can accompany material distributed without the right holder's permission, which 17 U.S.C. §106 reserves to the holder.

> **Common remediation:** If the referenced material belongs to someone else, confirm that it is distributed with permission.

[About this rule](../../docs/methodology.md#kw-global)

- `LICENSES/LGPL-2.1-or-later.txt`:115 — Matched keyword "proprietary"
- `third_party/libHttpClient-task/Include/XAsync.h`:75 — Matched keyword "internal use only"
- `third_party/libHttpClient-task/Source/Task/LocklessQueue.h`:154 — Matched keyword "leaked"
- `third_party/libHttpClient-task/Source/Task/LocklessQueue.h`:258 — Matched keyword "leaked"
- `third_party/libHttpClient-task/Source/Task/TaskQueueImpl.h`:25 — Matched keyword "leaked"
- `third_party/libHttpClient-task/Source/Task/XTaskQueuePriv.h`:192 — Matched keyword "leaked"
- `tools/check-files`:15 — Matched keyword "confidential"

---
Generated by [VIgil](../../README.md) — Verification & Integrity Guard for Intellectual Licensing. The history of this report is the git history of this file.
