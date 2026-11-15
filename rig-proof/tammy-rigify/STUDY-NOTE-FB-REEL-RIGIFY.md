# FB Reel + Rigify — Study Note & Rig Report

> ## STATUS: PAUSED (owner order 2026-11-14 ~19:19 CT)
> NO 3D Blender work, NO rigs, NO puppet rigs right now. The Rigify work in this note is DONE as far as it goes and STAGED as-is — nothing further is being built. See `PAUSED.md` in this same directory for what's done, what's next, and how to resume when the owner calls 3D work back. The owner will call when 3D work resumes.

**Owner order:** 2026-11-14 ~17:53 CT — sent https://www.facebook.com/share/r/1K9Bg1Xq7c/ — "use this also and rigify if u can."
**Lane:** `_fb-reel-rigify-20261114` (predecessor b4fea181 + successor resume). **Staged to:** `tools/blender-quality-bar`, NO MERGE. **Base:** COPY of Tammy v3 (`tammy_v5_fix_v3.blend`, sha 3657c80e) — pristine base and v3 original NEVER touched.

---

## 1. What the Reel is

- **Source:** https://www.facebook.com/reel/1115431961229801/ — @rigging.pro, posted 2026-11-03, 14 comments.
- **Caption:** "Check out this upgraded facial rig by @laurens3d, created in Blender. The setup is designed to give animators more control for dialogue shots, with a stronger focus on expressive mouth shapes, facial poses, and cleaner performance." Tags: #Blender3d #FacialRigging #3DAnimation #Juno #Overwatch.
- **Video:** 22.64s, 1080x1920, 30fps, AV1+AAC, 7.96MB — saved in lane workdir (`work/videos/riggingpro-facial-rig.mp4`). Audio is music only + "Thanks for watching!" — no spoken tutorial. Frames every 2s in `work/frames/` + `contact-sheet.jpg`.
- **What it shows (own-eyes):** side-by-side OLD vs NEW facial rig on Juno (Overwatch, purple hair, orange/white suit), same performance beats, label top-left. OLD: sparse green face bones (simple eye loops, brow line, simple mouth rectangle, nose bridge) — stiff, flat grimace, half-lidded eyes. NEW: DENSE green face bones (full lip loops upper+lower with segments, cheek bones, brow segments, lid loops, chin/jaw bones) — eyes wide open (pink irises), big open-mouth yell with tongue visible, shaped lips, wink (one eye shut, other open), asymmetric brows, clean beauty shot with rig hidden at the end.

## 2. What it teaches

1. **Face-bone DENSITY is the upgrade.** Same Rigify-style bone approach, many more face bones, so the face deforms smoothly and expressively instead of in stiff chunks.
2. **Mouth shapes for dialogue.** The new lip loops give clean vowel/consonant shapes (wide O, open yell) — exactly the caption's "expressive mouth shapes, facial poses, cleaner performance."
3. **A comment confirms "she uses Rigify"** — laurens3d's facial rig is built on Rigify. The Reel's rig is the same system we can generate.
4. **The Reel demos the proof method:** same performance, old vs new, labelled — the before/after gate.

## 3. Where it applies to Dream Girl

Tammy's base-fix Step 3 is FACE (V2→V5/V6): "EYES, NOSE, MOUTH not good", "FACE MUST BE BUILT, not wired: jaw/lid controls + shape keys + geometry features (Kumo method)". The Reel's lesson = **dense Rigify face bones is the industry-standard route to exactly this.** Step 2 is HANDS (finger bones + fold/bend) — Rigify's human metarig has fingers. One Rigify generate on a copy of the v3 base serves BOTH.

**Honest limit (recorded before building):** Tammy's face is mostly PAINTED TEXTURE on a single head mesh (brown eyes, blush, flat painted mouth slit) — no mouth cavity, no lid geometry. Rigify face bones deform the MESH; without mouth-cavity/lid geometry, the Reel's wide-O-with-tongue mouth shapes cannot be reached by Rigify alone — that needs the Kumo geometry face build (Step 3) first. Rigify BODY + HANDS is a direct fit; Rigify FACE is a partial fit (brow/lid/jaw deformation of the head mesh) until the face geometry exists. The rig built here is the **control layer the face build plugs into.**

---

## 4. What was rigged

- **Metarig fitted to Tammy's measured landmarks** (face: z_eye 1.4893, z_chin 1.3816, z_crown 1.6099; hands copied from TAMMY_rig finger bones): 159 bones (68 body + 91 face), 0 unmapped. Bug found + fixed: connected-bone tails double-transformed — fixed with a snapshot method.
- **Rigify GENERATE: SUCCESS.** Rig `rig`, **706 bones**, 220 control bones (80 face / 58 hand), 160 DEF groups. Face controls include brow/lid/lip/jaw/cheek/chin/tongue/teeth/nose/forehead; finger controls include masters + segments per finger + thumb, both hands. The Reel's dense face rig now EXISTS on Tammy — same Rigify system laurens3d uses.
- **Skinning:** TAMMY_body parented to the rig with automatic weights (second Armature modifier; the old TAMMY_rig modifier is dead — its object was stripped from the proof scene). The 399-bone TAMMY_rig stays intact in the original v3 blend (NO-RESTART rule — nothing was replaced).
- **Files staged here:** `tammy_rigify_proof.blend` (full proof scene), `tammy_rigify_generated.blend` (rig alone), `tammy_rigify_proof_light.blend` (light render scene: metarig + 220 WGT widgets removed, Subsurf render 0), `renders/` (5 proof stills), scripts in the lane workdir.

## 5. Weight probe (measured, not guessed)

- Finger DEF groups well-weighted: `DEF-f_index.01.L` 222 verts max 0.98; `.02.L` 213 verts max 0.99; `.03.L` 189 verts max 1.00. Jaw: 529 verts max 1.00. Cheek: 938 verts. Lid segment `.001`: 158 verts.
- **Gaps (automatic-weights limit on the low-poly face):** `DEF-lid.T.L`, `DEF-brow.B.L`, `DEF-nose`, `DEF-chin` = 0 verts; `DEF-lip.T`, `DEF-lip.B`, `DEF-teeth.T`, `DEF-jaw_master` = no group. Weights land on the big DEF bones (cheek/jaw) instead of the small ones. Brow/nose/chin/lip-master controls will move little or nothing until weights are painted or the face mesh is densified (Kumo Step 3).
- Body material `TAMMY_skin` DOES carry the painted face textures (marks/nose/mouths/eye_white/iris/eye_line/brows.png) — the grey stills below are a render-engine limit, not a missing texture.

## 6. Proof stills — own-eyes gate

Rendered with BLENDER_WORKBENCH (640x360, STUDIO+MATERIAL), one pose per Blender invocation, from the light blend. **EEVEE is a hard blocker on this VM:** OOM-killed 4 times total (1x full scene, 3x light scene at 1.7–2.6GB available) — EEVEE under llvmpipe cannot render this scene here. Workbench MATERIAL mode shows base color only, so the painted face does not appear in these stills; the deformation itself is what is gated.

| Still | What it proves |
|---|---|
| `rigify_rest_face.png` | Rest baseline — head/face mesh at rest under the Rigify rig. |
| `rigify_pose_face.png` | Face pose (jaw open + blink + brow raise + smile) — mouth/chin visibly move vs rest, but the change is SUBTLE. Blink/brow cannot be judged without the painted features visible. |
| `rigify_pose_fist.png` | Master-only finger curl — fingers bend at the knuckle only; does NOT read as a fist. (Pose lesson, not a rig failure.) |
| `rigify_pose_point.png` | Point pose — index extended, middle/ring/pinky curled, thumb across. **Directly answers the proof-clip failure ("fingers don't fold on the point").** |
| `rigify_pose_fist_full.png` | Segment-curl fist — finger segment controls (.01/.02/.03 per finger) curl the fingers into a real loose fist with visible joints. Thumb reads extended; a tighter fist needs thumb-fold tuning. |

## 7. Gate verdict — PARTIAL PASS

- **Rigify rig: EXISTS and DRIVES the mesh.** Proven by the stills: face pose moves the mouth/chin; finger controls curl and extend individual fingers.
- **Hands: mechanism PROVEN.** Segment controls curl the fingers; the point pose works. This is the control layer base-fix Step 2 (hands) needs.
- **Face: PARTIAL.** Controls move the mesh, but subtly, and the Reel's expressive standard (wide-O with tongue, wink, asymmetric brows) is NOT reached and CANNOT be reached by Rigify alone — no mouth-cavity/lid geometry exists yet. That is the Kumo Step 3 face build. The rig is the control layer that build plugs into.
- **Not claimed:** no EEVEE/textured proof (VM blocker, recorded above); no tight fist yet (thumb-fold tuning owed); no brow/nose/chin/lip-master deformation until weights are painted or the face mesh is densified.

## 8. What I could not do

1. **EEVEE textured proof stills** — OOM-killed 4x on this VM (exit 137). Needs a machine with more RAM, or a GPU render route (Kaggle/Colab), to show the painted face deforming.
2. **The Reel's wide-O mouth with tongue/teeth** — needs mouth-cavity geometry (Kumo Step 3 face build), which is out of this lane's scope.
3. **A tight fist** — thumb-fold tuning owed; the loose fist + point are proven.
