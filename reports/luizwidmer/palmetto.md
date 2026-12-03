# luizwidmer/palmetto

Analyzed commit: `026035c` (2026-11-28) · Branch: `main` · Detected license: GNU General Public License v3.0 (GPL-3.0)

> Notice: automated static analysis. This report describes signals that were found; it is not a judgment about legality and not legal advice. Legal references are general context about U.S. law, not an assessment of this repository.
> Methodology: [docs/methodology.md](../../docs/methodology.md)

## Summary

| Category | Status |
|---|---|
| Project license | Nothing found |
| DMCA notice history | Nothing found |
| Commonly protected file types | Nothing found |
| Circumvention-related indicators | 5 findings |
| Embedded third-party code | 23 findings |
| Keyword matches | 81 findings |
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

#### Circumvention-related term or key format (`CIRC-KEYWORD`) — 5 findings

> **Legal context:** 17 U.S.C. §1201(a)(2) and §1201(b)(1) concern offering or trafficking in technology primarily designed to circumvent technological protection measures. The periodic exemptions adopted under §1201(a)(1)(C) cover only the act of circumvention, not distributing such technology; a few narrow statutory provisions (for example §1201(f) on interoperability) treat specific cases differently.

> **Common remediation:** If the code or text is designed to bypass a technological protection measure, maintainers commonly remove it from the repository and from its git history.

[About this rule](../../docs/methodology.md#circ-keyword)

- `port/shims/winhttp_offline.cpp`:422 — Matched pattern "crack"
- `port/shims/winhttp_offline.cpp`:455 — Matched pattern "crack"
- `port/test/winhttp_offline_test.cpp`:216 — Matched pattern "crack"
- `port/test/winhttp_offline_test.cpp`:218 — Matched pattern "crack"
- `port/test/winhttp_offline_test.cpp`:595 — Matched pattern "crack"

### Embedded third-party code

#### Copyright notice naming another holder (`VENDOR-COPYRIGHT`) — 18 findings

> **Legal context:** 17 U.S.C. §1202 protects the integrity of copyright management information, such as copyright notices, against removal or alteration.

> **Common remediation:** If the file came from another project, keep its original notice intact and include that project's license text.

[About this rule](../../docs/methodology.md#vendor-copyright)

- `port/test/ffx_api_min.h`:7 — Copyright notice naming a holder other than the repository owner
- `vendor/bcpack-rs/THIRD_PARTY_NOTICES.md`:14 — Copyright notice naming a holder other than the repository owner
- `vendor/bcpack-rs/src/tables.rs`:5 — Copyright notice naming a holder other than the repository owner
- `vendor/xtaskqueue/Include/XAsync.h`:1 — Copyright notice naming a holder other than the repository owner
- `vendor/xtaskqueue/Include/XAsyncProvider.h`:1 — Copyright notice naming a holder other than the repository owner
- `vendor/xtaskqueue/Include/XTaskQueue.h`:1 — Copyright notice naming a holder other than the repository owner
- `vendor/xtaskqueue/Source/Task/ApiRefState.h`:1 — Copyright notice naming a holder other than the repository owner
- `vendor/xtaskqueue/Source/Task/AsyncLib.cpp`:1 — Copyright notice naming a holder other than the repository owner
- `vendor/xtaskqueue/Source/Task/AtomicVector.h`:2 — Copyright notice naming a holder other than the repository owner
- `vendor/xtaskqueue/Source/Task/LocklessQueue.h`:1 — Copyright notice naming a holder other than the repository owner
- `vendor/xtaskqueue/Source/Task/StaticArray.h`:1 — Copyright notice naming a holder other than the repository owner
- `vendor/xtaskqueue/Source/Task/TaskQueue.cpp`:1 — Copyright notice naming a holder other than the repository owner
- `vendor/xtaskqueue/Source/Task/TaskQueueImpl.h`:1 — Copyright notice naming a holder other than the repository owner
- `vendor/xtaskqueue/Source/Task/TaskQueueP.h`:1 — Copyright notice naming a holder other than the repository owner
- `vendor/xtaskqueue/Source/Task/XAsyncProviderPriv.h`:1 — Copyright notice naming a holder other than the repository owner
- `vendor/xtaskqueue/Source/Task/XTaskQueueDiagnostics.h`:1 — Copyright notice naming a holder other than the repository owner
- `vendor/xtaskqueue/Source/Task/XTaskQueuePriv.h`:1 — Copyright notice naming a holder other than the repository owner
- `vendor/xtaskqueue/Source/Task/referenced_ptr.h`:1 — Copyright notice naming a holder other than the repository owner

#### License file in a subdirectory (`VENDOR-LICENSE`) — 5 findings

> **Legal context:** 17 U.S.C. §106 and the bundled code's own license, which usually requires keeping its license text; terms and conditions for use of a work are copyright management information under §1202(c)(6).

> **Common remediation:** If the bundled code's license requires attribution, keep this file with the code and mention it in the project's documentation.

[About this rule](../../docs/methodology.md#vendor-license)

- `vendor/bcpack-rs/LICENSE-APACHE` — A license or notice file outside the repository root, which usually indicates bundled third-party code.
- `vendor/bcpack-rs/LICENSE-MIT` — A license or notice file outside the repository root, which usually indicates bundled third-party code.
- `vendor/xma/COPYING.LGPLv2.1` — A license or notice file outside the repository root, which usually indicates bundled third-party code.
- `vendor/xma/NOTICE.md` — A license or notice file outside the repository root, which usually indicates bundled third-party code.
- `vendor/xtaskqueue/LICENSE` — A license or notice file outside the repository root, which usually indicates bundled third-party code.

### Keyword matches

#### Keyword match (global list) (`KW-GLOBAL`) — 70 findings

> **Legal context:** No specific DMCA provision; such terms can accompany material distributed without the right holder's permission, which 17 U.S.C. §106 reserves to the holder.

> **Common remediation:** If the referenced material belongs to someone else, confirm that it is distributed with permission.

[About this rule](../../docs/methodology.md#kw-global)

- `LICENSE`:65 — Matched keyword "proprietary"
- `LICENSE`:670 — Matched keyword "proprietary"
- `LICENSE`:671 — Matched keyword "proprietary"
- `docs/README.md`:127 — Matched keyword "proprietary"
- `docs/coder.md`:68 — Matched keyword "proprietary"
- `docs/d3d12_vulkan.md`:3656 — Matched keyword "proprietary"
- `docs/d3d12_xs_surface.md`:298 — Matched keyword "proprietary"
- `docs/design.md`:267 — Matched keyword "leaked"
- `docs/fssm_crosscheck.md`:158 — Matched keyword "proprietary"
- `docs/gpu_test_results.md`:11 — Matched keyword "proprietary"
- `docs/gpu_test_results.md`:41 — Matched keyword "proprietary"
- `docs/gpu_test_results.md`:66 — Matched keyword "proprietary"
- `docs/gpu_test_results.md`:79 — Matched keyword "proprietary"
- `docs/present_wiring.md`:78 — Matched keyword "leaked"
- `docs/silent_audio.md`:155 — Matched keyword "proprietary"
- `port/shims/d3d12_vulkan_device.cpp`:299 — Matched keyword "leaked"
- `port/shims/d3d12_vulkan_device.cpp`:577 — Matched keyword "leaked"
- `port/shims/d3d12_vulkan_device.cpp`:682 — Matched keyword "leaked"
- `port/shims/xbox_present.cpp`:484 — Matched keyword "leaked"
- `port/shims/xbox_present.cpp`:1072 — Matched keyword "leaked"
- `port/shims/xbox_present.cpp`:1093 — Matched keyword "leaked"
- `port/test/check_d3d12_trace.py`:55 — Matched keyword "leaked"
- `port/test/crash_unwind_test.cpp`:620 — Matched keyword "leaked"
- `port/test/crash_unwind_test.cpp`:624 — Matched keyword "leaked"
- `port/test/crash_unwind_test.cpp`:625 — Matched keyword "leaked"
- `port/test/crash_unwind_test.cpp`:628 — Matched keyword "leaked"
- `port/test/crash_unwind_test.cpp`:629 — Matched keyword "leaked"
- `port/test/crash_unwind_test.cpp`:677 — Matched keyword "leaked"
- `port/test/d3d12_multithread_test.cpp`:417 — Matched keyword "leaked"
- `port/test/queue_proxy_test.cpp`:1263 — Matched keyword "leaked"
- `port/test/shaders/vs_base_ids.asm`:9 — Matched keyword "leaked"
- `reports/gpu/RX9070XT.txt`:2 — Matched keyword "proprietary"
- `tests/semantic/test_alu_f32_fma_clamp.py`:34 — Matched keyword "proprietary"
- `tests/semantic/test_alu_frexp.py`:31 — Matched keyword "proprietary"
- `tests/semantic/test_alu_perm_b32.py`:33 — Matched keyword "proprietary"
- `tests/semantic/test_buffer_oob_select.py`:1189 — Matched keyword "leaked"
- `tests/semantic/test_carry_exec_mask.py`:208 — Matched keyword "leaked"
- `tests/semantic/test_carry_exec_mask.py`:261 — Matched keyword "leaked"
- `tests/semantic/test_pack_u16.py`:38 — Matched keyword "proprietary"
- `tests/semantic/test_salu_pack_b32.py`:20 — Matched keyword "proprietary"
- `tests/semantic/test_valu_trig_f64.py`:1503 — Matched keyword "leaked"
- `tests/test_bcpack_tables.py`:5 — Matched keyword "proprietary"
- `tests/test_bcpack_tables_bptc.py`:6 — Matched keyword "proprietary"
- `tests/test_d3d12_stubs_generation.py`:6 — Matched keyword "proprietary"
- `tests/test_palmetto_tui.py`:240 — Matched keyword "leaked"
- `tests/test_palmetto_tui.py`:244 — Matched keyword "leaked"
- `tests/test_pe_inspect.py`:823 — Matched keyword "leaked"
- `tests/test_pe_inspect.py`:842 — Matched keyword "leaked"
- `tests/test_pe_inspect.py`:876 — Matched keyword "leaked"
- `tests/test_rsc8_audio.py`:325 — Matched keyword "leaked"
- … and 20 more occurrences

#### Keyword match (game and publisher names) (`KW-PORTWATCH`) — 11 findings

> **Legal context:** 17 U.S.C. §106 reserves reproduction, derivative works and distribution to the right holder; §512(c) is the notice-and-takedown process GitHub applies. Names themselves are trademark matters, outside the DMCA.

> **Common remediation:** If the referenced material belongs to someone else, confirm that it is distributed with permission.

[About this rule](../../docs/methodology.md#kw-portwatch)

- `NOTICE.md`:72 — Matched keyword "GTA6"
- `docs/audio_decode.md`:358 — Matched keyword "GTA6"
- `docs/audio_decode.md`:359 — Matched keyword "GTA6"
- `docs/cleanroom_peers.md`:3 — Matched keyword "GTA6"
- `docs/cleanroom_peers.md`:144 — Matched keyword "GTA6"
- `docs/cleanroom_peers.md`:167 — Matched keyword "GTA VI"
- `docs/cleanroom_peers.md`:169 — Matched keyword "GTA VI"
- `docs/first_visible.md`:81 — Matched keyword "Rockstar"
- `docs/handoff.md`:175 — Matched keyword "GTA6"
- `docs/peer_port_streaming.md`:24 — Matched keyword "GTA VI"
- `tests/test_bcpack_predictor.py`:460 — Matched keyword "GTA6"

---
Generated by [VIgil](../../README.md) — Verification & Integrity Guard for Intellectual Licensing. The history of this report is the git history of this file.
