# ARCHITECTURE – Animation Engine

**Status of this whole document: Proposed.** It transfers the blueprint's *proposed* high-level architecture (Blueprint §4–§7). Nothing here is a final architecture or technology decision. The final architecture is Phase 0 deliverable **D0.5** and needs owner approval at Gate 0. Blueprint §4: *"Phase 0 may change module boundaries after prototypes."*

---

## 1. System layers (Blueprint §4) – Proposed

| Layer | Modules | Responsibility |
|---|---|---|
| User application | Project manager, asset importer, viewport, property panels, timeline, preview/export UI | User interaction and project workflow |
| Input processing | Image loader, reference organiser, image validation, landmark/segmentation tools | Read inputs, normalise images and prepare analysis data |
| Reconstruction | Human reconstruction, anime reconstruction, base mesh fitting, geometry builder, texture projection | Create draft character geometry and appearance |
| Character system | Character asset format, materials, hair/clothing, skeleton, skinning, facial rig | Create reusable animation-ready characters |
| Animation | Action library, keyframe system, procedural movement, constraints, retargeting (optional) | Control body and facial motion |
| Scene system | Environment, props, camera, lighting, effects | Build cinematic shots |
| Render/output | Preview renderer, final renderer, video encoding, project packaging | Produce final outputs |
| Quality/automation | Validation, test runner, logs, versioning, asset checks | Catch errors and preserve reproducibility |

How the application is packaged (standalone app, Blender add-on, or external controller + Blender) is **Pending** (P-001).

## 2. Data flow (Blueprint §4.1) – Proposed

```
1. Import  → validate → organise reference assets
2. Analyse → landmarks / masks / measurements / confidence data
3. Select reconstruction route → fit base geometry → create missing geometry
4. Apply textures/materials → inspect multi-view result → user correction
5. Build rig → skin mesh → test poses → fix deformation
6. Create animation → place camera and scene → preview
7. Render → encode video → package project and assets
```

## 3. Character asset structure (Blueprint §4.2) – Proposed, conceptual

Each character is stored as a **versioned asset** containing:

- source references
- input type
- measurements
- mesh data
- materials
- textures
- rig definition
- skinning weights
- facial controls
- reconstruction settings
- manual corrections
- validation report

Purpose: the same character can be reused in multiple scenes. The concrete file format is **not defined** (part of D0.5).

## 4. Character reconstruction pipelines

Pipelines A and B are evaluated separately (**Approved**, D-001) and both accept front, side, back and 3/4 views (**Approved**, D-002). The steps below are the blueprint's plan (**Proposed**). Whether each step is feasible is **unknown** until Phase 0 research.

### 4.1 Pipeline A – Human image → 3D human → anime stylization (Blueprint §5.1)

| Step | What the software does | User involvement |
|---|---|---|
| A1. Input preparation | Checks photo quality, view labels, scale and consistency. | Provide multiple clear views; identify front/side/back. |
| A2. Face/body analysis | Detects landmarks, silhouettes and body proportions. | Review and correct incorrect points. |
| A3. 3D reconstruction | Fits a parametric/base human model or reconstructs from suitable multi-view evidence. | Choose base template; adjust depth and proportions. |
| A4. Geometry refinement | Builds/adjusts face, body, hands, feet and other geometry. | Correct important identity details. |
| A5. Anime stylization | Changes eye size, nose simplification, jaw, head/body ratio, hair/clothing style using explicit controls. | Select stylization values and review likeness. |
| A6. Materials/textures | Assigns skin, hair, eye, clothing colours and texture maps. | Correct colour/pattern details. |
| A7. Validation | Shows front, side, back, 3/4 and expression previews. | Approve or request correction. |

> Blueprint caution: Human-to-anime is not simply face landmark detection. A stylization system must transform geometry and materials. A real person photo does not reveal every hidden surface; multi-view capture or manual correction is required.

### 4.2 Pipeline B – 2D anime drawing → 3D anime character (Blueprint §5.2)

| Step | What the software does | User involvement |
|---|---|---|
| B1. Input preparation | Imports turnaround sheets and separates labelled body-part images if available. | Supply consistent front/side/back/3/4 views. |
| B2. Character analysis | Measures silhouette, head/body ratio, eye placement, costume boundaries and colours. | Correct part labels and landmarks. |
| B3. Anime base selection | Loads a compatible stylized base topology/template. | Choose closest face/body template. |
| B4. Multi-view fitting | Adjusts template width, height, depth, jaw, eyes, nose, limbs and costume proportions to references. | Correct views where the fit is wrong. |
| B5. Detail construction | Creates hair clumps, eyes, nose, mouth, costume layers, accessories and other geometry. | Supply details not visible or ambiguous. |
| B6. Texture/material setup | Projects or creates colours and patterns; prepares UVs/materials. | Correct colours, line details and patterns. |
| B7. Validation | Renders turntable and checks identity consistency from multiple angles. | Approve/correct model. |

> Blueprint caution: A 2D anime illustration is not a textured 3D scan. A generic photogrammetry pipeline is not expected to reconstruct stylized line art correctly. "Stylized template + multi-view fitting + procedural detail construction + guided manual correction" is the safer **starting hypothesis** (**Experimental**, not proven).

### 4.3 Shared reconstruction services (Blueprint §5.3) – Proposed

- Reference image manager and view alignment
- Landmark editor with confidence display
- Silhouette / segmentation review
- Parametric base mesh library
- Mesh fitting and deformation tools
- Hair and clothing construction tools
- UV and texture/material tools
- Multi-view comparison and turntable preview
- Manual correction and version history

## 5. Modelling, materials, rigging, animation, camera, effects (Blueprint §6) – Proposed

### 5.1 Geometry construction (§6.1)
The geometry builder creates vertices, edges and faces from defined topology and coordinates. For production-quality faces, hands, hair and clothing, topology must be designed for deformation and appearance. A raw point cloud or triangulated scan is **not** automatically a clean animation mesh.

### 5.2 Materials and textures (§6.2)
- Material presets: skin, hair, eye, fabric, metal, leather and effects.
- Texture maps: base colour, roughness, normal and other maps only where needed.
- UV mapping: connects 2D texture coordinates to the 3D mesh surface.
- Anime look: controlled cel shading, outline treatment, shadow bands and highlight rules.
- Reference colour sampling can match visible colours; hidden surfaces need chosen colours/patterns.

### 5.3 Rigging and skinning (§6.3)

| Part | Meaning | Validation |
|---|---|---|
| Armature | Bone hierarchy: root, spine, neck, head, arms, hands, hips, legs, feet, fingers | Check hierarchy and joint placement |
| Controls | IK/FK, constraints, control shapes and limits | Move hands/feet and test control behaviour |
| Skinning | Assign mesh vertices to bones using weights or object-to-bone parenting | Bend elbows, knees, shoulders and hips; inspect deformation |
| Facial rig | Blendshapes/shape keys or bone controls for eyes, brows, mouth and jaw | Blink, talk, smile, frown and test expressions |
| Clothing/hair rig | Secondary bones, cloth/hair simulation or controlled geometry | Jump, turn and attack without severe clipping |

### 5.4 Animation engine (§6.4)
- Keyframe animation: set pose/position at chosen frames; software interpolates between keys.
- Reusable action library: idle, walk, run, jump, land, turn, attack, defend and reactions.
- Procedural controls: speed, stride length, jump height, turn angle.
- Animation blending: transition between walk, run, jump and landing without abrupt pose changes.
- Motion retargeting may be evaluated later; **not** a first-phase dependency.
- Frame-by-frame 2D effects can be layered over 3D animation where hand-drawn accents are needed.

Authoring method (visual timeline / scripts / hybrid) is **Pending** (P-003).

### 5.5 Camera and cinematography (§6.5)
- Camera position, target, focal length, lens, depth of field and framing.
- Orbit around a character or target with start/end angles and duration.
- Dolly, pan, tilt, tracking, crane and camera shake controls.
- Shot timeline: camera movement can run simultaneously with character animation.
- Multi-camera preview and shot continuity checks.

### 5.6 Effects and environment (§6.6)

| Area | Potential capabilities | Priority (blueprint) |
|---|---|---|
| Environment | Ground, sky, rooms, streets, forests, props, background planes/geometry | MVP: simple environment and imported background |
| Lighting | Key/fill/rim lights, shadows, exposure and colour management | MVP: basic controllable lighting |
| Anime effects | Water/fire/lightning trails, impact lines, dust, smoke, speed lines | Later phase; start with simple reusable effects |
| Compositing | Layer effects, outlines, colour adjustments, glow and final shot polish | Later phase |

Overall style target (2D / 3D cel-shaded / hybrid) is **Pending** (P-004).

## 6. Candidate technology stack (Proposed – not selected)

Blueprint §7: *"These are candidates for Phase 0 evaluation, not approved final choices."* Final selection is **Pending** (P-009) and is Phase 0 deliverable D0.3.

| Technology | Potential role | Why evaluate it | Caution (from blueprint) | Local availability (2026-12-04) |
|---|---|---|---|---|
| Blender + Python API | 3D scene, mesh, armature, materials, keyframes, camera, rendering | Scriptable 3D application; Python API can create and edit scene data | Blender is a 3D engine/workspace, not an automatic image-to-character solution | **Verified installed:** Blender 5.3 at `C:\Program Files\Blender Foundation\Blender 5.3\` (not on PATH). Suitability **not tested**. |
| Python | Orchestration, processing, project tools, automation | Good glue language; accessible for learning | Keep heavy geometry/rendering in specialised libraries/Blender | **Two installations verified** (PH0-002, 2026-12-05): system Python 3.15.2 and Blender's bundled Python 3.13.13. See §6.0. Library runtime compatibility **not tested** (D-009, P-007). |
| OpenCV | Image loading, filtering, contours, calibration, traditional CV | Non-generative image-processing toolkit | Does not automatically understand anime semantics or reconstruct full 3D characters | Not checked / not installed |
| MediaPipe Face Landmarker (optional) | Human facial landmarks and expressions | Can output facial landmarks and blendshape scores | ML-based (analysis, not generation). ML analysis category approved (D-003); installing it still needs task approval. | Not checked / not installed |
| COLMAP (conditional) | Multi-view real-photo 3D reconstruction | Structure-from-Motion / Multi-View Stereo from overlapping views | Best for textured real-world photo collections; not a default solution for flat anime drawings | Not found on PATH |
| FFmpeg | Video encoding and format conversion | Mature command-line video pipeline | Rendering itself remains Blender or another renderer | **Verified installed:** FFmpeg 9.1 (essentials build, via Chocolatey). Suitability **not tested**. |
| OpenToonz (optional later) | 2D frame-by-frame / 2D compositing | Could support hand-drawn 2D elements | Do not add unless a 2D workflow proves necessary | Not checked |

"Verified installed" means only that the program was found on this PC on 2026-12-04. It does **not** mean it was tested for this project.

### 6.0 Python installations (verified in PH0-002, 2026-12-05)

There are two separate Python installations on the target PC. They are independent: packages installed in one are not available in the other.

| Installation | Version | Path | Role (what it is) | Evidence |
|---|---|---|---|---|
| **System Python** | 3.15.2 (standard build, not free-threaded) | `C:\Python315\python.exe` | General-purpose Python interpreter installed on Windows. Blender does not use it. Only `pip` is installed in it. | `py -0p`; `python -I -c "sys.version"`; `pip list` (TEST_REPORT.md, PH0-002 E2) |
| **Blender bundled Python** | 3.13.13 | `C:\Program Files\Blender Foundation\Blender 5.3\5.3\python\bin\python.exe` (bundled with Blender 5.3.0) | The interpreter Blender uses to run its Python API (`bpy`) and any scripts run inside Blender. Ships with numpy 2.3.4. | Bundled `python.exe -I -c "sys.version"`; `blender --background … --python-expr` → `BPY_OK 5.3.0`, `PYTHON 3.13.13` (TEST_REPORT.md, PH0-002 E2) |

- **Which Python the project's own tools will use is not decided** (P-007, **Pending**).
- **D-009 applies:** Python compatibility must be tested before selecting a version.
- **Python 3.13 is a candidate for evaluation only, not an approved selection.** It is a candidate because it matches Blender's bundled version, and OpenCV-Python and MediaPipe officially list 3.13 as supported (PH0-002, E4).
- Python 3.15 is not officially listed as supported by OpenCV-Python or MediaPipe, and pycolmap publishes no 3.15 wheel (PH0-002, E4).
- **Runtime compatibility of any candidate package has not been tested** on either Python installation.

### 6.1 Technology selection rules (Blueprint §7.1)

1. No technology is selected only because it is popular; each must solve a defined requirement.
2. Prefer local/offline tools and open formats where practical (D-005).
3. Avoid generative image/video services and APIs (D-004).
4. Separate optional ML-based analysis from non-ML image processing; ask owner approval before adding ML dependencies.
5. Keep the first prototype small and compatible with the owner's hardware.
6. Pin software versions and record installation steps before implementation.
7. Classify every dependency as **traditional CV**, **ML analysis** or **generative** (Blueprint §12, "Unclear AI boundary"). Generative is prohibited (D-004).

## 7. Hardware-aware design (Blueprint §12.1) – Proposed

The initial design should support a lightweight local workflow: low-resolution previews, proxy meshes, modular processing, and optional high-quality rendering as a separate step. Phase 0 must **benchmark the actual computer** before deciding mesh density, render engine, resolution and any GPU-dependent tools. No benchmarks have been run yet.

## 8. Open architecture questions

Tracked in [OPEN_ISSUES.md](OPEN_ISSUES.md) and [DECISIONS.md](DECISIONS.md) Part 2 (P-001 to P-010).

## 9. References (Blueprint §16)

Blueprint note: these public references support the candidate technology discussion. They do not prove that the complete proposed product is already solved. Links were copied from the blueprint and have **not** been re-checked in PH0-001.

| Reference | Relevance (from blueprint) | URL |
|---|---|---|
| Blender Python API – Mesh data | Mesh vertices, edges, loops and polygons; basis for programmatic mesh construction | https://docs.blender.org/api/current/bpy.types.Mesh.html |
| Blender Manual – Animation & Rigging | Armatures, bones, skinning, posing, keyframes and animation concepts | https://docs.blender.org/manual/en/latest/animation/ |
| Blender Manual – Armature Skinning | How meshes are linked to bones and deformed using vertex groups/weights | https://docs.blender.org/manual/en/5.0/animation/armatures/skinning/introduction.html |
| Blender Python API – Animation keyframes | Python API examples for inserting animation keyframes | https://docs.blender.org/api/dev/info_quickstart.html |
| MediaPipe Face Landmarker | Optional ML-based facial landmark and blendshape analysis; not generative image creation | https://developers.google.com/edge/mediapipe/solutions/vision/face_landmarker |
| COLMAP Tutorial | Structure-from-Motion and Multi-View Stereo from overlapping images of the same object | https://colmap.readthedocs.io/en/stable/tutorial.html |
| COLMAP Project | Open-source multi-view reconstruction pipeline and Python bindings | https://colmap.github.io/ |
