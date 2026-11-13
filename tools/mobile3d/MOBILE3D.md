# Prisma 3D (Mobile) → Blender — Verified Import Path

**Lane:** MOBILE-3D · **Date:** 2026-11-12 · **Owner:** Real
**Blender tested:** 5.2.4 LTS at `~/workspace/_cut001r-v3-20261111/blender-5.2.4-linux-x64/blender`
(headless: `xvfb-run -a env -u PYTHONPATH <blender> -b --factory-startup --python <script>`)
**Workdir:** `~/workspace/_anime-studio-stack-20261112/mobile3d/`

> **STATUS — path verified from docs + Blender-side round-trip proof; NO real Prisma 3D
> export on disk yet.** No `.prisma` / Prisma-origin file was found on this machine (see
> §5). The Blender import commands below are proven working on this exact build, but
> **end-to-end proof still needs the owner's phone export** — one GLB (or FBX) exported
> from Prisma 3D on his phone, sent to the VM, imported, rendered. Do not treat this
> document as end-to-end proof until that file exists.

## 1. What Prisma 3D is

Prisma3D is a 3D modelling + animation app for **Android phones/tablets** (v3.3.7,
updated 2026-09-21; 10M+ downloads; free to start with in-app purchases). It does
modelling, rigging, keyframe animation, lighting and video rendering on the device.
The Google Play listing says "(not yet on iphone)". The official site is
https://prisma3d.net/ (linked from the Play listing).

## 2. Export formats (from Prisma 3D, on the phone)

The Google Play listing states, verbatim: *"Import export different 3D file formats
from Maya, Blender, Cinema4D (.obj, .fbx, .gltf, .stl, .ply, …)"*.
Changelog notes: Mar 2026 "Export objects in .obj format improved"; May 2026
"Obj exports correctly".

| Format | What it is | What survives to Blender | What it LOSES |
|---|---|---|---|
| **GLB** (.glb, binary glTF) | Single self-contained file | Mesh, materials + embedded textures, UVs, skin/rig, animation clips, hierarchy, metre scale | Prisma-native extras (modifiers, app lights/cameras, keyframe interpolation flavour) |
| **glTF** (.gltf + .bin + images) | Same data, multi-file | Same as GLB | Same as GLB, plus: lose/break the sidecar files and textures break — must keep the whole folder together |
| **FBX** (.fbx) | Autodesk interchange | Mesh, materials/textures, UVs, skeleton/rig, keyframe animation, morphs, cameras/lights, hierarchy | Some material fidelity (Blender rebuilds FBX materials as Principled approximations); bone-axis quirks possible |
| **OBJ** (.obj + .mtl + images) | Geometry exchange | Mesh, UVs, normals, material names/colours via MTL | **Rig, animation, hierarchy, cameras, lights — all gone.** Static geometry only. Must keep .obj + .mtl + texture images together |
| **STL** (.stl) | Print/mesh only | Mesh geometry only | Materials, textures, UVs, rig, animation, names, hierarchy — all gone |
| **PLY** (.ply) | Scan/mesh only | Mesh geometry + per-vertex colour | Materials, textures, rig, animation, hierarchy |
| **.prisma** (native project) | ZIP: folder named after the project + a `.proj` file + app screenshot | **Blender CANNOT import this directly.** It is the whole project, not a mesh format. Meshes inside are readable by third-party tools (see §4) | Textures, lights, cameras are not drawn by independent readers; animations do not play; rigged meshes show in rest pose (per the Innerscene reader's own notes) |
| Video (MP4, up to 2K/60fps per app reviews) | Rendered animation | N/A — finished video, not a 3D asset | Everything 3D; useful as reference / for the show only as footage |

**Recommendation for Dream Girl work:** export **GLB first** (single file, textures
embedded, rig+animation survive — and GLB is the format Prisma 3D itself imports
with rig+animation intact, per the Meshy 2026 workflow test on Prisma3D 3.3.6).
Use **FBX** if GLB ever fails or if the target is a game engine. Use **OBJ** only
for static props. Never use STL/PLY for show assets.

## 3. Getting the file off the phone (verified from sources)

1. In Prisma 3D: **File menu → Export → choose format (GLB / FBX / OBJ…)** → save to
   device. (Secondary source: HappyMod FAQ summary of the in-app flow.)
2. For a whole project: **Export/share the project from the app's project list** —
   the file it writes is the **`.prisma`** project file. (Innerscene FAQ.)
3. Send the file to the VM by any route Real already uses (Messenger/Drive/TeraBox/
   GitHub release). **Keep sidecar files together:** a `.gltf` export needs its `.bin`
   + images; an `.obj` export needs its `.mtl` + texture images in the same folder.
   A lone `.obj` or `.gltf` with its sidecars missing imports as grey geometry.
4. Drop it in `~/workspace/_anime-studio-stack-20261112/mobile3d/incoming/` and run
   the import script in §6.

## 4. The .prisma native project — what to do with it

Blender has no `.prisma` importer. Two routes if only a `.prisma` arrives:

- **(a) Re-export from the phone** as GLB/FBX — the clean route; ask Real to do this
  in the app. Preferred.
- **(b) Convert via a reader:** the free Innerscene Prisma3D viewer
  (https://www.innerscene.com/tools/prisma3d-viewer) reads `.prisma` files in the
  browser (nothing uploaded by default) and its Export menu offers GLB, glTF, OBJ,
  STL, FBX, DAE, USDZ, 3MF, PLY, STEP, DXF, PDF, SVG, PNG, JPG. Caveat, from that
  page itself: it draws meshes + material colours only — **no textures, no lights,
  no cameras, no animation, rigged meshes in rest pose**. So a `.prisma` → GLB
  conversion through that viewer is a **geometry + flat-colour** rescue, not a full
  round-trip. Unverified on this VM (no `.prisma` sample exists to test it with).

## 5. Disk search for existing Prisma 3D samples

Searched `~/workspace` for `*.obj *.fbx *.gltf *.glb *.prisma *.stl *.ply`
(2026-11-12, full workspace scan, completed). Final counts: `.obj` 596, `.fbx` 389,
`.gltf` 221, `.glb` 9,162, **`.prisma` 0**, `.stl` 1, `.ply` 2.
**Result: no file on disk is identifiable as a Prisma 3D export.** The thousands of
`.glb`/`.obj`/`.fbx` files are from other pipelines (Quaternius, AshLane repo assets,
stage models, etc.); none is named or documented as Prisma-origin, and **zero
`.prisma` files** exist anywhere on disk. The only "prisma" hits in workspace
Markdown are copies of MEMORY.md inside `self_improvement/staging/memory/...`
memory-reconciliation snapshots (the word there is the database toolkit / memory
text, not Prisma 3D files).

Because no real sample exists, the proof below uses Blender-made round-trip
fixtures — they prove the **Blender import commands**, not a Prisma export.
Labelled as such everywhere.

## 6. Blender import path — VERIFIED on Blender 5.2.4 LTS (this build)

Operator probe (headless, 2026-11-12) confirmed present in this exact build:

- `bpy.ops.import_scene.gltf` — glTF/GLB ✅
- `bpy.ops.import_scene.fbx` — FBX, legacy Python importer ✅
- `bpy.ops.wm.fbx_import` — FBX, new native C++ (ufbx) importer, 5.x ✅
- `bpy.ops.wm.obj_import` — OBJ ✅ (old `import_scene.obj` was removed in Blender 4.0)
- `bpy.ops.wm.ply_import`, `bpy.ops.wm.stl_import` — PLY/STL ✅

### Exact headless commands

```bash
BL=~/workspace/_cut001r-v3-20261111/blender-5.2.4-linux-x64/blender
# GLB / glTF (recommended)
xvfb-run -a env -u PYTHONPATH $BL -b --factory-startup --python import_prisma.py -- glb  /path/to/model.glb  /path/to/out.png
# FBX (legacy importer — most options, most documented)
xvfb-run -a env -u PYTHONPATH $BL -b --factory-startup --python import_prisma.py -- fbx_legacy /path/to/model.fbx /path/to/out.png
# FBX (new native importer — faster; use if legacy chokes)
xvfb-run -a env -u PYTHONPATH $BL -b --factory-startup --python import_prisma.py -- fbx_native /path/to/model.fbx /path/to/out.png
# OBJ (needs .mtl + textures beside it)
xvfb-run -a env -u PYTHONPATH $BL -b --factory-startup --python import_prisma.py -- obj  /path/to/model.obj  /path/to/out.png
```

`import_prisma.py` in this workdir (a copy of `test_import.py`): it imports one file into a fresh scene, prints an inventory
(objects, mesh/vert counts, materials, armatures, actions, textures) and renders
a 640×360 EEVEE proof image. **One Blender at a time** — the VM has ~6 GB free RAM.

### Round-trip proof (Blender-made fixtures, NOT Prisma exports)

Fixture: `fixtures/` — a red cube + blue sphere (distinct materials), parented under
an empty, plus a 2-bone armature with a 45° keyframed rotation over 24 frames
(`roundtrip.glb` 74,076 B; `roundtrip.fbx` 51,292 B; `roundtrip.obj` 63,689 B +
`roundtrip.mtl` 418 B). Each fixture was exported from Blender, then imported back
into a fresh scene with the exact commands above. All four imports returned
`{'FINISHED'}`. Full inventories (run 2026-11-12, Blender 5.2.4 LTS):

| Import | Objects after import | Meshes / verts | Materials | Armature | Action (animation) | Proof render |
|---|---|---|---|---|---|---|
| GLB — `import_scene.gltf` | TestCube, TestSphere, TestArmature, PrismaTest_Root + stray `Icosphere` (see note) | 3 / 2,050 | Mat_Red, Mat_Blue | ✅ | ✅ `TestArmatureAction` | `proof_glb.png` 100,443 B |
| FBX legacy — `import_scene.fbx` | TestCube, TestSphere, TestArmature, PrismaTest_Root | 2 / 490 | Mat_Red, Mat_Blue | ✅ | ✅ `TestArmature\|TestArmature\|TestArmatureAction` | `proof_fbx_legacy.png` 104,409 B |
| FBX native — `wm.fbx_import` | TestCube, TestSphere, TestArmature, PrismaTest_Root | 2 / 490 | Mat_Red, Mat_Blue | ✅ | ✅ `TestArmature\|TestArmatureAction` | `proof_fbx_native.png` 104,409 B |
| OBJ — `wm.obj_import` | TestCube, TestSphere only | 2 / 490 | Mat_Red, Mat_Blue (via MTL) | ❌ none | ❌ none | `proof_obj.png` 104,362 B |

Proof renders were **looked at, not just generated**: red cube + blue sphere fully
in frame, correct colours, correct positions. (First render pass had bad camera
framing — objects half out of frame — caught by eye and re-rendered with a true
look-at camera. The renders shipped here are the corrected second pass.)

**GLB notes (measured, not guessed):**
- The stray `Icosphere` (42 verts, 80 faces, **no material**, at origin) is
  **importer-generated, not in the file**: parsing `roundtrip.glb`'s JSON chunk
  shows exactly 2 meshes (`Cube`, `Sphere`), 5 nodes, 1 skin, 1 animation — no
  icosphere anywhere. It appears to be the importer's placeholder for the
  armature/skin joint. **Safe to delete after import; it is not part of the model.**
- The sphere's vert count inflates on GLB import (482 → 1,984 verts): the importer
  splits vertices at UV/normal seams. Geometry is intact (dims exactly 2.0,
  location exact, material exact) — the count change is normal glTF behaviour,
  not damage.
- FBX renames the action with `|` namespacing (`TestArmature|TestArmatureAction`
  native, one extra level on legacy). Cosmetic only.
- No textures were embedded in these fixtures (flat colours only), so texture
  survival is **not** proven by this test — it is proven by the format specs and
  Blender docs only. A real Prisma GLB with textures is the remaining texture proof.

### Per-format survival (measured on this build)

- **GLB:** geometry ✅ (exact dims/positions), materials ✅, hierarchy ✅
  (parent empty survived), armature ✅, animation ✅, single file ✅.
  Caveat: stray importer `Icosphere` to delete; vert counts inflate at seams.
- **FBX (both importers):** geometry ✅, materials ✅, hierarchy ✅, armature ✅,
  animation ✅ (action renamed with `|` prefixes). Legacy and native importers
  gave identical geometry/materials on this fixture; native is the 5.x future
  (`wm.fbx_import`), legacy has more options.
- **OBJ:** geometry ✅, materials ✅ (via MTL), hierarchy ❌ (parent empty lost),
  armature ❌, animation ❌. Static props only — as the format dictates.

## 7. What is still UNPROVEN (needs the owner's phone)

1. **A real Prisma 3D export has never been imported here.** The GLB/FBX/OBJ
   paths above are proven for Blender-made files only. Prisma's exporter may
   write subtly different files (scale, axis, material setup, bone naming).
   First real export will settle: does GLB keep the rig + animation? does the
   scale come in at metres? do textures survive embedded?
2. **The exact in-app export menu path** (File → Export → format) is from
   secondary sources, not from Prisma's own docs — Prisma publishes no public
   export manual that I could find. Real can confirm the taps in ~30 seconds.
3. **Whether model export is free or Pro-gated** for each format. User reviews say
   there is a free export option; one video summary says advanced mesh tools and
   lighting are Pro (~₹1,000/year — unverified anecdote). If GLB export turns out
   Pro-gated, OBJ (free, per the May 2026 changelog "Obj exports correctly") is
   the fallback — static only.
4. **`.prisma` → GLB conversion** via the Innerscene viewer is untested (no sample).
5. **iPhone:** Play listing says Android only ("not yet on iphone"). Real is on
   Android, so this does not block him; noted only so nobody promises an iOS path.

## 8. What to ask Real (one message, when the coordinator is ready)

> "Export one thing from Prisma 3D as **GLB** and send the file here. If GLB isn't
> offered, send FBX; if neither, send OBJ + its .mtl. That one file is all I need
> to prove the phone → Blender path end to end."

## 9. Sources

- Google Play — Prisma3D v3.3.7, updated 2026-09-21:
  https://play.google.com/store/apps/details?id=com.prisma3D.prisma3D&gl=US
- Prisma 3D official site (linked from Play listing): https://prisma3d.net/
- Innerscene — free Prisma3D `.prisma` viewer/reader (`.prisma` = ZIP + `.proj`;
  export/share from project list; viewer export menu; textures/animation limits):
  https://www.innerscene.com/tools/prisma3d-viewer
- Meshy — "How to Make 3D Models for Prisma 3D" (GLB import into Prisma3D 3.3.6
  keeps rig+animation; OBJ/STL drop rigging):
  https://www.meshy.ai/tutorials/prisma-3d-models-with-meshy
- Blender Developer docs — 4.5 Pipeline & I/O release notes (new native FBX
  importer `bpy.ops.wm.fbx_import` vs legacy `bpy.ops.import_scene.fbx`):
  https://developer.blender.org/docs/release_notes/4.5/pipeline_assets_io/
- Format survival, general — Tripo3D "How to Export AI 3D Models to Blender":
  https://www.tripo3d.ai/blog/how-to-export-ai-3d-models-to-blender
- Format survival, general — Polycam "OBJ vs FBX vs GLB":
  https://poly.cam/blog/obj-vs-fbx-vs-glb-which-3d-scan-format-should-you-export
- Blender 5.x operator names (community-verified on 5.0.1/5.1.2):
  https://github.com/babylontoolkit/agent/blob/HEAD/references/unity-blender-cli.md
