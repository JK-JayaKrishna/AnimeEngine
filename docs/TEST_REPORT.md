# TEST_REPORT

**No software tests exist or have been run.** There is no source code yet. This file holds (1) the blueprint's planned test strategy and (2) actual validation results for each task.

---

## Part 1 – Test strategy (Blueprint §9) – Proposed

### 1.1 Required test categories (Blueprint §9.1)

| Test type | What to verify |
|---|---|
| Input tests | Supported formats, corrupt files, resolution, orientation, missing views. |
| Analysis tests | Landmark accuracy, silhouette extraction, confidence display, manual edit persistence. |
| Geometry tests | No broken mesh, flipped normals, holes where not intended, bad scale or severe intersections. |
| Appearance tests | Reference similarity from front/side/back/3-4, color and costume consistency. |
| Rig tests | Bone hierarchy, weights, joint bends, mesh clipping and deformation. |
| Animation tests | Timing, foot sliding, pose transitions, root motion, continuity. |
| Camera tests | Orbit direction, target lock, framing, no unexpected clipping. |
| Render tests | Correct frame count, dimensions, frame rate, audio/video output if included. |
| Regression tests | Previously approved character and scene projects still open and render correctly. |

### 1.2 Quality gates and acceptance rule

Quality gates 0–7 are listed in [ROADMAP.md](ROADMAP.md#quality-gates-blueprint-92).

**Acceptance rule (Blueprint §9.2):** A phase is not complete because code was written. It is complete only when its deliverable runs, tests pass, visual output is reviewed and the user approves it.

### 1.3 Test assets

Sample input assets and expected outputs are to be stored in a controlled test-assets folder (Blueprint §11). Folder location and test images are not yet defined (OI-004).

---

## Part 2 – Validation results

### PH0-001 – Documentation validation (2026-12-04)

**Type:** documentation checks only. No software tests were run or claimed.

The validation scripts were temporary, read-only Python scripts (standard library only) kept outside the project, in Claude Code's session scratch folder. They are not project code.

| # | Check | Command | Executed | Result | Output / notes |
|---|---|---|---|---|---|
| V1 | Hash originals before work | `Get-FileHash CLAUDE.md, Blueprint.docx -Algorithm SHA256` | Yes | Recorded | Blueprint `AEE8F883…CEE18F2`; CLAUDE.md `E3B0C442…7852B855` (= SHA-256 of an **empty** file; see OI-001) |
| V2 | All expected files exist | `python -I validate_docs.py "D:\Anime App" <blueprint text>` (check 1) | Yes | **PASS** | 13/13 present |
| V3 | Relative links and `#anchors` resolve | same script (check 2) | Yes | **PASS** | 38 links, 0 broken (external URLs not checked) |
| V4 | Phase sections and status table are 0..10 in order | same script (checks 3, 3b) | Yes | **PASS** | `[0, 1, …, 10]` |
| V5 | Gates 0..7 in order | same script (check 3c) | Yes | **PASS** | `[0, …, 7]` |
| V6 | Decision IDs unique and sequential | same script (checks 4a, 4b) | Yes | **PASS** | D-001…D-014; P-001…P-010 |
| V7 | Every referenced D-/P- ID is defined | same script (check 4c) | Yes | **PASS** | 24 distinct references, 0 undefined |
| V8 | Approved and pending decisions kept separate and labelled | same script (checks 4d–4f) | Yes | **PASS** | 14 Approved rows, 10 Pending rows, no cross-placement |
| V9 | Every referenced OI- ID is defined | same script (check 5) | Yes | **PASS** | 13 defined, 0 undefined |
| V10 | No phase/task marked completed/passed/accepted | same script (check 6) | Yes | **FAIL → reviewed, false positive** | Only hit: PROJECT_MASTER roles table, "invent completed results", which is a *must-not* rule, not a completion claim |
| V11 | Blueprint §8 roadmap lines transferred | same script (check 7a) | Yes | **PASS** | 90/90 lines found |
| V12 | Blueprint §9.2 gate wording transferred | same script (check 7b) | Yes | **PASS** (after fix) | First run: Gate 0 said "Owner" instead of "User". Restored blueprint wording. |
| V13 | Blueprint §12 risk table transferred | same script (check 7c) | Yes | **PASS** (after fix) | First run 27/30 (R-07, R-10 paraphrased). Restored blueprint wording. 30/30 now. |
| V14 | Blueprint §5.1/§5.2 pipeline tables transferred | same script (check 7d) | Yes | **FAIL → reviewed, heading-only** | 28/30. The 2 misses are the section **headings** (reworded to arrows); all table cells match |
| V15 | Overall blueprint line coverage | `python -I coverage.py "D:\Anime App" <blueprint text>` | Yes | Informational | 378 of 520 blueprint lines (>20 chars) found word-for-word after normalising punctuation/UK–US spelling. First run was 352/520 and showed §9.1, §10.2, §16 and two framing sentences missing; these were added. Remaining misses were manually reviewed: section headings, Telugu sentences translated to English, the blueprint's own contents list and review checklist (answered in DECISIONS.md), and light rewording that keeps the same meaning. |
| V16 | Originals unchanged after work | `Get-FileHash` (repeat of V1) + `Get-Item` | Yes | **PASS** | Both hashes identical to V1; blueprint 55,444 bytes, last modified 2026-12-04 22:09:14; CLAUDE.md 0 bytes, last modified 23:15:21 (before PH0-001 began) |

**Not checked:** external URLs (no network checks in scope); Markdown rendering in a viewer; owner review of meaning (requires owner).

**Summary:** 15 of 17 automated checks passed. The 2 failures were reviewed by hand: one false positive and one difference in heading wording only. No software tests apply to this task.

---

### PH0-002 – Environment & compatibility audit evidence (2026-12-05) – Owner Accepted

**Type:** read-only environment inspection and documentation research. **No software tests, package installs, runtime compatibility tests, GPU renders or benchmarks were run.** Inspection time: 2026-12-05 00:35–00:50 IST (UTC+05:30).

**Labels:**
- **Verified locally** = a command was run on this PC and the output is quoted.
- **Official source** = read from an official page or package index on 2026-12-05.
- **Estimate** = not measured.
- For packages: **(a)** officially listed as supported; **(b)** compatible wheel/tag appears available; **(c)** runtime compatibility not tested. A downloadable wheel does not prove successful installation or execution.

#### E1 – Hardware and OS (verified locally)

| Item | Command | Actual output / extracted values |
|---|---|---|
| OS | `Get-CimInstance Win32_OperatingSystem`; registry `CurrentVersion` | `Microsoft Windows 11 Home Single Language \| Version 10.0.26300 \| Build 26300 \| 64-bit`; `DisplayVersion=26H2 UBR=9974` |
| CPU | `Get-CimInstance Win32_Processor` | `AMD Ryzen 7 4800H with Radeon Graphics \| Cores 8 \| Threads 16 \| MaxClock 2900 MHz` |
| RAM | `Get-CimInstance Win32_PhysicalMemory`, `Win32_OperatingSystem` | 2 × 8 GB @ 3200 MHz (`M471A1K43DB1-CWE`, `CB8GS3200.C8TT`); installed 16.0 GB; usable 15.37 GB; free at inspection 6.80 GB |
| Page file | `Get-CimInstance Win32_PageFileUsage` | `C:\pagefile.sys: allocated 1664 MB` |
| GPUs | `Get-CimInstance Win32_VideoController`; `nvidia-smi --query-gpu=…` | `NVIDIA GeForce GTX 1650 Ti, 4096 MiB, 0 MiB, 621.47, 7.5, 3` (name, VRAM, used, driver, compute capability, PCIe gen); `CUDA UMD Version: 13.5`; AMD Radeon(TM) Graphics drives the 1920x1080 display |
| CUDA toolkit | `Get-Command nvcc`; `$env:CUDA_PATH` | Not found / empty (driver only) |
| Disks | `Get-CimInstance Win32_LogicalDisk`; `Get-PhysicalDisk`; `Get-Partition` | C: (Samsung SSD) 139.0 GB free; **D: (project) on TOSHIBA MQ04ABF100 HDD**, 188.6 GB free; E:/F:/G: also on the HDD |

#### E2 – Python and Blender (verified locally)

| Item | Command | Actual output / extracted values |
|---|---|---|
| System Python | `py -0p`; `python -I -c "sys.version…"`; `python -I -m pip list` | `-V:3.15 * C:\Python315\python.exe`; `3.15.2 (tags/v3.15.2:5e58eaa, Oct 25 2026…)`; `Py_GIL_DISABLED: 0`; packages: `pip 26.2.2` only |
| Blender version | `blender.exe --version` | `Blender 5.3.0`, `build date: 2026-11-10`, `build hash: 02f0899d78e3`, `build branch: blender-v5.3-release` |
| Blender path | Folder listing | `C:\Program Files\Blender Foundation\Blender 5.3\blender.exe` (not on PATH) |
| Bundled Python | `"…\5.3\python\bin\python.exe" -I -c "sys.version"`; listing of its packages folder | `3.13.13 (main, Sep 28 2026…)`; `python313.dll`; `numpy-2.3.4` (no OpenCV/MediaPipe) |
| Python API | `blender --background --factory-startup --python-expr …` | `BPY_OK 5.3.0`, `PYTHON 3.13.13`, `NUMPY 2.3.4` |
| Render engines | `blender --background --factory-startup --python engines.py` (scratch script, outside the project) | `SET_OK BLENDER_EEVEE`, `SET_OK BLENDER_WORKBENCH`, `SET_OK CYCLES`: **selection only, no render** |
| Cycles devices | Same `--python-expr` run | `CUDA [('NVIDIA GeForce GTX 1650 Ti', 'CUDA')]`, `OPTIX [('NVIDIA GeForce GTX 1650 Ti', 'OPTIX')]`: **detection only** |
| GPU backend / warnings | Same run | `GPU_BACKEND VULKAN` (factory default setting); `WARNING HIPEW initialization failed: Error opening HIP dynamic library` |

Evidence-handling note: one `--python-expr` run printed an engine list that had been hard-coded in the script, not read from Blender. That output was discarded and replaced by the `engines.py` result above.

#### E3 – Local tool presence (verified locally)

| Tool | Command | Result |
|---|---|---|
| FFmpeg | `ffmpeg -version`, `-encoders`, `-hwaccels` | `ffmpeg version 9.1-essentials_build-www.gyan.dev` (via Chocolatey). Config includes `--enable-gpl --enable-nvenc`. Encoders listed: libx264, libx265, libvpx-vp9, prores, ffv1, png, h264_nvenc, hevc_nvenc, av1_nvenc. Hardware acceleration methods: cuda, dxva2, qsv, d3d11va, d3d12va, amf, vaapi. |
| COLMAP | `Get-Command colmap`; folder search | Not found |
| cv2 / mediapipe / pycolmap / numpy | `importlib.util.find_spec` in both Pythons | System 3.15: all `NOT FOUND`. Blender 3.13: numpy `FOUND`, others `NOT FOUND`. |

#### E4 – Package compatibility (official sources, checked 2026-12-05)

| Package | Source URL | Python 3.15 | Python 3.13 (Blender's) |
|---|---|---|---|
| opencv-python 5.1.0.95 (2026-11-17) | https://pypi.org/project/opencv-python/ | (a) **Not listed** (classifiers 3.6–3.14; the `cp37-abi3` wheel needs ≥3.7, so the effective supported range is 3.7–3.14). (b) Yes, `cp37-abi3-win_amd64`. (c) Not tested. | (a) Listed. (b) Yes. (c) Not tested. |
| mediapipe 1.3.0 (2026-12-03) | https://pypi.org/project/mediapipe/; https://developers.google.com/edge/mediapipe/solutions/setup_python ("Python: version 3.9 or later (3.9--3.14)"; Windows x86_64 listed) | (a) **Not listed.** (b) Yes, `py3-none-win_amd64` (no Python limit in the tag). (c) Not tested. | (a) Listed. (b) Yes. (c) Not tested. |
| pycolmap 4.2.1 | https://pypi.org/project/pycolmap/ | (a) No statement found. (b) **No** (Windows wheels cp310–cp314 only). (c) Not tested. | (a) No statement found. (b) Yes, `cp313`. (c) Not tested. |
| numpy 2.5.5 | https://pypi.org/project/numpy/ | (a) Listed. (b) Yes, `cp315`. (c) Not tested. | (a) Listed. (b) Yes. (c) Not tested. |
| COLMAP 4.2.1 (2026-09-29) | https://github.com/colmap/colmap/releases; https://colmap.github.io/install.html | Standalone program: `colmap-x64-windows-cuda.zip` (395 MB), `colmap-x64-windows-nocuda.zip` (122 MB). The install page gives no GPU-memory or minimum compute-capability requirement. **Licence: unresolved.** GitHub's licence API returned `NOASSERTION`, which is not proof of no licence. No licence file was read. | — |
| Python 3.15 schedule | https://peps.python.org/pep-0790/ | 3.15.2 released 2026-10-26; 3.15.3 expected 2026-12-08 | — |
| Blender requirements / GPU rendering | https://docs.blender.org/manual/en/latest/render/cycles/gpu_rendering.html; https://www.blender.org/download/requirements/; https://docs.blender.org/manual/en/latest/getting_started/about/requirements.html; https://developer.blender.org/docs/release_notes/5.3/python_api/ | **Unverified.** All returned HTTP 403. A direct retry was blocked by the permission system and not attempted again. | — |

#### E5 – Not tested (limitations)

- Cycles GPU rendering (CUDA or OptiX): **not tested**.
- NVIDIA hardware video encoding in FFmpeg: **not tested**.
- Runtime installation or execution of OpenCV, MediaPipe, pycolmap or COLMAP on any Python: **not tested**.
- Which GPU Blender's viewport uses on this two-GPU laptop: **unknown**.
- Performance (render time, memory, disk speed): **not measured**. All performance statements in the audit are estimates.

#### E6 – No-change confirmation (PH0-002)

| Check | Command | Result |
|---|---|---|
| Project files unchanged | `Get-FileHash` before vs after, `Compare-Object` | `Project files changed: 0 (files before/after: 13/13)` |
| Blender preferences not written | Listing of `%APPDATA%\Blender Foundation\Blender\5.3` for files written in the last 2 hours | None |
| Python / PATH unchanged | `pip list`; `$env:Path -match 'Blender'` | pip only; `PATH contains blender: False` |

---

### PH0-003 – Documentation consistency checks (2026-12-05)

**Type:** documentation checks only. No software tests. The checks used a temporary read-only script (`validate_ph0003.py`, Python standard library) kept in Claude Code's session scratch folder, outside the project.

Command: `python -I validate_ph0003.py "D:\Anime App"`

| # | Check | Executed | Result | Output / notes |
|---|---|---|---|---|
| C1 | Internal links and anchors resolve | Yes | **PASS** | 45 links, 0 broken |
| C2 | D-001…D-014 intact | Yes | **PASS** | |
| C3 | Pending P-IDs intact; P-007 still Pending | Yes | **PASS** | |
| C4 | Every D-/P- reference defined | Yes | **PASS** | |
| C5 | OI IDs unique, OI-001…OI-017 | Yes | **PASS** | 16 open/monitoring, 1 closed |
| C6 | Only OI-001 closed (no PH0-002 issue marked resolved) | Yes | **PASS** | |
| C7 | OI-002, 007, 008, 009, 014, 015, 016, 017 all Open | Yes | **PASS** | |
| C8 | Every OI- reference defined | Yes | **PASS** | |
| C9 | CURRENT_TASK names PH0-003 as current task | Yes | **PASS** | |
| C10 | CURRENT_TASK records PH0-001 and PH0-002 as Owner Accepted | Yes | **PASS** | |
| C11 | PH0-003 not marked accepted/complete | Yes | **FAIL → reviewed, false positive** | Both hits (CHANGELOG.md line 10, WORK_LOG.md line 11) say *PH0-001 and PH0-002* are Owner Accepted on the same line that mentions PH0-003. PH0-003 itself is recorded as awaiting review. |
| C12 | Python 3.13 never recorded as selected/approved | Yes | **PASS** | |
| C13 | No claim that GPU rendering, runtime compatibility or hardware encoding was tested | Yes | **PASS** | |
| C14 | Blender requirements recorded as unverified (HTTP 403) | Yes | **PASS** | |
| C15 | COLMAP licence unresolved; NOASSERTION not treated as no licence | Yes | **PASS** | |
| C16 | Only allowed files changed | Yes | **PASS** | `Get-FileHash` before vs after: changed = CHANGELOG.md, CURRENT_TASK.md, OPEN_ISSUES.md, TEST_REPORT.md, WORK_LOG.md; 13 files before and after. DECISIONS.md unchanged. |

**Summary:** 15 of 16 checks passed. The one failure was reviewed by hand and is a false positive.

**Re-run after adding this section:** C1 still PASS (45 links). C12 now also reports `TEST_REPORT.md:162`. That line is the C12 row of this table, whose description contains the words it searches for, so it is a false positive caused by recording the check. C11 is unchanged (same false positive). File-change result (C16) is unchanged: the same 5 files changed, 13 files in total.

---

### PH0-004 – Documentation consistency checks (2026-12-05) – Owner Accepted

**Type:** documentation checks only. No software tests.

**Evidence source:** the results below were **executed and reported by Claude Code (the implementer)**. They were not independently re-executed for this record. Independent review was done outside this document (ChatGPT review and owner acceptance). Its own check results are not recorded here.

Command: `python -I validate_ph0004.py "D:\Anime App"` (temporary read-only script in Claude Code's session scratch folder, outside the project).

| # | Check | Result (implementer-reported) |
|---|---|---|
| V1 | Internal links and anchors resolve, including README → `ROADMAP.md#phase-0-task-history` | PASS: 48 links, 0 broken |
| V2 | README current task is PH0-004, not PH0-001 | PASS |
| V3 | No stale "PH0-001 as current/supporting task" text in README, ROADMAP, ARCHITECTURE | PASS |
| V4 | ROADMAP Phase 0 In progress, current task PH0-004 | PASS |
| V5 | Gate 0 Not passed | PASS |
| V6 | ROADMAP task history: PH0-001 to PH0-003 Owner Accepted, PH0-004 current | PASS |
| V7 | ARCHITECTURE lists system Python 3.15.2 and its path | PASS |
| V8 | ARCHITECTURE lists Blender's bundled Python 3.13.13, its path and Blender 5.3.0 | PASS |
| V9 | Versions and paths match PH0-002 evidence in TEST_REPORT | PASS |
| V10 | ARCHITECTURE states 3.13 is a candidate only, not approved | PASS |
| V11 | ARCHITECTURE keeps D-009 and P-007 Pending | PASS |
| V12 | No runtime-tested claim in ARCHITECTURE | PASS |
| V13 | DECISIONS: P-007 Pending, D-009 wording unchanged | PASS |
| — | `Get-FileHash` before vs after | Changed: README.md, docs/ARCHITECTURE.md, docs/ROADMAP.md; DECISIONS.md hash unchanged; 13 files before and after |

**Review correction re-run** (after removing the README status-row link to CURRENT_TASK.md): same script, 13 of 13 PASS, 47 links, 0 broken; `Get-FileHash` comparison: changed README.md only; 13 files. `Select-String "CURRENT_TASK"` on README.md left one match, the documentation-index row (line 41), noted as a remaining point and addressed in PH0-005.

---

### PH0-005 – Documentation consistency checks (2026-12-05)

**Type:** documentation checks only. No software tests. **Evidence source:** executed and reported by Claude Code (the implementer); not yet independently verified.

Command: `python -I validate_ph0005.py "D:\Anime App"` (temporary read-only script in Claude Code's session scratch folder, outside the project). File hashes exclude the `.git` folder.

| # | Check | Executed | Result | Output / notes |
|---|---|---|---|---|
| P1 | Internal links and anchors resolve | Yes | **PASS** | 53 links, 0 broken |
| P2 | README current task = PH0-005; ROADMAP task-history link kept; no CURRENT_TASK link in the status row | Yes | **PASS** | |
| P3 | ROADMAP Phase 0 row: In progress, current task PH0-005 | Yes | **PASS** | |
| P4 | CURRENT_TASK task card = PH0-005 (not PH0-003) | Yes | **PASS** | |
| P5 | No conflicting current-task references in README, ROADMAP, CURRENT_TASK | Yes | **FAIL → reviewed, false positives** | 4 hits, all checked by hand. ROADMAP.md:67 and CURRENT_TASK.md:63 are the **PH0-005** rows, whose title contains "PH0-004". CURRENT_TASK.md:23 reads "PH0-005 as the current task; PH0-004 kept in the record". CURRENT_TASK.md:106 is inside the preserved historical PH0-003 card. No real conflict. |
| P6 | ROADMAP history: PH0-001 to PH0-004 Owner Accepted, PH0-005 current | Yes | **PASS** | |
| P7 | CURRENT_TASK history: PH0-001 to PH0-004 Owner Accepted, PH0-005 current | Yes | **PASS** | |
| P8 | PH0-004 acceptance recorded in WORK_LOG, CHANGELOG, TEST_REPORT | Yes | **PASS** | |
| P9 | PH0-005 not marked Owner Accepted anywhere | Yes | **PASS** | |
| P10 | CURRENT_TASK keeps separate approval / implementation / review / acceptance statuses | Yes | **PASS** | |
| P11 | Historical task cards preserved (PH0-003 and PH0-001 cards; PH0-004 summary) | Yes | **PASS** | |
| P12 | WORK_LOG earlier entries preserved, newest first | Yes | **PASS** | 11 entries |
| P13 | Gate 0 Not passed | Yes | **PASS** | |
| P14 | D0.1–D0.7 statuses unchanged (Not started) | Yes | **PASS** | 7 rows |
| P15 | TEST_REPORT labels PH0-004 evidence as implementer-reported | Yes | **PASS** | |
| P16 | Only the six allowed files changed | Yes | **PASS** | `Get-FileHash` before vs after: changed = README.md, CHANGELOG.md, CURRENT_TASK.md, ROADMAP.md, TEST_REPORT.md, WORK_LOG.md; 13 files before and after (excluding `.git`) |

**Summary:** 15 of 16 checks passed. The one failure (P5) was reviewed by hand: four false positives, no real conflict.

**Approval-record correction re-run (2026-12-05):** `Select-String "Yes, start PH0-005"` found no matches; the new approval wording appears at CURRENT_TASK.md:9 and WORK_LOG.md:9. `Get-FileHash` comparison: changed = CURRENT_TASK.md, WORK_LOG.md only. Same script: 53 links, 0 broken; P9 and P10 PASS; same P5 false positive.

**Status update (recorded in PH0-006):** PH0-005 **Owner Accepted** on 2026-12-05. Independent review completed, subject to the documented evidence limitations. The results above are implementer-reported; the reviewers' own check outputs are not recorded here.

---

### PH0-006 – Documentation consistency checks (2026-12-05)

**Type:** documentation checks only. No software tests. **Evidence source:** executed and reported by Claude Code (the implementer); not yet independently verified.

Command: `python -I validate_ph0006.py "D:\Anime App"` (temporary read-only script in Claude Code's session scratch folder, outside the project). File hashes exclude the `.git` folder; no Git commands were run.

| # | Check | Executed | Result | Output / notes |
|---|---|---|---|---|
| Q1 | Internal links and anchors resolve | Yes | **PASS** | 55 links, 0 broken |
| Q2 | Every current-task marker is PH0-006: README status row, ROADMAP Phase 0 row, CURRENT_TASK card, exactly one "Current task" row in each history table | Yes | **PASS** | All five markers = PH0-006 |
| Q3 | ROADMAP history: PH0-001 to PH0-005 Owner Accepted | Yes | **PASS** | |
| Q4 | CURRENT_TASK history: PH0-001 to PH0-005 Owner Accepted | Yes | **PASS** | |
| Q5 | PH0-005 statuses kept separate (implementation / independent review / owner acceptance) | Yes | **PASS** | |
| Q6 | README says PH0-001 to PH0-005 Owner Accepted | Yes | **PASS** | |
| Q7 | PH0-005 acceptance recorded in WORK_LOG, CHANGELOG, TEST_REPORT | Yes | **PASS** | |
| Q8 | PH0-006 not marked Owner Accepted in any of the six files | Yes | **FAIL → reviewed, false positives** | First run (before this table was written): 1 hit, TEST_REPORT.md:232, the PH0-005 status update "(recorded in PH0-006): PH0-005 **Owner Accepted**…", which refers to PH0-005. Final re-run (after this table was written): 2 hits, `['TEST_REPORT:232', 'TEST_REPORT:251']`. Line 251 is this Q8 row itself, whose notes quote the line-232 text and so match the search pattern. Both hits were reproduced by re-running the same script on the unchanged files during independent-review correction (2026-12-05). Raw output retained in Claude Code's session scratch folder as `ph0006_q8_rerun_before_fix.txt` (outside the project). Neither hit marks PH0-006 as accepted; CURRENT_TASK shows PH0-006 "Not accepted yet". |
| Q9 | CURRENT_TASK has separate approval / implementation / review / acceptance fields | Yes | **PASS** | |
| Q10 | Earlier task cards preserved (PH0-005, PH0-004, PH0-003, PH0-001) | Yes | **PASS** | |
| Q11 | Phase 0 In progress; Gate 0 Not passed | Yes | **PASS** | |
| Q12 | D0.1–D0.7 still Not started | Yes | **PASS** | 7 rows |
| Q13 | README "Version control" row unchanged | Yes | **PASS** | Exact string match |
| Q14 | WORK_LOG history preserved, newest first | Yes | **PASS** | 13 entries |
| Q15 | D-011 and Git-related documents untouched | Yes | **PASS** | DECISIONS.md and OPEN_ISSUES.md hashes unchanged; D-011 (DECISIONS.md:25) and OI-003 (OPEN_ISSUES.md:14) rows present as before |
| Q16 | Only the six approved files changed | Yes | **PASS** | `Get-FileHash` before vs after: changed = README.md, CHANGELOG.md, CURRENT_TASK.md, ROADMAP.md, TEST_REPORT.md, WORK_LOG.md; unchanged = blueprint, CLAUDE.md, ARCHITECTURE.md, DECISIONS.md, OPEN_ISSUES.md, PROJECT_MASTER.md, requirements/README.md; 13 files before and after |

**Summary:** 15 of 16 checks passed. The one failure (Q8) was reviewed by hand and is a false positive.

**Status update (recorded in PH0-007):** PH0-006 **Owner Accepted** on 2026-12-05. Implementation completed; independent review completed (the independent documentation review verified the corrected Q8 evidence notes). The results above are implementer-reported; the reviewer's own check outputs are not recorded here.

---

### PH0-007 – Documentation consistency checks (2026-12-05)

**Type:** documentation checks only. No software tests. **Evidence source:** executed and reported by Claude Code (the implementer); not yet independently verified.

Command: `python -I validate_ph0007.py "D:\Anime App"` (temporary read-only script in Claude Code's session scratch folder, outside the project). File hashes exclude the `.git` folder; no Git commands were run. The script was run before this table was written and re-run after it; both runs gave the same results (R8: the same single hit, line 263; this table adds no new hit).

| # | Check | Executed | Result | Output / notes |
|---|---|---|---|---|
| R1 | Internal links and anchors resolve | Yes | **PASS** | 58 links, 0 broken |
| R2 | Every current-task marker names the new current task: README status row, ROADMAP Phase 0 row, CURRENT_TASK card, exactly one "Current task" row in each history table | Yes | **PASS** | All five markers name the new task |
| R3 | ROADMAP history: PH0-001 to PH0-006 Owner Accepted | Yes | **PASS** | |
| R4 | CURRENT_TASK history: PH0-001 to PH0-006 Owner Accepted | Yes | **PASS** | |
| R5 | PH0-006 acceptance date 2026-12-05 and separate implementation / review / acceptance statuses | Yes | **PASS** | CURRENT_TASK and ROADMAP rows |
| R6 | README lists PH0-001 to PH0-006 as accepted | Yes | **PASS** | |
| R7 | PH0-006 acceptance recorded in WORK_LOG, CHANGELOG, TEST_REPORT | Yes | **PASS** | |
| R8 | New current task not marked implemented or accepted in any of the six files | Yes | **FAIL → reviewed, false positive** | 1 hit: TEST_REPORT.md line 263, the PH0-006 status update above. That line names the new task only as the place where the update was recorded; the acceptance it states belongs to PH0-006. The CURRENT_TASK card shows implementation "Not started – not marked implemented" and acceptance "Not accepted yet". |
| R9 | CURRENT_TASK has separate approval / implementation / review / acceptance fields | Yes | **PASS** | |
| R10 | Earlier task cards preserved (PH0-006, PH0-005, PH0-004, PH0-003, PH0-001) | Yes | **PASS** | |
| R11 | Phase 0 In progress; Gate 0 Not passed | Yes | **PASS** | |
| R12 | D0.1–D0.7 still Not started | Yes | **PASS** | 7 rows |
| R13 | README "Version control" row unchanged | Yes | **PASS** | Exact string match |
| R14 | WORK_LOG history preserved, newest first | Yes | **PASS** | 15 entries |
| R15 | PH0-006 summary wording left unchanged (out of scope) | Yes | **PASS** | |
| R16 | Only the six allowed files changed | Yes | **PASS** | `Get-FileHash` before vs after: changed = README.md, CHANGELOG.md, CURRENT_TASK.md, ROADMAP.md, TEST_REPORT.md, WORK_LOG.md; unchanged = blueprint, CLAUDE.md, ARCHITECTURE.md, DECISIONS.md, OPEN_ISSUES.md, PROJECT_MASTER.md, requirements/README.md; 13 files before and after |

**Summary:** 15 of 16 checks passed. The one failure (R8) was reviewed by hand: one false positive, no real conflict.

**Note (added by the independent-review correction):** R8 above checked that PH0-007 was "not marked implemented". The review found that this hid completed work. R8 is superseded by R8a–R8d below. The results above are kept as history.

#### PH0-007 independent review correction – re-run (2026-12-05)

**Evidence source:** executed and reported by Claude Code (the implementer); not yet independently verified.

Command: `python -I validate_ph0007_rc.py "D:/Anime App"` (temporary read-only script in Claude Code's session scratch folder, outside the project). It is the PH0-007 script with R8 replaced by R8a–R8d and R14 updated for the new WORK_LOG entry. File hashes exclude the `.git` folder; no Git commands were run.

| # | Check | Executed | Result | Output / notes |
|---|---|---|---|---|
| R1–R7 | Same as the PH0-007 table above | Yes | **PASS** | 58 links, 0 broken; all five current-task markers name PH0-007; PH0-001 to PH0-006 Owner Accepted |
| R8a | PH0-007 not marked Owner Accepted in any of the six files | Yes | **FAIL → reviewed, false positive** | Same single hit as R8 above: TEST_REPORT.md line 263, the PH0-006 status update. The acceptance on that line belongs to PH0-006. |
| R8b | PH0-007 card: Owner Approved; implementation Completed (2026-12-05); independent review Changes Required; owner acceptance Not accepted yet | Yes | **PASS** | |
| R8c | README, ROADMAP and CURRENT_TASK history rows show the same four statuses | Yes | **PASS** | |
| R8d | No current-status field describes PH0-007 implementation as not started | Yes | **PASS** | README row, ROADMAP row, CURRENT_TASK history row and card checked. The first run passed only because the card quoted the old wording in a correction note; the note was reworded, the check was made strict, and it passed on re-run. |
| R9–R13, R15 | Same as the PH0-007 table above | Yes | **PASS** | Phase 0 In progress; Gate 0 Not passed; D0.1–D0.7 Not started (7 rows); README "Version control" row unchanged |
| R14 | WORK_LOG history preserved, newest first (review-correction entry, then PH0-007 entry, then PH0-006 acceptance entry) | Yes | **PASS** | 16 entries. The first run failed because the rebuilt script had been read with the wrong text encoding; the script was rebuilt as UTF-8 and re-run. No project file was affected. |
| R16 | Only the six allowed files changed | Yes | **PASS** | `Get-FileHash` before vs after this correction: changed = README.md, CHANGELOG.md, CURRENT_TASK.md, ROADMAP.md, TEST_REPORT.md, WORK_LOG.md; 13 files before and after |

**Summary:** 17 of 18 script checks passed, plus R16 (hash comparison) passed. The one failure (R8a) is the same hand-reviewed false positive.

**Status update (recorded in PH0-010):** PH0-007 is Owner Accepted. Implementation completed; independent review approved after the correction. The results above are implementer-reported; the reviewer's own check outputs are not recorded here.

---

### PH0-008 – Research task (no validation checks in this repository)

PH0-008 (Development Visibility & Live Monitoring Requirements) was research only. No software was tested, no benchmarks were run, and no project files were changed. Its evidence is the research report and its official source links, delivered in the Claude Code conversation and summarised in [WORK_LOG.md](WORK_LOG.md). There are no PH0-008 test results to record. **Status (recorded in PH0-010):** research completed; independent review approved; Owner Accepted on 2026-12-05.

---

### PH0-010 – Documentation consistency checks (2026-12-05)

**Type:** documentation checks only. No software tests. **Evidence source:** executed and reported by Claude Code (the implementer); not yet independently verified.

Command: `python -I validate_ph0010.py "D:/Anime App"` (temporary read-only script in Claude Code's session scratch folder, outside the project). File hashes exclude the `.git` folder; no Git commands were run.

**Run history:** first run 16 of 17. V11 had one hit at TEST_REPORT.md line 321, the PH0-007 status update, which names PH0-010 only as the place where the update was recorded. It was reviewed by hand as a false positive. The V11 pattern was then changed to ignore the phrase "recorded in PH0-010", and the re-run gave 17 of 17. The script was run again after this table was written (see the summary).

| # | Check | Executed | Result | Output / notes |
|---|---|---|---|---|
| V1 | Internal links and anchors resolve | Yes | **PASS** | 64 links, 0 broken |
| V2 | Every current-task marker names PH0-010 (README row, ROADMAP Phase 0 row, CURRENT_TASK card, one "Current task" row per history table) | Yes | **PASS** | All five markers = PH0-010 |
| V3 | ROADMAP history: PH0-001 to PH0-008 Owner Accepted | Yes | **PASS** | PH0-009 Proposed; PH0-010 current |
| V4 | CURRENT_TASK history: PH0-001 to PH0-008 Owner Accepted | Yes | **PASS** | Same |
| V5 | PH0-007 separate statuses: Owner Approved / Completed / review Approved / Accepted | Yes | **PASS** | |
| V6 | PH0-008 separate statuses (research Completed, review Approved, Accepted) and date 2026-12-05 | Yes | **PASS** | CURRENT_TASK and ROADMAP rows |
| V7 | README: PH0-001 to PH0-008 Owner Accepted; PH0-009 Proposed only | Yes | **PASS** | |
| V8 | PH0-007 and PH0-008 acceptance recorded in WORK_LOG, CHANGELOG, TEST_REPORT | Yes | **PASS** | |
| V9 | PH0-009 Proposed, not started, not authorised; not marked started or accepted anywhere | Yes | **PASS** | |
| V10 | PH0-010 card: Owner Approved / Completed (2026-12-05) / Not yet reviewed / Not accepted yet | Yes | **PASS** | |
| V11 | PH0-010 not marked Owner Accepted | Yes | **PASS** (after pattern change; see run history) | |
| V12 | PH0-008 records do not claim a monitoring application was implemented | Yes | **PASS** | ROADMAP, WORK_LOG, CURRENT_TASK state that none was implemented |
| V13 | Earlier task cards preserved (PH0-008, PH0-007, PH0-006, PH0-005, PH0-004, PH0-003, PH0-001) | Yes | **PASS** | |
| V14 | Phase 0 In progress; Gate 0 Not passed | Yes | **PASS** | |
| V15 | D0.1–D0.7 still Not started | Yes | **PASS** | 7 rows |
| V16 | README "Version control" row unchanged | Yes | **PASS** | Exact string match |
| V17 | WORK_LOG preserved, newest first (PH0-010, PH0-008, PH0-007 acceptance, PH0-007 correction…) | Yes | **PASS** | 19 entries |
| V18 | Only the six allowed files changed | Yes | **PASS** | `Get-FileHash` before vs after: changed = README.md, CHANGELOG.md, CURRENT_TASK.md, ROADMAP.md, TEST_REPORT.md, WORK_LOG.md; unchanged = blueprint, CLAUDE.md, ARCHITECTURE.md, DECISIONS.md, OPEN_ISSUES.md, PROJECT_MASTER.md, requirements/README.md; 13 files before and after |

**Summary:** 17 of 17 script checks passed on the final run, and V18 (hash comparison) passed. One false positive in the first run was reviewed by hand and handled by a disclosed pattern change.
