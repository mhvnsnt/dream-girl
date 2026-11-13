# Quezada — Blender 3D Rig (S01–S10)

The 3D Blender rig for Quezada Christopher. Built from his real-photo
MediaPipe measurements (S01), through the MPFB base reshape (S02), head
(S03 + S03 revision), dreads (S05), outfit (S06), tattoos/piercings
(S07), toon shading + outline (S08), armature (S09), and pose proofs
(S10). Full build log: `CHECKPOINT.md` (the lane's source of truth).

## The file

`quezada_s09_rig.blend` — the gated rig. Blender 5.2.4 LTS.
Open it and pose `RIG_Quezada`. The rest pose is the S08 look.

## What is in it

- **Body:** MPFB male base reshaped to his measurements (182 cm, shoulder/
  hip 1.331, torso 35.5% of height, legs ~53–55%). 11,862 polys on the
  base cage, Subdiv L1 live.
- **Face:** lids separated into a real almond aperture on the measured
  lid-margin curve; eyeball spheres in sockets (Kumo method); irises
  dark, centred. Eye centres ±0.032 (span 63.2 mm, measured from his
  photo — the old ±0.046 was the outer corner, not the centre).
- **Dreads:** 16 curve strands (8/side, Led method, profile 0.007) +
  HairCap (baked cranium, scaled 3% proud) + 4 metal rings. No curve
  hooks — hooks belong on the mesh, and the dreads are bone-parented to
  the head (rigid follow). Sway/deform is an animation-phase item.
- **Outfit (separate pieces, nothing baked):** black crew-neck tee with
  the occult eye print, short sleeves, strapped cargo pants, platform
  boots. All pieces carry the same proximity skinning as the body.
- **Tattoos/piercings:** full dark neck wrap (4 rings + 7 bars + throat
  eye + triangles, geometry not texture — the texture band read as a
  solid black mass in Workbench), septum hoop, left nostril stud, thin
  branch crack under the LEFT eye, finger symbols on the right hand
  (triangle / bold mark / rectangle — the shapes from his photo, never
  invented letters).
- **Shading:** cel shader (ShaderToRGB + 3-step ColorRamp) + inverted-hull
  Solidify outline (0.008) on the body and outfit. Skin tone measured
  from his real photo (sRGB 158,105,88).
- **Armature (RIG_Quezada, 86 bones):** 76 deform + 10 controls, built
  from the MPFB joint-group centroids on the evaluated mesh. Spine chain
  pelvis → spine-4 → spine-3 → spine-2 → spine-1 → neck → head → head-2;
  clavicle → shoulder → elbow → hand → 5 fingers × 4 segments; pelvis →
  upper-leg → knee → ankle → foot-1 → foot-2. Face controls: eye bones
  (look), CTRL_Brow bones, jaw/mouth/lid bones.
- **IK:** legs only (knee chains, chain 2, pole targets on the natural
  bend direction, pole angles empirically 90°). The arm IK was REMOVED
  in S10 — it deformed the arm ~36 mm at rest and pulled a sleeve/tee
  vert into a spike at the shoulder. The arms are FK; posing uses the
  IK-bake helper in `scripts/s10_poses2.py` (temporary IK → bake the
  solution into FK → delete the IK). The leg IK is clean (1.4 mm).
- **Skinning:** proximity weights (distance to bone segment, falloff
  1/(1+(d/r)²)), computed from the EVALUATED (shape-keyed) vert
  positions — the S09 weights were computed from the base-mesh positions
  and the shape keys offset them, which left the finger bones with no
  weights and the arm weights wrong. Full reweight in S10
  (`scripts/s10_reweight.py`); finger weights in
  `scripts/s10_finger_weights.py`.

## Pose proofs (S10, gated PASS) — `proofs/`

- `s10v2_point_full_raw.png` + `s10v2_point_hand_raw.png` — signature
  point: right arm extended forward, index extended, middle/ring/pinky
  curled, head turned toward the point.
- `s10v2_turn_full_raw.png` — body turned (pelvis-only rotation, so the
  torso turns as a rigid unit and the tee does not twist), head
  counter-turned to camera.
- `s10v2_fight_full_raw.png` — standing guard: hands up near the chin,
  elbows bent, legs staggered, spine leaning forward.
- `s09v4_full_front_raw.png` + `s09v4_head_front_raw.png` — clean rest
  pose. `s09pose2_full_front_raw.png` — IK pose test (arm points, foot
  steps, head turns).

## Known minors / owed

- Small black points remain at the sleeve's outer top edge in the fight/
  turn renders (minor).
- Small crotch gap in the pants (from S08).
- The crouch (pelvis-lowering) is not proven — the pelvis-location axis
  needs verifying in isolation.
- Cel ramp thresholds (0.4/0.7) do not show visible bands under frontal
  lighting. SDF face shadow not implemented. Dread hooks (sway) not
  implemented. Hands are blocky (MPFB base) though the fingers now curl.
  Boots read as chunky black bricks; sleeves as puffy caps. Throat-eye
  iris renders grey in Workbench. Finger symbols subtle. Neck rings lean
  slightly choker-like from dead front.

## Status

Staged, NOT merged — the owner judges first.
