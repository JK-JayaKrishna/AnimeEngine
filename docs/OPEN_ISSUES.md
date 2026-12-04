# OPEN_ISSUES – Animation Engine

Open questions, risks and unknowns. Pending **decisions** are tracked in [DECISIONS.md](DECISIONS.md) Part 2 and only referenced here.

Status values: **Open**, **Monitoring**, **Closed** (closing needs evidence or owner decision).

---

## Part 1 – Open issues

| ID | Issue | Type | Raised | Status | Next step / owner |
|---|---|---|---|---|---|
| OI-002 | **Python 3.15.2 is the only Python installed.** Compatibility of candidate libraries (e.g. OpenCV, MediaPipe) with 3.15, and with Blender 5.3's bundled Python, is unknown. **Update 2026-12-05 (PH0-002):** Blender 5.3.0 bundles **Python 3.13.13** (verified locally); the system Python is 3.15.2. Python 3.15 is **not officially listed** as supported by OpenCV-Python (listed range ends at 3.14) or MediaPipe ("3.9--3.14"), and pycolmap has no 3.15 wheel. OpenCV-Python and MediaPipe list 3.13 as supported. **Runtime compatibility was not tested for any package on any Python.** Python 3.13 is a **proposal for further evaluation only**, not a decision. Evidence: TEST_REPORT.md, PH0-002 section E2/E4. | Technical unknown | 2026-12-04 | **Open** | Compatibility test task (D-009) → decision P-007. A separately approved isolated runtime test is still required. |
| OI-003 | **No version control.** Git is not installed and the folder is not a repository, so there are no checkpoints/rollback (Blueprint §11 asks for checkpoints before major changes). | Process risk | 2026-12-04 | **Monitoring** | Git is outside the approved project scope (D-011); the risk is accepted for now. Revisit only if the owner changes D-011. (Former pending decision P-008 is retired.) |
| OI-004 | **No test reference images.** Phase 0 needs one human multi-view set and one anime turnaround set (Blueprint §8 Phase 0, §15). None exist in the project. A test-assets folder location is not defined. | Missing input | 2026-12-04 | **Open** | Owner to supply or approve sources; folder location to be decided. |
| OI-005 | **Blueprint numbering mismatch.** The blueprint's table of contents lists 16 sections whose numbers/titles do not match the body headings (e.g. contents "9. Complete development roadmap" vs body "8. Complete development roadmap"; contents "14. Phase 0 deliverables" vs body "13. Phase 0 deliverables"; body §15 "Definition of the first end-to-end proof" is not in the contents list). All docs reference **body** heading numbers. | Documentation | 2026-12-04 | **Open** | Owner/ChatGPT to correct in a future blueprint version if desired. Original blueprint is not modified (D-012). |
| OI-006 | **Quality gates are not mapped to phase numbers in the blueprint.** Gates 0–7 (§9.2) vs Phases 0–10 (§8). The mapping in ROADMAP.md is inferred from gate wording; Phases 4, 8 and 10 have no named gate. | Documentation / governance | 2026-12-04 | **Open** | Owner/ChatGPT to confirm mapping. |
| OI-007 | **Hardware performance is unmeasured.** No benchmarks yet for Blender render engines, mesh density or GPU tools on the GTX 1650 Ti (4 GB VRAM) / 16 GB RAM. **Update 2026-12-05 (PH0-002):** hardware re-verified (GTX 1650 Ti 4,096 MiB, compute capability 7.5, driver 621.47; 15.37 GB usable RAM, 6.80 GB free at inspection; page file 1,664 MB). Still no benchmarks; all performance statements in the PH0-002 audit are **estimates**. Untested GPU rendering and encoding are tracked separately in OI-017. | Technical unknown | 2026-12-04 | **Open** | Phase 0 benchmark task (Blueprint §12.1). |
| OI-008 | **Tool licences not yet reviewed.** Commercial use is not planned (D-007), which may widen the set of usable tools, but each candidate's licence still needs checking and recording. **Update 2026-12-05 (PH0-002):** COLMAP licence status is **unresolved**. GitHub's licence API returned `NOASSERTION`, which is not proof of no licence; no licence file was read. The installed FFmpeg 9.1 build is configured with `--enable-gpl`. Other candidate licences were not reviewed. | Technical unknown | 2026-12-04 | **Open** | Part of D0.3 technology evaluation. |
| OI-009 | **Blender not on PATH.** Blender 5.3 is installed but `blender` is not on the system PATH; scripts would need its full path. **Update 2026-12-05 (PH0-002):** re-verified: `C:\Program Files\Blender Foundation\Blender 5.3\blender.exe` (Blender 5.3.0, hash `02f0899d78e3`); `PATH contains blender: False`. | Environment | 2026-12-04 | **Open** | Address in D0.7 setup plan. |
| OI-010 | **Anime landmark / analysis tooling maturity unknown.** Blueprint lists MediaPipe for human faces only; no candidate tool is listed for anime-drawing landmark detection. | Technical unknown | 2026-12-04 | **Open** | Phase 0 research for Pipeline B. |
| OI-011 | **Base meshes / templates not identified.** Pipelines A and B both depend on human and anime base meshes (Blueprint §5, Phase 2). Source, licence and topology quality are unknown. | Technical unknown | 2026-12-04 | **Open** | Phase 0 research. |
| OI-012 | **Confirm reading of "approved Phase 0–10 sequence".** Recorded as D-014 (order only). | Governance | 2026-12-04 | **Open** | Owner to confirm. |
| OI-013 | **Blueprint owner review checklist only partly answered** (see DECISIONS.md, "Review checklist" table). | Governance | 2026-12-04 | **Open** | Owner review. |
| OI-014 | **Blender official system and GPU-rendering requirements are unverified.** During PH0-002 the official pages (docs.blender.org GPU rendering and requirements pages, blender.org/download/requirements, Blender 5.3 Python API release notes) returned HTTP 403. A direct retry was blocked by the permission system and not attempted again. | Technical unknown | 2026-12-05 | **Open** | Verify from an accessible official source (e.g. owner opens the pages, or an approved alternative method). |
| OI-015 | **Two-GPU laptop configuration.** Verified locally: the AMD Radeon built-in GPU drives the 1920x1080 display; the NVIDIA GTX 1650 Ti is the dedicated GPU. Which GPU Blender's viewport uses is **unknown**. Blender's display setting is `VULKAN` (factory default). | Environment / technical unknown | 2026-12-05 | **Open** | Check in a separately approved task; no Windows graphics settings are to be changed without approval. |
| OI-016 | **Project stored on an HDD.** Verified locally: `D:\Anime App` is on the TOSHIBA MQ04ABF100 HDD; the Samsung SSD (C:) has 139.0 GB free. Slower writes for frame sequences and caches on the HDD are an **estimate** (not measured). | Environment / decision needed | 2026-12-05 | **Open** | Owner to decide where heavy outputs (renders, caches) should live. Not decided. |
| OI-017 | **Cycles GPU rendering and NVIDIA hardware video encoding are untested.** Verified only that Cycles **detects** the GTX 1650 Ti via CUDA and OptiX, and that FFmpeg 9.1 lists `h264_nvenc`, `hevc_nvenc` and `av1_nvenc`. No GPU render or NVENC encode was run, so success is **not verified**. | Technical unknown | 2026-12-05 | **Open** | Separately approved GPU render check and encoding check. |

## Part 2 – Project risks (Blueprint §12)

All risks below are **Open / Monitoring**. Mitigations are the blueprint's proposals (**Proposed**).

| ID | Risk | Why it matters | Mitigation / decision (Proposed) |
|---|---|---|---|
| R-01 | Single image lacks depth | Back/side surfaces are not present in pixels | Require multiple views or use base model + guided manual correction |
| R-02 | Anime drawings are stylized | Photogrammetry assumptions may fail on flat line art | Use anime-specific templates and multi-view fitting; test early |
| R-03 | Face likeness loss | Generic topology and fitting can alter identity | Keep reference comparisons, editable controls and approval checkpoints |
| R-04 | Hair and clothing complexity | Many layers, thin shapes and occlusion | Build separate geometry systems and manual correction tools |
| R-05 | Rigging quality | Bad weights cause ugly joint deformation | Test poses, weight-correction UI and acceptance gate |
| R-06 | Animation quality | Simple keyframes may look mechanical | Use action design, timing, arcs, overlap, secondary motion and iterative review |
| R-07 | Hardware limits | Dense meshes, simulations and high-quality renders can exceed available resources. | Start with low-poly proxies, modest resolution, render settings and optional heavier offline stages. |
| R-08 | Scope growth | A full anime production pipeline is very large | Deliver one verified vertical slice before expanding |
| R-09 | Tool/version changes | APIs and add-ons can change | Pin versions and maintain setup/compatibility tests |
| R-10 | Unclear AI boundary | Some vision tools use trained ML but do not generate images | Classify every dependency as traditional CV, ML analysis or generative; get approval. (Owner decisions D-003/D-004 now define the boundary.) |

## Part 3 – Closed issues

| ID | Issue | Raised | Closed | Resolution |
|---|---|---|---|---|
| OI-001 | **`CLAUDE.md` was empty (0 bytes).** During the initial inspection on 2026-12-04 it contained 6,272 bytes. At the start of PH0-001 it was 0 bytes (last modified 23:15:21). Claude Code did not write to it, and it was left unchanged during PH0-001. | 2026-12-04 | 2026-12-04 | Owner approved restoration after PH0-001. Restored from the text Claude Code read during the initial inspection. Restored size: 6,272 bytes, the same as the original size (SHA-256 after restore: `7C02C828…0EE30E2D`). The original file's hash was never recorded, so the restored text was **not** verified byte-for-byte against the original; the matching size is supporting evidence only. **Current state** (after the owner-approved PH0-001 CLAUDE.md corrections): 6,836 bytes, SHA-256 `F3F82B96F062F011F4C9068E9DF30FD49D69DA0E46B6F1716E909A04B68163FC`. |
