# ROADMAP – Animation Engine

Source: Blueprint §8 (roadmap), §9 (testing and quality gates), §13 (Phase 0 deliverables).

- Phase **order** Phase 0 → Phase 10 is **Approved** (D-014). Phases must not be skipped.
- Phase **contents** below are copied from the blueprint. They are the planned scope, not a promise of results.
- The roadmap is deliverable-based. **No calendar dates or durations** are set; estimates are to be created only after Phase 0 experiments (Blueprint §8).
- A phase is complete **only** when its deliverable runs, tests pass, visual output is reviewed and the owner approves it (Blueprint §9.2).

## Status overview

| Phase | Name | Quality gate to exit | Status |
|---|---|---|---|
| 0 | Research, feasibility and architecture | Gate 0 | **In progress** (current task: PH0-010; Gate 0 not passed) |
| 1 | Image analysis and reference preparation prototype | Gate 1 | Not started |
| 2 | 3D base mesh and face reconstruction prototype | Gate 2 | Not started |
| 3 | Full character construction | Gate 3 | Not started |
| 4 | Materials, textures and anime appearance | — (see note) | Not started |
| 5 | Rigging, skinning and facial controls | Gate 4 | Not started |
| 6 | Core animation engine | Gate 5 | Not started |
| 7 | Camera and shot system | Gate 6 | Not started |
| 8 | Environment, lighting and effects | — (see note) | Not started |
| 9 | Rendering, export and project packaging | Gate 7 | Not started |
| 10 | Application integration and usability | — (see note) | Not started |

**Note on gates:** the blueprint defines Gates 0–7 (§9.2) but does not map every gate to a phase number. The mapping above is inferred from gate wording. Phases 4, 8 and 10 have no named gate in the blueprint. See [OPEN_ISSUES.md](OPEN_ISSUES.md) OI-006.

---

## Phase 0 – Research, feasibility and architecture

Phase 0 is the first work package after the blueprint is reviewed and approved (Blueprint §13).

**Goal:** Understand the problem, compare reconstruction methods, test candidate tools and lock the first architecture.

- Define supported input types and quality expectations.
- Research human multi-view reconstruction and stylized anime reconstruction separately (D-001).
- Test whether candidate tools can produce useful intermediate data from sample images.
- Choose a small representative human and anime test set.
- Select Blender/Python/CV stack and define hardware limits.
- Write architecture, module contracts, data formats, risks and implementation plan.

**Deliverable:** Approved architecture, feasibility report, prototype specifications, project backlog and acceptance criteria.

### Phase 0 deliverables (Blueprint §13)

| ID | Deliverable | Contents | Approval evidence | Status |
|---|---|---|---|---|
| D0.1 | Requirements specification | Supported inputs, expected outputs, user workflow, non-goals and quality targets | Owner signs off requirements | Not started |
| D0.2 | Feasibility study | Separate findings for human-photo reconstruction and anime-sheet reconstruction | Evidence from small tests and explicit limitations | Not started |
| D0.3 | Technology evaluation | Blender, Python, OpenCV, optional landmark tools, multi-view tools and export options | Decision matrix and version choices | Not started |
| D0.4 | Prototype plan | Smallest tests to validate image analysis, face mesh fitting, stylized geometry and rigging | Test inputs, steps and pass/fail criteria | Not started |
| D0.5 | Architecture design | Modules, data flow, interfaces, project structure and asset formats | Architecture review and approval | Not started (proposed outline in [ARCHITECTURE.md](ARCHITECTURE.md)) |
| D0.6 | Development backlog | Ordered epics, tasks, dependencies and acceptance criteria | Approved implementation sequence | Not started |
| D0.7 | Setup plan | Environment, installs, version pins, sample assets and run instructions | Reproducible setup on target PC | Not started |

### Phase 0 task history

Supporting tasks for Phase 0. Accepted tasks do not by themselves complete any D0.x deliverable or pass Gate 0.

| Task ID | Title | Type | Status |
|---|---|---|---|
| PH0-001 | Create Project Documentation Foundation (including follow-up CLAUDE.md corrections and documentation synchronisations) | Documentation | **Owner Accepted** |
| PH0-002 | Environment & Compatibility Audit | Read-only audit | **Owner Accepted** |
| PH0-003 | PH0-002 Documentation Synchronization | Documentation | **Owner Accepted** |
| PH0-004 | Documentation Consistency Correction (including review correction to the README status row) | Documentation | **Owner Accepted** |
| PH0-005 | PH0-004 Acceptance & Documentation Synchronization (including approval-record correction) | Documentation | **Owner Accepted** (implementation completed; independent review completed, subject to documented evidence limitations) |
| PH0-006 | PH0-005 Acceptance & Documentation Synchronization (including independent-review correction to the Q8 notes) | Documentation | **Owner Accepted** on 2026-12-05 (implementation completed; independent review completed) |
| PH0-007 | PH0-006 Acceptance Synchronization (including independent-review correction to the status records) | Documentation | **Owner Accepted** (implementation completed 2026-12-05; independent review approved after correction) |
| PH0-008 | Development Visibility & Live Monitoring Requirements | Research only | **Owner Accepted** on 2026-12-05 (research completed; independent review approved; no monitoring application implemented) |
| PH0-009 | Development Activity Log Feasibility Experiment | Experiment | **Proposed** – not started, not authorised |
| PH0-010 | PH0-007 & PH0-008 Acceptance Synchronization | Documentation | **Current task:** owner-approved; implementation completed 2026-12-05; independent review: not yet reviewed; owner acceptance: not accepted yet |

Task details and evidence: [CURRENT_TASK.md](CURRENT_TASK.md), [WORK_LOG.md](WORK_LOG.md), [TEST_REPORT.md](TEST_REPORT.md).

### Phase 0 experiments to prioritise (Blueprint §13.1) – all **Experimental**, each needs individual task approval (D-008)

| ID | Experiment | What it validates | Status |
|---|---|---|---|
| Exp-A | Import a face image, detect or manually place landmarks, display a triangulated landmark/mesh overlay. | Analysis visualisation — **not** full 3D reconstruction. | Not approved / not started |
| Exp-B | Fit an existing human face base mesh to multiple human views; inspect from front/side/3-4. | Pipeline A head fitting | Not approved / not started |
| Exp-C | Fit an anime-specific base head mesh to an anime turnaround sheet; compare all reference views. | Pipeline B head fitting | Not approved / not started |
| Exp-D | Build one small mesh in Blender from explicit vertices/faces and apply a material/texture. | Programmatic geometry + materials | Not approved / not started |
| Exp-E | Create a basic armature, bind a test mesh, bend elbow/knee and inspect deformation. | Rigging and skinning | Not approved / not started |
| Exp-F | Animate a simple test character through walk → jump → land and orbit a camera around it. | Animation + camera | Not approved / not started |

**Phase 0 exit condition (Blueprint §13.1):** we must know which parts are feasible with existing tools, which require custom algorithms, which require user corrections, and what quality can realistically be reached. No full application coding before these findings are reviewed.

---

## Phase 1 – Image analysis and reference preparation prototype

**Goal:** Prove that reference images can be imported, organised, measured and reviewed.

- Build image importer and reference-view organiser.
- Support front/side/back/3-4 labels and image alignment.
- Implement basic image measurements, silhouette extraction and manual landmark editor.
- Evaluate optional landmark detection separately.
- Save analysis data and user corrections.

**Deliverable:** Reference project with labelled views, editable landmarks and a repeatable analysis report.

## Phase 2 – 3D base mesh and face reconstruction prototype

**Goal:** Prove the core image-to-geometry path before building a full character.

- Create or select a neutral human base mesh and a stylized anime base mesh.
- Fit face/head proportions using multiple reference views and explicit controls.
- Build a mesh fitting tool with adjustable width, depth, jaw, eyes, nose and head shape.
- Generate preview renders from front, side, back and 3/4 angles.
- Compare output to reference and record error/limitations.

**Deliverable:** Two separate face/head prototypes — human-derived and anime-drawing-derived — with editable geometry.

## Phase 3 – Full character construction

**Goal:** Extend from head to complete body and costume.

- Fit body proportions and limb lengths.
- Construct hands, fingers, feet and joints.
- Create hair geometry and clothing layers.
- Support accessories and character-specific details.
- Add symmetry, mirror and correction tools.
- Save a reusable character asset.

**Deliverable:** Editable full-body 3D character with reference views and material assignments.

## Phase 4 – Materials, textures and anime appearance

**Goal:** Make the character visually consistent with supplied references.

- Create UV workflow and texture assignment.
- Add colour sampling and material presets.
- Implement anime shading, outlines and controlled shadow/highlight style.
- Support costume patterns and eye/hair details.
- Create turntable review and colour consistency checks.

**Deliverable:** Reference-matched material/texture setup and stylized render tests.

## Phase 5 – Rigging, skinning and facial controls

**Goal:** Make the character animation-ready.

- Generate or apply a humanoid armature.
- Create bone hierarchy and control rig.
- Bind mesh to bones using weights or part-based parenting.
- Add IK/FK and joint limits where needed.
- Add facial controls for blink, brows, mouth and jaw.
- Run deformation tests and expose correction tools.

**Deliverable:** Rigged character that passes pose and deformation tests.

## Phase 6 – Core animation engine

**Goal:** Create reusable body motion and timeline controls.

- Build keyframe and action data model.
- Create idle, walk, run, jump, landing and turn actions.
- Add procedural parameters and animation blending.
- Add root motion and contact/foot placement checks.
- Support action timing and transition controls.

**Deliverable:** A character can perform a continuous walk → jump → land sequence.

## Phase 7 – Camera and shot system

**Goal:** Control cinematic camera movement independently and alongside character motion.

- Build orbit, pan, tilt, dolly, tracking and shake controls.
- Support camera path keyframes and duration.
- Synchronise camera and character actions.
- Create shot preview and camera framing guides.

**Deliverable:** Walking → jump → 360-degree orbit → landing scene can be previewed.

## Phase 8 – Environment, lighting and effects

**Goal:** Build complete anime-style scenes.

- Add environment and prop management.
- Add lighting presets and shadow controls.
- Build reusable water/fire/lightning/impact/dust effect prototypes.
- Add compositing and outline treatment.
- Validate visual consistency across camera angles.

**Deliverable:** A complete short scene with background, lighting and selected effects.

## Phase 9 – Rendering, export and project packaging

**Goal:** Produce reliable final videos and reusable project files.

- Set resolution, frame rate, frame range and render quality.
- Build render queue, progress and error reporting.
- Encode video using selected format.
- Package project, assets, scripts and metadata.
- Test render recovery and repeatability.

**Deliverable:** Exported video and reopenable project package.

## Phase 10 – Application integration and usability

**Goal:** Connect modules into one controlled user experience.

- Create project dashboard and guided workflow.
- Integrate character import/reconstruction, rigging, animation and scene tools.
- Add undo/version history and asset management.
- Add diagnostics, logs and user help.
- Run end-to-end tests and prepare release build.

**Deliverable:** Integrated local animation creation application.

---

## Quality gates (Blueprint §9.2)

| Gate | Condition | Status |
|---|---|---|
| Gate 0 | User approves Phase 0 research and architecture. | Not passed |
| Gate 1 | Image analysis prototype produces editable, reviewable results. | Not passed |
| Gate 2 | Head/face mesh can be fitted and inspected from multiple views. | Not passed |
| Gate 3 | Full character geometry is approved before rigging. | Not passed |
| Gate 4 | Rig passes deformation tests before animation library work. | Not passed |
| Gate 5 | Walk-jump-land works before cinematic camera/effects work. | Not passed |
| Gate 6 | Camera orbit works with character animation before environment polish. | Not passed |
| Gate 7 | Final render is repeatable and project can be reopened. | Not passed |

## Backlog

New feature ideas go here; they do not enter current work automatically (Blueprint §11). Currently empty.
