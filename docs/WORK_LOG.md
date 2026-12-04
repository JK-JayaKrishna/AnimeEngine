# WORK_LOG

Dated record of work sessions. Newest entry first.

---

## 2026-12-05 – PH0-001 documentation synchronisation correction (Git wording in README / PROJECT_MASTER)

- **Approval:** Owner-approved brief "PH0-001 – Documentation Synchronization Correction" (Git wording). Allowed files: `README.md`, `docs/PROJECT_MASTER.md`, and `docs/CURRENT_TASK.md` only if inconsistent.
- **Work done:**
  - `README.md` (Current status table, "Version control" row): removed "(excluded from PH0-001)". It now states that Git installation and repository initialisation are outside the approved project scope (D-011), with a link to `docs/DECISIONS.md`.
  - `docs/PROJECT_MASTER.md` §12: removed "(version-control setup is **Pending**, P-008)". The blueprint point "Keep checkpoints before major changes" was kept and is now followed by the approved D-011 restriction and a link to OI-003.
  - `docs/CURRENT_TASK.md`: inspected and **not modified**. Line 25 ("No Git installation or initialisation (D-011)") is a task restriction and already consistent with D-011.
- **Validation (read-only):** SHA-256 of all project files compared before and after; only `README.md` and `docs/PROJECT_MASTER.md` changed (13 files before and after). Decision-ID, OI-ID and internal-link checks all passed. The remaining P-008 mentions are the retirement record in DECISIONS.md and OI-003 (both correct), plus history entries in this log and CHANGELOG.md.
- **Logging:** this entry and the matching CHANGELOG entry were added afterwards in a separately approved log-only update.
- **Status:** Awaiting owner review. PH0-001 is not accepted.

---

## 2026-12-04 – PH0-001 documentation synchronisation correction

- **Approval:** Owner-approved brief "PH0-001 – Documentation Synchronization Correction". Allowed files: DECISIONS.md, OPEN_ISSUES.md, WORK_LOG.md, CHANGELOG.md.
- **Work done:**
  - `DECISIONS.md`: D-011 reworded so Git installation and repository initialisation are outside the approved project scope. P-008 removed from pending decisions and listed as retired. The other IDs were **not renumbered**, so existing references in files outside this task's scope (ARCHITECTURE.md, TEST_REPORT.md) stay valid.
  - `OPEN_ISSUES.md`: OI-001 updated with the current CLAUDE.md size and SHA-256. OI-003 now points to D-011 instead of P-008 and is set to Monitoring.
  - `WORK_LOG.md`, `CHANGELOG.md`: recorded the CLAUDE.md corrections and this synchronisation.
- **Known leftover (outside allowed files):** `docs/PROJECT_MASTER.md` §12 still says "version-control setup is **Pending**, P-008". `README.md` and `docs/CURRENT_TASK.md` still describe the Git exclusion as PH0-001 only. These need a separately approved edit.
  - **Correction (added 2026-12-05):** this leftover has since been resolved by the follow-up correction logged above (2026-12-05 entry). `README.md` and `docs/PROJECT_MASTER.md` §12 were corrected to reflect D-011. On inspection, `docs/CURRENT_TASK.md` already referenced D-011 correctly, so it was not changed. The statement above about CURRENT_TASK.md was inaccurate.
- **Status:** Awaiting owner review.

---

## 2026-12-04 – PH0-001 CLAUDE.md corrections (owner-approved)

- **Approval:** Owner-approved brief "PH0-001 – CLAUDE.md Corrections". Only CLAUDE.md was to be modified.
- **Changes to CLAUDE.md:**
  1. §4: new "Git restriction" subsection. Git installation and repository initialisation are outside the approved project scope unless the owner changes this decision.
  2. §5: small, isolated Phase 0 feasibility experiments are allowed only after explicit approval of their individual task specifications, and must not become production features without separate approval.
  3. §7: documentation is maintained under `docs/`. ROADMAP.md and DECISIONS.md must reflect approved decisions only, with Proposed/Pending items clearly labelled.
  4. §9: the old initial-inspection instructions were replaced with a "Before starting any task" checklist (read CLAUDE.md, README.md, relevant `docs/`, `docs/CURRENT_TASK.md`, the latest approved task specification; confirm authorisation). Also added: never assume a task is approved merely because a previous Claude report says it is completed.
- **Verification:** SHA-256 of all 13 project files was compared before and after the edit. Only CLAUDE.md changed. CLAUDE.md is now 6,836 bytes, SHA-256 `F3F82B96F062F011F4C9068E9DF30FD49D69DA0E46B6F1716E909A04B68163FC`.

---

## 2026-12-04 – Restore CLAUDE.md (owner-approved, after PH0-001)

- **Approval:** Owner replied "Yes, restore it" to the question in the PH0-001 report.
- **Work done:** Rewrote `CLAUDE.md` with the text read during the initial inspection.
- **Verification:** `[IO.File]::ReadAllBytes` → 6,272 bytes (same as the original), LF line endings, no BOM. SHA-256 `7C02C82873DEBCEB0552E707B6E665A64A12D64B8F49B57739C8AEF90EE30E2D`.
- **Limitation:** the original's hash was never recorded, so an exact byte-for-byte match cannot be proven. Closes OI-001.

---

## 2026-12-04 – PH0-001 – Create project documentation foundation

- **Implementer:** Claude Code
- **Approval:** Owner-approved task brief PH0-001 (documentation creation only).
- **Inputs read:**
  - `Anime_Animation_Development_System_Blueprint_v1.docx`: full text extracted (read-only copy unzipped in a temporary scratch folder; original not opened for writing) and read in full (656 paragraphs).
  - `CLAUDE.md`: content as read during the initial inspection (file found empty at task start, see OI-001).
- **Work done:**
  1. Recorded SHA-256 hashes of `CLAUDE.md` and the blueprint before any work.
  2. Created `README.md` and the `docs/` documentation set (see [CHANGELOG.md](CHANGELOG.md)).
  3. Recorded 12 owner decisions from the brief (D-001 to D-012), plus D-013 (documentation structure) and D-014 (phase order), both taken from the brief's wording.
  4. Recorded 10 pending decisions (P-001 to P-010).
  5. Recorded 13 open issues and 10 blueprint risks.
  6. Ran documentation validation checks (see [TEST_REPORT.md](TEST_REPORT.md)).
- **Not done (out of scope):** no code, no experiments, no installs, no Git, no change to `CLAUDE.md` or the blueprint.
- **Problems found:** `CLAUDE.md` was 0 bytes at task start (OI-001); blueprint table of contents numbering differs from body headings (OI-005).
- **Status:** Awaiting owner review. Not accepted.
- **Recommended next task (not started):** PH0-002 – Environment and compatibility audit (read-only, no installs). This would identify Blender 5.3's bundled Python version, check whether candidate libraries publish builds for Python 3.15 and for Blender's Python, and record the results. It supports D-009 / P-007 and the D0.7 setup plan.

---

## 2026-12-04 – Initial repository inspection (pre-PH0-001)

- **Implementer:** Claude Code
- **Work done:** Listed the project folder and read `CLAUDE.md` and the blueprint. Checked installed tools and hardware with read-only commands. No files were created or changed.
- **Verified findings:**
  - Project folder contained only `CLAUDE.md` (6,272 bytes at that time) and the blueprint `.docx` (55,444 bytes).
  - Not a Git repository; Git not installed.
  - Python 3.15.2 (`C:\Python315\python.exe`) is the only Python found by the `py` launcher.
  - Blender 5.3 installed at `C:\Program Files\Blender Foundation\Blender 5.3\blender.exe` (not on PATH).
  - FFmpeg 9.1 (essentials build) installed via Chocolatey.
  - COLMAP not found on PATH. Node.js present (not part of the plan).
  - AMD Ryzen 7 4800H, 15.4 GB usable RAM, NVIDIA GTX 1650 Ti 4096 MiB (driver 621.47).
  - Free space: C: 138.4 GB, D: 188.6 GB.
