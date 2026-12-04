# DECISIONS – Animation Engine

Decision log. Only owner-confirmed decisions are marked **Approved**. Anything else is **Pending** (needs an owner decision) or **Proposed** (a suggestion, usually from the blueprint, not yet approved).

Blueprint = `Anime_Animation_Development_System_Blueprint_v1.docx` (v1.0 Review Draft). § numbers use the blueprint's body headings.

---

## Part 1 – Approved decisions

Confirmed by the project owner in task brief **PH0-001** (2026-12-04).

| ID | Decision | Status | Date | Source | Related blueprint section |
|---|---|---|---|---|---|
| D-001 | Human photo and anime drawing reconstruction pipelines must be **evaluated separately**. | **Approved** | 2026-12-04 | PH0-001 | §5.1, §5.2 |
| D-002 | Both pipelines should support **front, side, back and 3/4** reference views. | **Approved** | 2026-12-04 | PH0-001 | §2.1, §5 |
| D-003 | **ML models are allowed** for analysis, detection and measurement. | **Approved** | 2026-12-04 | PH0-001 | §1.3, §7.1, §14 ("AI boundary") |
| D-004 | **Generative AI** image and video creation is **prohibited**. | **Approved** | 2026-12-04 | PH0-001 | §1.3 |
| D-005 | Prefer **local execution** and **free/open-source** tools. | **Approved** | 2026-12-04 | PH0-001 | §7.1 |
| D-006 | **Paid cloud APIs** require explicit owner approval. | **Approved** | 2026-12-04 | PH0-001 | — (CLAUDE.md §3) |
| D-007 | **Commercial usage is not planned.** | **Approved** | 2026-12-04 | PH0-001 | — |
| D-008 | Small Phase 0 **feasibility experiments** may be conducted **only after individual task approval**. | **Approved** | 2026-12-04 | PH0-001 | §13.1 |
| D-009 | **Python compatibility must be tested** before selecting a Python version. | **Approved** | 2026-12-04 | PH0-001 | §7.1 ("Pin software versions") |
| D-010 | Explanations use **simple English with Telugu summaries**. | **Approved** | 2026-12-04 | PH0-001 | Blueprint "Main rule" (Document purpose) |
| D-011 | **Git installation and repository initialisation are outside the approved project scope.** Do not install or configure Git unless the project owner explicitly changes this decision. | **Approved** | 2026-12-04 | PH0-001 (first scoped to PH0-001 only); widened to the whole project by the owner-approved PH0-001 CLAUDE.md corrections (CLAUDE.md §4 "Git restriction") | §11 |
| D-012 | **Preserve the original blueprint** in the project root without moving or modifying it. | **Approved** | 2026-12-04 | PH0-001 | — |
| D-013 | Use the documentation structure proposed in the initial repository inspection (README.md + `docs/` with nine Markdown files + `docs/requirements/`). | **Approved** | 2026-12-04 | PH0-001 ("user has approved the proposed documentation structure") | §11.1 |
| D-014 | The roadmap phase **sequence** is Phase 0 → Phase 10 as listed in Blueprint §8. Phases must not be skipped. | **Approved** (see note) | 2026-12-04 | PH0-001 acceptance criterion 4 ("preserves the approved Phase 0–10 sequence"); CLAUDE.md §4 ("Never skip roadmap phases") | §8 |

### Notes on how approved decisions relate to the blueprint

- **D-003 / D-004 resolve the blueprint's "AI boundary" decision (§14).** The blueprint proposed "No generative AI. ML analysis only if separately approved." The owner has now approved ML for analysis, detection and measurement. Blueprint §7.1 still says: *"ask user approval before adding ML dependencies"*, and PH0-001 forbids dependency installation. So: the ML **category** is approved; installing any **specific** ML tool still needs a task-level approval.
- **D-010 adjusts the blueprint's "Main rule"**, which said concepts should be explained in Telugu. The owner's confirmed form is simple English with Telugu summaries.
- **D-014 note:** the PH0-001 brief describes the Phase 0–10 sequence as "approved". This is recorded as approval of the **order** only. It does not approve technology choices or durations inside phases. Owner confirmation of this reading is listed in [OPEN_ISSUES.md](OPEN_ISSUES.md) (OI-012).
- **D-013 maps the blueprint's suggested documents (§11.1) to the approved set:**

| Blueprint §11.1 suggestion | Where it lives now |
|---|---|
| README.md | `README.md` |
| PROJECT_CHARTER.md | `docs/PROJECT_MASTER.md` |
| ROADMAP.md | `docs/ROADMAP.md` |
| ARCHITECTURE.md | `docs/ARCHITECTURE.md` |
| DECISIONS.md | `docs/DECISIONS.md` |
| REQUIREMENTS/ | `docs/requirements/` |
| TEST_PLAN.md | `docs/TEST_REPORT.md` (strategy section + results) |
| CLAUDE.md | `CLAUDE.md` |
| CHANGELOG.md | `docs/CHANGELOG.md` |

---

## Part 2 – Pending decisions

Not decided. "Current proposal" is the blueprint's suggestion and is **Proposed**, not approved.

| ID | Decision | Options to evaluate | Current proposal (Proposed, not final) | Source | Status |
|---|---|---|---|---|---|
| P-001 | Application form | Standalone desktop app; Blender add-on; external controller + Blender | Evaluate Blender add-on plus Python controller first; decide after workflow prototype | Blueprint §14 | **Pending** |
| P-002 | Character reconstruction approach | Fully automatic; assisted; manual modelling | Assisted reconstruction as initial target; increase automation only when proven | Blueprint §14, §3.4 | **Pending** |
| P-003 | Animation authoring | Visual timeline; Python scripts; hybrid | Hybrid visual controls + Python automation | Blueprint §14 | **Pending** |
| P-004 | Style target | 2D hand-drawn; 3D cel-shaded; hybrid 2D/3D | 3D characters with anime/cel-shaded rendering and optional 2D effects | Blueprint §14 | **Pending** |
| P-005 | First prototype | Human face; anime face; simple rig; full body | Face mesh fitting for both human and anime, then test rig | Blueprint §14, §15 | **Pending** |
| P-006 | Input quality / supported input types | One image; multi-view sheet; separate body parts | Support all as input types but assign different confidence and manual effort. (D-002 already approves front/side/back/3/4 support.) | Blueprint §14 | **Pending** (partly addressed by D-002) |
| P-007 | Python version | To be selected after compatibility testing (D-009) | None yet | D-009; Blueprint §7.1 | **Pending** |
| P-009 | Final technology stack | Candidates in Blueprint §7 (see [ARCHITECTURE.md](ARCHITECTURE.md#6-candidate-technology-stack-proposed--not-selected)) | Candidates only, "not approved final choices" | Blueprint §7 | **Pending** (Phase 0 deliverable D0.3) |
| P-010 | Adopt the "first end-to-end proof" (Blueprint §15) as the target vertical slice | Adopt as written; modify | As written in Blueprint §15 | Blueprint §15 | **Pending** |

### Retired pending-decision IDs

Decision IDs are never renumbered or reused, so existing references stay valid.

| ID | Former subject | Retired | Reason |
|---|---|---|---|
| P-008 | Version control (Git install + repository) | 2026-12-04 | Removed from pending decisions on owner instruction (PH0-001 documentation synchronisation). Superseded by D-011: Git is outside the approved project scope. |

### Blueprint "Review checklist for the project owner" – status

| Checklist question (Blueprint, final page) | Current status |
|---|---|
| Does the project vision correctly describe the final software you want? | Not explicitly answered. Documentation was created from it on owner approval of PH0-001. |
| Are both Human-to-3D-Anime and 2D-Anime-to-3D mandatory? | Both pipelines are in the vision; D-001 approves separate evaluation. Mandatory status not explicitly stated. |
| Is "no AI generation" clearly respected, with ML analysis treated as a separate approval? | Answered by D-003, D-004. |
| Is assisted reconstruction acceptable as the first milestone? | **Pending** (P-002). |
| Standalone app, Blender add-on, or compare both in Phase 0? | **Pending** (P-001). |
| Are the proposed phases and approval gates suitable? | Phase **order** approved via D-014. Detailed phase contents and gates remain as written in the blueprint; no change requested. |
| What is missing, unnecessary or incorrect? | Not answered. |

---

## How to add a decision

1. Record it as **Pending** with options and source.
2. When the owner confirms it, move it to Part 1 with a new `D-` ID, date and source (task ID or message).
3. Never change an approved decision without a new owner-approved entry that references the old one.
4. Never renumber or reuse an ID. A removed pending decision is listed under "Retired pending-decision IDs".
