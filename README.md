# Animation Engine (Anime Animation Development System)

A planned, code-driven system for turning **reference images** into **3D anime characters**, then rigging, animating, staging and rendering them to video.

> Project goal (Blueprint, title page): Reference images → 3D character → rigged animation → cinematic scene → rendered video

## Current status

| Item | Status |
|---|---|
| Current phase | **Phase 0 – Research, feasibility and architecture** (not complete) |
| Current task | PH0-010 – PH0-007 & PH0-008 Acceptance Synchronization (Owner Approved; implementation completed 2026-12-05; independent review: not yet reviewed; owner acceptance pending). Earlier tasks PH0-001 to PH0-008 are Owner Accepted. PH0-009 is Proposed only (not started, not authorised). Task history and accepted tasks: [docs/ROADMAP.md](docs/ROADMAP.md#phase-0-task-history) |
| Source code | None. No production implementation is authorised yet. |
| Version control | None. Git is not installed and the folder is not a repository. Git installation and repository initialisation are outside the approved project scope (D-011, see [docs/DECISIONS.md](docs/DECISIONS.md)). |

## Two character input pipelines

- **Pipeline A – Human photo to 3D:** real human photos (front, side, back, 3/4) → 3D human-like character → anime stylization.
- **Pipeline B – 2D anime drawing to 3D:** anime drawings / turnaround sheets (front, side, back, 3/4) → stylized 3D anime character.

Both are to produce characters compatible with one shared rigging and animation system. Details: [docs/PROJECT_MASTER.md](docs/PROJECT_MASTER.md).

## Key boundaries (approved)

- No generative AI for images, characters, videos or animation frames.
- ML models allowed only for analysis, detection and measurement.
- Prefer local, free and open-source tools; paid cloud APIs need explicit approval.

Full list: [docs/DECISIONS.md](docs/DECISIONS.md).

## Documentation

| Document | Purpose |
|---|---|
| [Blueprint v1 (.docx)](Anime_Animation_Development_System_Blueprint_v1.docx) | **Original master reference.** Kept unchanged in the project root. |
| [CLAUDE.md](CLAUDE.md) | Working rules for Claude Code (implementation developer). |
| [docs/PROJECT_MASTER.md](docs/PROJECT_MASTER.md) | Vision, goals, non-goals, boundaries, roles, inputs/outputs. |
| [docs/ROADMAP.md](docs/ROADMAP.md) | Phases 0–10, quality gates and current status. |
| [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) | Proposed layers, data flow, pipelines and candidate tools (not final). |
| [docs/DECISIONS.md](docs/DECISIONS.md) | Approved owner decisions and pending decisions. |
| [docs/CURRENT_TASK.md](docs/CURRENT_TASK.md) | Current task record: the task card for the current owner-approved task, the task history with accepted statuses, and preserved earlier task details. |
| [docs/WORK_LOG.md](docs/WORK_LOG.md) | Dated record of work sessions. |
| [docs/TEST_REPORT.md](docs/TEST_REPORT.md) | Test strategy and actual validation results. |
| [docs/OPEN_ISSUES.md](docs/OPEN_ISSUES.md) | Risks, unknowns and open questions. |
| [docs/CHANGELOG.md](docs/CHANGELOG.md) | Record of created/changed project files. |
| [docs/requirements/](docs/requirements/README.md) | Feature requirement specifications (none approved yet). |

### Status labels used in all documents

| Label | Meaning |
|---|---|
| **Approved** | Confirmed by the project owner. |
| **Pending** | Needs an owner decision; not decided. |
| **Proposed** | Suggested (usually by the blueprint); not approved as final. |
| **Verified** | Checked with actual evidence (command output, test, render). |
| **Experimental** | An approach to be tested; not a proven solution. |

## Telugu summary (సారాంశం)

Ee project lo reference images (human photos leda anime drawings) nunchi 3D anime character create chesi, rigging, animation, camera, effects tho video render cheyadam goal. Prastutham Phase 0 (research, feasibility, architecture) lo unnamu — inka code start cheyaledu. Generative AI vaadakudadhu; ML ni analysis/detection/measurement kosam matrame vaadachu. Anni documents `docs/` folder lo unnayi; original blueprint root folder lo maarpu lekunda undi.
