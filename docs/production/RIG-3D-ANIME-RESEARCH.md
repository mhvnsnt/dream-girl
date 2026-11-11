# 3D rig that reads as 2D anime: research and what we used

Written for the Tammy Fudo 3D anime rig (`rig/tammy-3d/`, branch `rig/tammy-3d-anime`). Every
technique below links its source and says where it lives in our build (`tools/rig/build_tammy_rig.py`).
Target look (owner): 3D characters that read 2D, composited over 2D painted background plates
(the BG and comp track lives on `bg/ep01-locations`, `production/comp/`).

## 1. Guilty Gear Xrd: the reference for "3D that is indistinguishable from 2D"
- **Junya C. Motomura, GDC 2015, "GuiltyGearXrd's Art Style: The X Factor Between 2D and 3D"**:
  https://www.ggxrd.com/Motomura_Junya_GuiltyGearXrd.pdf (GDC slides)
  - **Hand-edited vertex normals** on faces and hair, so the light/shadow boundary falls where an
    animator would draw it, not where the geometry says.
    *Ours:* Data Transfer of custom normals from a smooth proxy ellipsoid (`HEAD_PROXY`) onto the
    face, and a ×1.14 proxy for the hair (`DG_face_normals_xrd`, `DG_hair_normals_xrd`).
  - **Vertex-colour shadow threshold offset**: one vertex channel biases the threshold, so some areas
    shadow easily (under the chin, eye sockets) and some never do.
    *Ours:* colour attribute `shade_bias`, added to N·L before the step.
  - **Two-tone cel step with a hard threshold**, plus a "lit / shade" colour pair per material, not
    a darkened lit colour.
    *Ours:* `toon_material(lit, shadow, deep)`, a 2-3 tone constant step. Colours are sampled from
    the V4 sheet (skin-tone lock) in `rig/tammy-3d/tammy_params.json`.
  - **Inverted hull outlines** with a per-vertex thickness, and the inner lines drawn into the texture.
    *Ours:* Solidify (flip normals, material offset) plus a backface-culled outline material; the
    thickness is driven by `CTRL_master["outline_px"]`.
  - **Limited animation**: keys held on twos or threes, no interpolation, and per-frame model and
    camera cheats ("it only has to look right from the camera").
    *Ours:* the proof mp4 renders 12 unique drawings per second and holds each for 2 frames
    (`render_rig_proofs.py`). View-angle shape keys are the per-camera cheat (§6).
- Arc System Works, Xrd ILM and texture breakdown (lit/shade/SSS textures, line texture UVs on a
  grid): https://www.youtube.com/watch?v=234m7y8D3cE
- Also seen: "Guilty Gear Xrd shading in Blender" breakdowns, where normal transfer from a sphere to
  hair and the face gives the same result in Eevee (https://www.youtube.com/watch?v=KmjGbbPARJc).

## 2. SDF / threshold face shadow maps (Genshin / Uma Musume style)
- The face shadow is not from normals at all. A greyscale **threshold map** (an SDF baked from ~8
  hand-painted shadow masks at 0-180° in 22.5° steps) is compared against the light's horizontal
  angle, so the nose and cheek shadow sweep across the face the way a drawing would.
  - yakage_yu, note.com, SDF face shadow in Blender: https://note.com/yakage_yu/n/nec41f90d5313
  - dskjal, shadow threshold map in Blender: https://dskjal.com/blender/shadow-threshold-map-in-blender
  - QuickSDF for Blender 5.1/5.2 (paint masks, bake the threshold map): https://github.com/yeczrtu/QuickSDFBlender
- *Ours, v1:* face mode uses N·L against the rig-owned light (`light_az`, `light_el`) through the
  smoothed proxy normals. That is the Xrd route, and it already gives a clean single shadow shape.
  **The SDF map is the planned v2 step.** It needs 8 masks painted to match the owner's sheets;
  we do not generate them.

## 3. Toon shader in Eevee (Blender 5.2)
- Shader to RGB, then a ColorRamp with Constant interpolation: the classic Blender cel step, Eevee
  only. https://docs.blender.org/manual/en/latest/render/shader_nodes/color/shader_to_rgb.html
- *Ours:* we compute N·L ourselves (`toon_lambert()`: Geometry Normal · a light vector built from
  the rig's `light_az`/`light_el` drivers), step it, and output through Emission with view transform
  **Standard**. Light is then art-directed per shot from the rig, independent of scene lamps.
  That matters for comps over painted plates, which carry their own lighting.
  Shader to RGB stays a valid alternative when a scene lamp should drive it.

## 4. Lines: Grease Pencil Line Art vs inverted hull
- Line Art modifier docs (5.x, GP v3):
  https://docs.blender.org/manual/en/latest/grease_pencil/modifiers/generate/line_art.html
- Studio practice: hull for the silhouette (cheap, follows deformation, per-object thickness), plus
  Line Art or drawn lines for creases and intersections.
- Our law doc (REAL-DRAWINGS-AND-LIKENESS-LAW §6) records that Line Art gave 0 strokes headless on
  Blender 4.5.3. *Ours:* the hull ships in v1. A Line Art pass on 5.2.0 is **not yet tested** (gap).

## 5. Swappable 2D mouths and eyes on a 3D head (the "2D face on 3D" family)
- Wind Waker, Animal Crossing and Gumball style: the face is textures, not geometry. Bones or
  properties drive a **UV offset into a sprite sheet** (mouths) and **slide decals** (pupils, brows).
  - neidio, Wind Waker 2D face rig in Blender (bone drivers to UV): https://neidio.dev/blog/01face-rig
  - 2D face texture grid with UV offset: https://www.youtube.com/watch?v=E96m9Z4iTcc
  - Blender SE, swapping a face texture with a driver: https://blender.stackexchange.com/questions/181389
  - BornCG tutorial #62, UV Warp face rig (sliding eyes with the UV Warp modifier).
- *Ours:*
  - "FaceKit" UV on the head, mapped 1:1 onto the owner's 250×370 rig-kit head crop.
  - Atlases are cut from **the owner's kit pieces only** (`tools/rig/make_face_atlases.py`): eye
    lines, eye whites, iris, brows, mouths, nose with septum ring, plus marks for the cross tattoo,
    face gems and igari blush.
  - One integer each on `CTRL_face`: `mouth`, `eyes`, `brows`.
  - `CTRL_eye_look` slides the pupils; `CTRL_brow` slides the brows.
  - The Rhubarb A-H/X map is stored on the rig (`dg_build`), and `tools/rig/rhubarb_to_keys.py`
    keys it with constant interpolation.
  - Rhubarb Lip Sync: https://github.com/DanielSWolf/rhubarb-lip-sync (A=MBP, B=etc, C=E, D=AI,
    E=O, F=U, G=FV, H=L, X=rest).

## 6. Gumball, 2.5D hair, and per-angle shape keys
- **The Amazing World of Gumball** mixes 2D characters, CG characters and photographed backgrounds.
  CG characters (Maya, later with Flash and After Effects) were rigged with blendshape-heavy autorigs
  and cached.
  - Studio Soi: https://www.studiosoi.de/gumball
  - Mark Feller rigging reel and notes: https://www.mark-feller.com/
  - Production articles in Animation Magazine and Kidscreen describe the mixed 2D/CG-over-photo pipeline.
  - Our measured Gumball FLA standard is in `docs/production/CHARACTER-RIG-STANDARD.md`.
- **Shape keys by camera angle** ("the angle on your mesh"): a driver reads the angle between the
  camera and the head and blends a sculpted silhouette fix, so hair and nose read as the drawn
  silhouette at every angle.
  - https://digitalproduction.com/2025/11/28/shapekeys-the-angle-on-your-mesh/ (CamKeys add-on).
  - Blender Studio "Cowboi": stepped camera, no parallax, shape-key silhouette fixes, linked
    characters. https://studio.blender.org/blog/cowboi/
  - 80.lv, anime ponytail built from ~800 shape keys: the extreme version of the same idea.
- *Ours:*
  - `CTRL_view_aim` (Damped Track to the shot camera) and `MCH_head_fwd`, with a ROTATION_DIFF
    driver feeding `DG_view_profile_bangs` (bangs pull in and keep the anime fringe in profile)
    and `DG_view_profile_nose` (the profile nose reads as a small drawn point).
  - `CTRL_master["view_fix"]` scales them. Set the constraint target to the shot camera after linking.

## 7. Sheet to parts to rigs (the shared step)
Classic cut-out production (Toon Boom Harmony, Adobe Animate, and our Gumball FLA study) builds a
puppet from a turnaround drawn as separate parts. Each part has a pivot at its joint, overlap
padding so rotation never opens a gap, and a peg hierarchy.

We automated the cutting part: `tools/rig/cut_sheet_parts.py`, documented in `rig/parts/README.md`.
The same cut parts then feed three things:

1. **2D cut-out rig** (`tools/rig/build_cutout_rig_2d.py`): image planes on bones at the manifest
   pivots, Harmony/Animate hierarchy.
2. **3D orthographic references** (`tools/rig/ortho_refs.py`):
   - Full front, side and back cutouts on ortho planes, scaled to the rig's height.
   - **Each FR part on its own plane, parented to its 3D bone.**
3. **A measured silhouette check per view** (`tools/rig/make_proof_boards.py`): IoU of the rig's
   ortho silhouette against the sheet cutout, and per-part coverage. This drove real fixes:
   - arm angle
   - arm and hand length
   - fitted sleeves
   - fuller thighs
   - torso depth

## 8. Donor-first decision for Tammy
- Not available on this box or in git history:
  - the Tammy head v6 from the likeness law §6f
  - a VRoid or anime base
  - GNM weights
- So we used: **MPFB 2.0.18** (GPL-3.0 code; CC0 assets, commercial-safe) for the body, skeleton
  (163 bones, default rig), weights and topology. Then we stylised in the build:
  - head ×1.16
  - smoothed, flattened face front with a 35% nose
  - A-pose from the settei
  - macros and targets from the owner sheets
- The face is not generated. It is the owner's kit drawings, mapped as decals.
