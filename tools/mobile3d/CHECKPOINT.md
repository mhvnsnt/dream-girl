# MOBILE-3D (Prisma 3D) Lane — CHECKPOINT

Lane: MOBILE-3D — Prisma 3D (Android) → Blender import path
Owner: Real. Workdir: `~/workspace/_anime-studio-stack-20261112/mobile3d/`
Started: 2026-11-12 ~18:09 CST
Blender: `~/workspace/_cut001r-v3-20261111/blender-5.2.4-linux-x64/blender` (5.2.4, headless under `xvfb-run -a env -u PYTHONPATH`)
Disk: 107G/150G used (72%), 43G free. RAM ~7.9G total.

## Step 0 — Workdir created [DONE 18:09 CST]
- `mkdir -p ~/workspace/_anime-studio-stack-20261112/mobile3d/` — empty dir confirmed.
- Blender binary exists at the stated path.
- NEXT: web research on Prisma 3D export formats (real sources, URLs cited).

## Step 1 — Web research [DONE 18:10 CST]
Sources (all fetched 2026-11-12):
- Google Play listing, Prisma3D v3.3.7, updated Sep 21 2026: "Import export different 3D file formats from Maya, Blender, Cinema4D (.obj, .fbx, .gltf, .stl, .ply, …)" — https://play.google.com/store/apps/details?id=com.prisma3D.prisma3D&gl=US
- Official site linked from Play listing: https://prisma3d.net/ (Android only; "not yet on iphone" per Play listing; App Store link exists per Meshy article but Play says Android-only — flag as unresolved)
- Innerscene Prisma3D viewer (independent reader of .prisma): .prisma = ZIP holding a folder named after the project + a .proj file + app screenshot. "Export or share the project from the app's project list. The file it writes is the .prisma project." Viewer draws meshes at saved position/rotation/scale, parent hierarchy, material COLOURS only — "Not drawn: textures, lights and cameras. Animations are not played, and rigged meshes show in their rest pose." Viewer export menu offers GLB, glTF, OBJ, STL, FBX, DAE, USDZ, 3MF, PLY, STEP, DXF, PDF, SVG, PNG, JPG. — https://www.innerscene.com/tools/prisma3d-viewer
- Meshy Prisma 3D workflow (2026): GLB import into Prisma3D 3.3.6 works with rig+animation intact; "A static prop only needs OBJ or GLB. A character with a skeleton and animation needs GLB or FBX, because OBJ and STL drop rigging entirely." — https://www.meshy.ai/tutorials/prisma-3d-models-with-meshy
- Export flow (secondary sources, HappyMod FAQ + review roundup): File menu > Export > choose format (OBJ/FBX) > save to device; video export up to 2K/60fps MP4; free export option exists (user review: "Bonus points for the free export option"). Advanced mesh tools/lighting are Pro (subscription ~₹1,000/yr per one video summary — UNVERIFIED, treat as anecdote).
- Blender 5.x importers (Blender dev docs 4.5 + community-verified 5.x references): glTF/GLB = bpy.ops.import_scene.gltf; FBX = bpy.ops.import_scene.fbx (legacy Python) AND new native bpy.ops.wm.fbx_import (5.x, experimental, C++/ufbx); OBJ = bpy.ops.wm.obj_import (old import_scene.obj removed in 4.0); STL/PLY also native. glTF is metre/Y-up/+Z, round-trips identity through Blender.
- Format survival (general, corroborated by Tripo3D + Polycam format guides): GLB = geometry+materials+embedded textures+UVs+skin/animation, single file. FBX = geometry+materials+textures+UVs+skeleton+keyframes+morphs+cameras/lights+hierarchy. OBJ = geometry+UVs+normals+materials via separate MTL + separate texture images; NO animation/rig/hierarchy. STL = geometry only. PLY = geometry + per-vertex colour, no rig/animation.
NEXT: disk search for existing Prisma 3D-format samples (running in background, session proc_d145f44e2522); then probe Blender 5.2.4's actual import operators headless.

## Step 2 — Blender operator probe [DONE 18:11 CST]
- `probe_operators.py` (701 B): Blender 5.2.4 LTS confirmed. IMPORT_SCENE_OPS: fbx, gltf. WM import/export: fbx_import, obj_import/export, ply_import/export, stl_import/export, usd, alembic. HAS_wm_fbx_import=True, HAS_import_scene_fbx=True, HAS_import_scene_gltf=True, HAS_wm_obj_import=True.
- NEXT: build round-trip fixtures + import-test each format.

## Step 3 — Round-trip fixtures [DONE 18:11 CST]
- `make_fixtures.py` (2,379 B): red cube + blue sphere, distinct materials, parented under empty "PrismaTest_Root", + 2-bone armature "TestArmature" with 45-deg keyframed rotation frames 1-24 (action "TestArmatureAction").
- `fixtures/roundtrip.glb` 74,076 B; `fixtures/roundtrip.fbx` 51,292 B; `fixtures/roundtrip.obj` 63,689 B + `fixtures/roundtrip.mtl` 418 B.
- NOTE: these are Blender-made fixtures to prove the Blender import commands ONLY — NOT Prisma 3D exports. Labelled as such in MOBILE3D.md.

## Step 4 — Import tests, first attempt [PARTIAL 18:12 CST]
- `test_import.py` (2,324 B): imports one format into a fresh scene, prints inventory, renders 640x360 EEVEE proof.
- First run of all 4 formats: imports all FINISHED, but the script crashed AFTER import on two 5.2.4 API facts before rendering:
  (1) `Action` has no `.fcurves` in 5.2.4 (actions are now layered/slotted); (2) engine enum is `BLENDER_EEVEE`, not `BLENDER_EEVEE_NEXT`.
- Inventory captured BEFORE the crash (usable, from the import itself):
  - GLB via import_scene.gltf: FINISHED; objects Icosphere(MESH), PrismaTest_Root(EMPTY), TestArmature(ARMATURE), TestCube, TestSphere; 3 meshes, 2050 verts; materials Mat_Blue, Mat_Red; armature present. ANOMALY: extra "Icosphere" mesh + 2050 vs 490 verts — glTF export/import triangulated the sphere AND added an icosphere? Needs a recheck on the fixed rerun (may be the glTF exporter's subdivision of the UV sphere; do NOT over-claim).
  - FBX legacy (import_scene.fbx): FINISHED; 2 meshes, 490 verts; Mat_Blue + Mat_Red; armature present.
  - FBX native (wm.fbx_import): FINISHED; identical inventory to legacy (2 meshes, 490 verts, both materials, armature).
  - OBJ (wm.obj_import): FINISHED; 2 meshes, 490 verts; both materials via MTL; NO armature, NO actions — as expected for OBJ.
- Script fixed (actions listed by name only; engine BLENDER_EEVEE) and full 4-format rerun started 18:13 CST.
- NOTE 18:18 CST: rerun is SLOW — VM load avg 32.55, another lane's Blender (build_v11.py, PID 4420, since 00:03) + ffmpeg + playwright all running. My Blender (PID 7156) is alive and working, just CPU-starved. NOT killing anything (never kill in-progress work). Waiting for the loop to finish; renders are secondary to the inventory numbers, which are already captured above.
- NEXT: collect rerun output (proof PNGs + full inventory incl. actions/textures), fill MOBILE3D.md proof section, finish disk-search numbers.

## Step 5 — Disk search [DONE 18:20 CST]
- Full workspace scan completed (exit 0, ~13.7 min wall): obj 596, fbx 389, gltf 221, glb 9,162, prisma 0, stl 1, ply 2.
- "prisma" grep over *.md: only hits are MEMORY.md copies inside self_improvement/staging/memory/... reconciliation snapshots (database-toolkit/memory text, NOT Prisma 3D files).
- CONCLUSION: zero .prisma files on disk; no file identifiable as a Prisma 3D export. End-to-end proof needs the owner's phone export.

## Step 6 — Import tests, fixed rerun [DONE 18:31 CST]
- All 4 imports FINISHED (see MOBILE3D.md table): GLB (armature + action survived), FBX legacy (same), FBX native (same), OBJ (geometry + materials only, no rig/animation — expected).
- Two 5.2.4 API facts learned the hard way: Action has no .fcurves (layered actions now); render engine enum is BLENDER_EEVEE, not BLENDER_EEVEE_NEXT.
- First-pass renders had BAD framing (objects half out of frame) — caught by looking at the images, fixed with a true look-at camera, re-rendered. Second-pass proofs verified by eye: red cube + blue sphere fully in frame, correct colours.
- Final proofs: proof_glb.png 100,443 B; proof_fbx_legacy.png 104,409 B; proof_fbx_native.png 104,409 B; proof_obj.png 104,362 B.

## Step 7 — GLB "Icosphere" anomaly [RESOLVED 18:33 CST]
- GLB import adds a stray "Icosphere" mesh (42 verts, 80 faces, no material, at origin). Parsed roundtrip.glb JSON directly: file contains exactly 2 meshes (Cube, Sphere), 5 nodes, 1 skin, 1 animation — NO icosphere. So it is importer-generated (placeholder for the armature/skin joint), safe to delete, not part of the model.
- Sphere vert inflation on GLB import (482 -> 1,984) is vertex-splitting at UV/normal seams; dims/location/material exact — normal glTF behaviour, not damage.

## Step 8 — Deliverables [DONE 18:50 CST]
- MOBILE3D.md (filled with proof table, per-format survival, sources, unproven list, ask-for-Real text).
- import_prisma.py (copy of test_import.py, 2,324+ B) — the runnable import+render script named in MOBILE3D.md §6.
- incoming/ dir created (empty) — drop Real's phone export here.
- probe_operators.py, make_fixtures.py, test_import.py, check_glb_anomaly.py, fixtures/, proof_*.png all in workdir.
- NOT staged to git (coordinator stages). No purchase, no card anywhere.
- NEXT (needs owner): one real Prisma 3D export (GLB first) from his phone -> incoming/ -> run import_prisma.py -> render -> end-to-end proof complete.
