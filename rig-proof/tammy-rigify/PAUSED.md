# PAUSED — FB Reel + Rigify lane

**Owner order 2026-11-14 ~19:19 CT: NO 3D Blender work, NO rigs, NO puppet rigs right now.**
This lane is STOPPED as-is. Nothing in this directory is being built further until the owner calls 3D work back.

## What's done (staged here, NO MERGE)

- **Reel watched + studied** (`STUDY-NOTE-FB-REEL-RIGIFY.md` §1–3): @rigging.pro / @laurens3d facial rig, Juno, old vs new. Lesson: dense Rigify face bones = the industry-standard route to Tammy's Step 3 face work.
- **Metarig fitted to Tammy's landmarks** (159 bones, 68 body + 91 face, 0 unmapped) — `tammy_rigify_fitted.blend` is in the lane workdir, not staged (intermediate).
- **Rigify GENERATE: SUCCESS** — rig `rig`, 706 bones, 220 control bones (80 face / 58 hand), 160 DEF groups — `tammy_rigify_generated.blend`.
- **Skinned** TAMMY_body to the rig with automatic weights (second Armature modifier; old TAMMY_rig modifier dead) — `tammy_rigify_proof.blend`.
- **Light render scene** (metarig + 220 WGT widgets removed, Subsurf render 0) — `tammy_rigify_proof_light.blend`.
- **Proof stills own-eyes gated** (`renders/`, 5 PNGs): rest face, posed face, master-only fist, point, full-curl fist. Gate: PARTIAL PASS — hands mechanism PROVEN (segment curl + point pose work); face PARTIAL (controls move the mesh subtly; the Reel's wide-O/wink standard needs mouth-cavity/lid geometry from the Kumo Step 3 face build, which is out of this lane's scope).
- **Pristine base + v3 blend NEVER touched** — all work is on copies in the lane workdir (`~/workspace/_fb-reel-rigify-20261114/`).

## What's next (when the owner calls 3D work back)

1. **EEVEE textured proof stills** — OOM-killed 4x on this VM (exit 137, 1.7–2.6GB avail). Needs a machine with more RAM or a GPU render route (Kaggle/Colab) to show the painted face deforming. Workbench stills are grey (base color only) — the texture exists on the mesh, it just can't be seen here.
2. **Tighter fist** — thumb-fold tuning (thumb reads extended in the full-curl still).
3. **Face weights** — brow/nose/chin/lip-master DEF groups have 0 verts (auto-weights limit on the low-poly face); paint weights or densify the face mesh in the Kumo Step 3 build.
4. **Kumo Step 3 face build** — mouth cavity + lid geometry, so the Rigify face controls can reach the Reel's wide-O/wink/asymmetric-brow shapes. This rig is the control layer that build plugs into.

## How to resume

- Workdir: `~/workspace/_fb-reel-rigify-20261114/` — read `CHECKPOINT.md` fully first (it is the resume point; every step is logged there).
- Branch: `tools/blender-quality-bar` (NO MERGE). This directory: `rig-proof/tammy-rigify/`.
- Resume point: everything above is staged. Do NOT redo the metarig fit, the generate, or the skinning — they are verified. Start at "What's next" item 1.
- RAM rule: check `free -m` before ANY Blender launch; one pose per invocation; Workbench only on this VM (EEVEE OOMs); never fight another lane for RAM; never kill in-progress work.
