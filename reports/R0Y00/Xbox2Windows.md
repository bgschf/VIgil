# R0Y00/Xbox2Windows

Analyzed commit: `2398613` (2026-12-02) · Branch: `main` · Detected license: MIT License (MIT)

> Notice: automated static analysis. This report describes signals that were found; it is not a judgment about legality and not legal advice. Legal references are general context about U.S. law, not an assessment of this repository.
> Methodology: [docs/methodology.md](../../docs/methodology.md)

## Summary

| Category | Status |
|---|---|
| Project license | Nothing found |
| DMCA notice history | Nothing found |
| Commonly protected file types | Nothing found |
| Circumvention-related indicators | 6 findings |
| Embedded third-party code | 13 findings |
| Keyword matches | 52 findings |
| Copied snippets | Not evaluated |
| Dependency licenses | Not evaluated |
| Subjective analysis (fair use, etc.) | Not evaluated |

## Details

### Project license

#### Detected project license (`LIC-INFO`) — informational

Legal context: 17 U.S.C. §106 gives the copyright holder exclusive rights; a license grants others permission to use the work under stated terms.

[About this rule](../../docs/methodology.md#lic-info)

- `LICENSE` — Detected license: MIT License (MIT)

### Circumvention-related indicators

#### Circumvention-related term or key format (`CIRC-KEYWORD`) — 6 findings

Legal context: 17 U.S.C. §1201(a)(2) and §1201(b)(1) concern offering or trafficking in technology primarily designed to circumvent technological protection measures. The periodic exemptions adopted under §1201(a)(1)(C) cover only the act of circumvention, not distributing such technology; a few narrow statutory provisions (for example §1201(f) on interoperability) treat specific cases differently.

Common remediation: If the code or text is designed to bypass a technological protection measure, maintainers commonly remove it from the repository and from its git history.

[About this rule](../../docs/methodology.md#circ-keyword)

- `tests/cpu/aes_pclmul_aot_check.py`:139 — Matched pattern "keygen"
- `tests/cpu/aes_pclmul_aot_check.py`:140 — Matched pattern "keygen"
- `tests/cpu/aes_pclmul_aot_check.py`:685 — Matched pattern "keygen"
- `tests/cpu/aes_pclmul_aot_check.py`:686 — Matched pattern "keygen"
- `tools/ffx_version_query.py`:190 — Matched pattern "keygen"
- `tools/ffx_version_query.py`:2392 — Matched pattern "keygen"

### Embedded third-party code

#### Copyright notice naming another holder (`VENDOR-COPYRIGHT`) — 11 findings

Legal context: 17 U.S.C. §1202 protects the integrity of copyright management information, such as copyright notices, against removal or alteration.

Common remediation: If the file came from another project, keep its original notice intact and include that project's license text.

[About this rule](../../docs/methodology.md#vendor-copyright)

- `src/gfx1013_isa_tables.inl`:4 — Copyright notice naming a holder other than the repository owner
- `src/startup_stubs/THIRD_PARTY_NOTICES.md`:12 — Copyright notice naming a holder other than the repository owner
- `src/startup_stubs/bcpack_tables_extra.inl`:4 — Copyright notice naming a holder other than the repository owner
- `src/startup_stubs/gfx10_layout.h`:13 — Copyright notice naming a holder other than the repository owner
- `tests/cpu/archive/blast/blast.c`:2 — Copyright notice naming a holder other than the repository owner
- `tests/cpu/archive/blast/blast.h`:2 — Copyright notice naming a holder other than the repository owner
- `tests/startup_address_console_check.py`:29 — Copyright notice naming a holder other than the repository owner
- `tests/startup_gfx10_layout_check.cpp`:14 — Copyright notice naming a holder other than the repository owner
- `tests/startup_gfx10_volume_check.cpp`:23 — Copyright notice naming a holder other than the repository owner
- `tools/_bcpack_rans/THIRD_PARTY_NOTICES.md`:14 — Copyright notice naming a holder other than the repository owner
- `tools/_bcpack_rans/bcpack_tables.py`:9 — Copyright notice naming a holder other than the repository owner

#### License file in a subdirectory (`VENDOR-LICENSE`) — 2 findings

Legal context: 17 U.S.C. §106 and the bundled code's own license, which usually requires keeping its license text; terms and conditions for use of a work are copyright management information under §1202(c)(6).

Common remediation: If the bundled code's license requires attribution, keep this file with the code and mention it in the project's documentation.

[About this rule](../../docs/methodology.md#vendor-license)

- `tools/_bcpack_rans/LICENSE-APACHE` — A license or notice file outside the repository root, which usually indicates bundled third-party code.
- `tools/_bcpack_rans/LICENSE-MIT` — A license or notice file outside the repository root, which usually indicates bundled third-party code.

### Keyword matches

#### Keyword match (global list) (`KW-GLOBAL`) — 52 findings

Legal context: No specific DMCA provision; such terms can accompany material distributed without the right holder's permission, which 17 U.S.C. §106 reserves to the holder.

Common remediation: If the referenced material belongs to someone else, confirm that it is distributed with permission.

[About this rule](../../docs/methodology.md#kw-global)

- `CMakeLists.txt`:1205 — Matched keyword "leaked"
- `src/startup_stubs/d3d12_teardown.h`:16 — Matched keyword "leaked"
- `src/startup_stubs/linear_buffer_backing.h`:1329 — Matched keyword "leaked"
- `tests/bink_frame_aot_cli_check.py`:413 — Matched keyword "leaked"
- `tests/bink_frame_aot_cli_check.py`:414 — Matched keyword "leaked"
- `tests/bink_frame_aot_cli_check.py`:415 — Matched keyword "leaked"
- `tests/clear_census_unit_check.cpp`:166 — Matched keyword "leaked"
- `tests/cpu/archive/texture_gpu.cpp`:49 — Matched keyword "leaked"
- `tests/cpu/switch_frame_ptr_check.py`:180 — Matched keyword "leaked"
- `tests/cpu_call_aot_cli_check.py`:794 — Matched keyword "leaked"
- `tests/cpu_call_aot_cli_check.py`:795 — Matched keyword "leaked"
- `tests/cpu_call_aot_cli_check.py`:796 — Matched keyword "leaked"
- `tests/cpu_leaf_aot_cli_check.py`:597 — Matched keyword "leaked"
- `tests/cpu_leaf_aot_cli_check.py`:598 — Matched keyword "leaked"
- `tests/cpu_leaf_aot_cli_check.py`:599 — Matched keyword "leaked"
- `tests/ffx_create_context_cli_check.py`:485 — Matched keyword "leaked"
- `tests/ffx_create_context_cli_check.py`:486 — Matched keyword "leaked"
- `tests/ffx_create_context_cli_check.py`:487 — Matched keyword "leaked"
- `tests/form_coverage_check.py`:268 — Matched keyword "leaked"
- `tests/form_coverage_check.py`:269 — Matched keyword "leaked"
- `tests/form_coverage_check.py`:1324 — Matched keyword "leaked"
- `tests/gdk_platform_profiles_check.py`:133 — Matched keyword "leaked"
- `tests/mesh_shader_pipeline_draw.cpp`:229 — Matched keyword "leaked"
- `tests/pixel_aot_check.py`:15013 — Matched keyword "leaked"
- `tests/startup_clear_census_check.cpp`:238 — Matched keyword "leaked"
- `tests/startup_exit_report_check.py`:79 — Matched keyword "leaked"
- `tests/startup_exit_report_check.py`:113 — Matched keyword "leaked"
- `tests/startup_image_load_d16_check.py`:1201 — Matched keyword "leaked"
- `tests/startup_image_load_d16_check.py`:1204 — Matched keyword "leaked"
- `tests/startup_image_load_d16_check.py`:1211 — Matched keyword "leaked"
- `tests/startup_import_gfx10_tables_cli_check.py`:551 — Matched keyword "leaked"
- `tests/startup_import_gfx10_tables_cli_check.py`:552 — Matched keyword "leaked"
- `tests/startup_import_gfx10_tables_cli_check.py`:553 — Matched keyword "leaked"
- `tests/startup_slot148_acceptance.cpp`:522 — Matched keyword "leaked"
- `tests/startup_slot148_acceptance.cpp`:578 — Matched keyword "leaked"
- `tests/startup_triage_run_check.py`:114 — Matched keyword "leaked"
- `tests/startup_triage_run_check.py`:163 — Matched keyword "leaked"
- `tests/startup_triage_run_check.py`:307 — Matched keyword "leaked"
- `tests/startup_triage_run_check.py`:535 — Matched keyword "leaked"
- `tests/startup_ui_regression_matrix_cli_check.py`:571 — Matched keyword "leaked"
- `tests/startup_xmem_section_buffer_meta_check.py`:57 — Matched keyword "leaked"
- `tests/startup_xmem_section_buffer_meta_check.py`:58 — Matched keyword "leaked"
- `tests/startup_xmem_section_buffer_meta_check.py`:135 — Matched keyword "leaked"
- `tests/startup_xmem_section_buffer_meta_check.py`:280 — Matched keyword "leaked"
- `tests/startup_xmem_section_buffer_meta_check.py`:281 — Matched keyword "leaked"
- `tests/startup_xmem_section_buffer_meta_check.py`:282 — Matched keyword "leaked"
- `tests/startup_xmem_section_buffer_meta_check.py`:283 — Matched keyword "leaked"
- `tests/startup_xmem_section_buffer_meta_check.py`:289 — Matched keyword "leaked"
- `tests/startup_xmem_section_buffer_meta_check.py`:290 — Matched keyword "leaked"
- `tests/startup_xmem_section_buffer_meta_check.py`:294 — Matched keyword "leaked"
- … and 2 more occurrences

---
Generated by [VIgil](../../README.md) — Verification & Integrity Guard for Intellectual Licensing. The history of this report is the git history of this file.
