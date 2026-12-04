# PROJECT_MASTER – Animation Engine

**Source:** `Anime_Animation_Development_System_Blueprint_v1.docx` (Version 1.0, Review Draft, 04 December 2026), referred to below as **"Blueprint"**. Section numbers (§) use the blueprint's **body headings** (see [OPEN_ISSUES.md](OPEN_ISSUES.md) OI-005 about the table-of-contents numbering mismatch).

Status labels: **Approved**, **Pending**, **Proposed**, **Verified**, **Experimental** (defined in [README.md](../README.md#status-labels-used-in-all-documents)).

---

## 1. Vision (Blueprint §1.1)

Build a programming-based animation creation application. The user provides human photo references or 2D anime character sheets / body-part images. The system analyses these references and **assists** in constructing a 3D character, then creates materials, rigging and animation setup. The user controls movements, camera, environment and effects through visual controls and/or approved scripts, and renders the final video.

Overall flow: **Reference images → 3D character → rigged animation → cinematic scene → rendered video.**

## 2. Primary goals (Blueprint §1.2)

1. Pipeline to create a 3D human-like character from human reference images, then apply anime stylization.
2. Separate pipeline to construct a stylized 3D character from 2D anime drawings / turnaround sheets.
3. Preserve character identity, face, hairstyle, costume, proportions and colours as close to the reference as practical.
4. Create an animation-ready skeleton, skinning, facial controls and reusable animation actions.
5. Create walking, running, jumping, fighting, posing and camera choreography.
6. Control scene composition, backgrounds, lighting, anime shading, outlines and effects.
7. Preview, revise, validate and export video.

## 3. The two input pipelines

| | Pipeline A – Human photo to 3D | Pipeline B – 2D anime drawing to 3D |
|---|---|---|
| Input | Real human photographs | 2D anime character drawings / turnaround sheets |
| Views | Front, side, back, 3/4 (**Approved**, D-002) | Front, side, back, 3/4 (**Approved**, D-002) |
| Main work | Analyse facial/body proportions; construct and adjust 3D geometry; materials, textures, hair, clothing, details; anime stylization | Analyse proportions and visual features; construct anime-specific geometry; face, eyes, hair, clothing, body details |
| Evaluation | Evaluated **separately** from Pipeline B (**Approved**, D-001) | Evaluated **separately** from Pipeline A (**Approved**, D-001) |
| Blueprint detail | §5.1 (steps A1–A7) | §5.2 (steps B1–B7) |

Both pipelines should eventually produce characters compatible with a **shared rigging and animation system** (CLAUDE.md §2). Step-by-step detail lives in [ARCHITECTURE.md](ARCHITECTURE.md#4-character-reconstruction-pipelines).

## 4. Larger vision areas

Character modelling · Materials and textures · Skeleton and skinning · Facial controls · Animation · Camera controls · Environments and lighting · Visual effects · Timeline and preview · Rendering and video export.

These are delivered phase by phase — see [ROADMAP.md](ROADMAP.md). The full vision must not be implemented in one task.

## 5. Non-goals and exclusions (Blueprint §1.3)

- No AI image generation, AI video generation, text-to-image or text-to-video services (**Approved**, D-004).
- Do not promise that one uploaded image will automatically produce a perfect, fully rigged, production-ready character.
- Do not assume studio-level (e.g. "Demon Slayer"-level) output in the first release.
- The first version does not aim to replace a complete professional animation studio; the target is a **working, extendable pipeline**.

## 6. Technical boundaries

| # | Boundary | Status / source |
|---|---|---|
| 1 | Use programming, geometry, mathematical algorithms and existing software tools. | CLAUDE.md §3 |
| 2 | No generative AI to create images, characters, videos or animation frames. | **Approved** D-004 |
| 3 | ML models are permitted for analysis, detection and measurement. Computer-vision landmark detection is analysis, not generative creation (Blueprint §1.3 terminology note). | **Approved** D-003 |
| 4 | Prefer local execution, free tools and open-source software. | **Approved** D-005 |
| 5 | Paid cloud APIs require explicit owner approval. | **Approved** D-006 |
| 6 | Do not assume one image contains complete 3D information; do not claim accurate reconstruction of hidden surfaces without evidence. | CLAUDE.md §3; Blueprint §3 |
| 7 | Evaluate performance against the owner's PC; do not select heavy tools without checking compatibility and performance. | CLAUDE.md §3; Blueprint §12.1 |
| 8 | Commercial usage is not planned. | **Approved** D-007 |

### Target hardware

| Item | Specification | Status |
|---|---|---|
| OS | Windows 11 | Verified (environment info, 2026-12-04) |
| CPU | AMD Ryzen 7 4800H | Verified (system query, 2026-12-04) |
| RAM | 16 GB (15.4 GB usable reported) | Verified (system query, 2026-12-04) |
| GPU | NVIDIA GTX 1650 Ti, 4 GB VRAM, driver 621.47 | Verified (`nvidia-smi`, 2026-12-04) |

Performance limits of this hardware for specific tools are **not yet measured** (see [OPEN_ISSUES.md](OPEN_ISSUES.md)).

## 7. Core technical truth (Blueprint §3)

- **An image is not a 3D model.** A 2D image contains pixels. It does not contain complete 3D geometry, hidden surfaces, bone locations, mesh topology or rig weights. Missing information must come from other views, a predefined model/template, rules, or human correction.
- **Critical feasibility rule:** missing back/depth details are not magically recovered. They must be supplied by more views, created using a suitable base model / procedural rules, or corrected manually.

### 7.1 Mesh terms (Blueprint §3.2)

| Term | Meaning |
|---|---|
| Vertex | 3D point with X, Y, Z coordinates. |
| Edge | Connection between two vertex indices. |
| Face / polygon | Surface bounded by connected vertices. |
| Topology | Rules describing which vertices form edges and faces. |
| Material / texture | How a surface looks: colour, patterns, roughness, shading etc. |
| Rig / armature | Digital bones and control hierarchy. |
| Skinning / weights | How strongly each bone influences mesh vertices. |

Vertex positions alone are not enough: correct topology, surface depth, normals and material data are also needed. The Blender Python API can create meshes from vertex/edge/face arrays; it does not infer a finished anime face automatically.

### 7.2 What each input can tell us (Blueprint §3.3)

| Input evidence | Can help infer | Cannot reliably reveal alone |
|---|---|---|
| One front photo/drawing | 2D outline, visible landmarks, colours, visible details | True depth, back of head, hidden ear/hair/clothing, exact side profile |
| Front + side + back views | Proportions, approximate depth, hidden-side design evidence | Exact geometry between views; unseen interior/occluded parts |
| Many real photos around subject | Camera poses and some 3D structure when texture/overlap/lighting are suitable | Reliable reconstruction from flat drawings, textureless or inconsistent images |
| Separate body-part drawings | Artwork for cut-out/2D rig; approximate part shapes | A complete 3D volume unless depth/modelling is added |
| Face landmarks | Facial feature locations and rough shape constraints | Full face surface, anime topology, hair, clothes or body rig |

### 7.3 Reconstruction levels (Blueprint §3.4)

| Level | Meaning | Target use |
|---|---|---|
| Level 1 – Reference-assisted | System detects/places landmarks and fits a known base mesh; user corrects results. | First achievable prototype (**Proposed**) |
| Level 2 – Semi-automatic | Separate face/body/hair/clothes fitting, texture projection, auto-rig suggestions and guided correction. | Intermediate product capability (**Proposed**) |
| Level 3 – High automation | More automatic reconstruction and rigging across varied inputs. | Long-term research goal; **not guaranteed** |

## 8. Expected user workflow (Blueprint §2.2)

1. Create a project and import reference images.
2. Choose input workflow: Human-to-3D or 2D-Anime-to-3D.
3. System analyses images and displays detected landmarks / segmentation / confidence.
4. User corrects landmarks, chooses a base template, approves proportions.
5. System creates a draft 3D model with front, side, back and 3/4 previews.
6. User corrects geometry, colours, hair, clothing and hidden areas using guided controls.
7. System creates or applies a rig; user checks test poses and corrects deformation.
8. User creates animation from reusable actions, keyframes, procedural controls or imported motion.
9. User arranges camera, environment, lighting and effects on a timeline.
10. System previews, validates and renders the final video.

## 9. Input types (Blueprint §2.1)

| Input | Examples | Minimum useful information |
|---|---|---|
| Human references | Front, side, 3/4 face/body photos | Same person, clear views, consistent appearance; more views improve geometry evidence. |
| Anime references | Front/side/back/3/4 character sheet | Consistent character across views; clean, readable proportions. |
| Body-part assets | Head, torso, arms, hands, legs, hair, clothes | Layer names or user-assisted part mapping; joint/pivot positions. |
| Scene assets | Background images, props, environment references | Image files, dimensions, intended camera/layout. |
| Animation brief | Walk, jump, turn, fight, camera orbit | Action order, duration, direction, style and timing. |

How much confidence/manual effort each input type gets is a **Pending** decision (P-006 in [DECISIONS.md](DECISIONS.md)).

## 10. Required outputs (Blueprint §2.3)

| Output | Description |
|---|---|
| 3D character asset | Editable mesh, materials, textures and reference association. |
| Rigged character | Armature, bone hierarchy, vertex groups/weights, facial controls where supported. |
| Animation actions | Reusable walk, run, jump, idle, turn, attack, landing and other actions. |
| Scene project | Characters, props, environment, cameras, lights and timeline. |
| Rendered video | Video file with selected resolution, frame rate, duration and format. |
| Project package | Source project, assets, configuration, scripts and render output. |

## 11. Roles and responsibilities (Blueprint §10; CLAUDE.md §1)

| Role | Responsibilities | Must not |
|---|---|---|
| **User – Project owner / learner / final decision-maker** | Understand and approve requirements; provide reference assets; review visuals; accept/reject deliverables. | Should not be pressured to approve unclear technical decisions. |
| **ChatGPT – Solution architect / requirements analyst / planner / mentor / reviewer / quality gatekeeper** | Explain concepts; define requirements; compare options; plan tasks; review code, tests and output; track scope and decisions. | Claim untested code works; silently change architecture; approve on the user's behalf. |
| **Claude Code – Implementation developer** | Read project instructions; implement only approved tasks; write tests; run checks; report files changed, commands, results and known limitations. | Add unapproved features, replace the stack, skip tests or invent completed results. |

**Communication:** explanations use simple English with Telugu summaries (**Approved**, D-010). The owner has no 3D modelling background; technical terms must be explained.

### 11.1 Standard task cycle (Blueprint §10.1)

1. ChatGPT prepares one scoped requirement and explains it.
2. User asks questions and approves or requests changes.
3. ChatGPT creates a Claude implementation brief with scope, files/modules, constraints and acceptance tests.
4. Claude implements only that approved task and reports exact changes and test results.
5. ChatGPT reviews the implementation against the requirement.
6. User runs or reviews the output and gives acceptance.
7. Only then is the next task unlocked.

### 11.2 Required Claude completion report (Blueprint §10.2; expanded by CLAUDE.md §6)

Blueprint §10.2 requires every Claude completion report to state:

1. What requirement was implemented?
2. Which files were created or modified?
3. What design/technical choices were made and why?
4. Which tests and commands were run?
5. Exact test results; include failures.
6. Known limitations and manual steps.
7. Screenshots/renders or reproducible output paths when available.
8. Any deviation from approved scope (must be disclosed).

CLAUDE.md §6 adds the A–J report structure (task summary, files inspected, files created/modified, technical explanation, tests, visual evidence, limitations, documentation updates, pending decisions, next recommended task).

## 12. Governance and change control (Blueprint §11; CLAUDE.md §4)

- Maintain a master roadmap ([ROADMAP.md](ROADMAP.md)) and a decision log ([DECISIONS.md](DECISIONS.md)).
- Every phase has scope, deliverables, acceptance criteria and explicit approval status.
- New features go into a backlog; they do not enter current work automatically.
- Architecture changes require impact analysis and owner approval.
- Keep checkpoints before major changes. Git installation and repository initialisation are outside the approved project scope (**Approved**, D-011); do not install or configure Git unless the owner changes this decision. The resulting lack of version control is tracked as [OPEN_ISSUES.md](OPEN_ISSUES.md) OI-003.
- Store sample inputs and expected outputs in a controlled test-assets folder (location not yet defined).
- Pin tool versions and document setup commands.
- Never delete or overwrite user assets without explicit approval.
- A phase is complete **only** when its deliverable runs, tests pass, visual output is reviewed and the owner approves it (Blueprint §9.2 acceptance rule).

## 13. Definition of the first end-to-end proof (Blueprint §15)

Before calling the project successful, we should demonstrate one small vertical slice rather than many disconnected features.

| Step | Proof output |
|---|---|
| 1. Input | One human multi-view reference set and one anime turnaround reference set. |
| 2. Analysis | Landmarks/measurements visible and editable. |
| 3. Geometry | Two draft heads fitted to their respective references; multi-view turntable preview. |
| 4. Appearance | Basic materials/colours applied; major visible features recognisable. |
| 5. Rig | One simple head/neck or upper-body rig test; later expand to full body. |
| 6. Animation | Simple head turn or body pose change. |
| 7. Render | Short preview video showing camera movement around the test model. |

**Success does not mean** perfect production-grade anime likeness. It means the pipeline is technically working, the output is inspectable, limitations are known, and next improvement steps are clear.

Status: **Proposed** (from blueprint; not yet approved as the Phase 0 exit target).
