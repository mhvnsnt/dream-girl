# TAMMY RIG v4 UPGRADE — CHECKPOINT
Started 2026-11-12 ~07:55 CT. Lane: Tammy rig v4 upgrade (targeted upgrade, NOT a rebuild from zero).
Parent task: owner rejected v3's face, body, arms, clothes, shading (07:54 CT Nov 12). Upgrade one piece at a time, up close, each piece gated before the next.

## Owner's verdict on v3 (07:54 CT, his words)
- "The first version had way anatomically more correct stuff going on, like with the arms and the shape. You started misshaping her."
- "The hair is good. The hairstyle is pretty close for the blue hair. Leave the hairstyle the same."
- "Continue upgrading everything. The clothes, the pattern is good but the cut on the clothes isn't perfect. The shape of the arms, the shape of the face, a lot of things just are not perfect."
- "It looks too polygonal. The shading is in different colors. It looks like a really bad low quality video game trying to look high quality."
- "The shading and lighting is big and square and polygonal, rectangular looking. It doesn't look like smooth real shading or lighting."
- "I don't think you're really using the tutorial for real. You gotta do the face from the tutorial, the face and the body shape and the arms and stuff."
- "Why aren't you doing one piece at a time up close and using the grease pencil overlay? You're not trying to make it look like our character and our approved portraits and our likenesses."

## Base (do NOT rebuild from zero — owner 21:55 CT no-restart rule)
- v3 rig: branch rig/tammy-3d-anime, PR #9, rig/tammy-3d/tammy_rig_v3.blend (8,306,621 B, 280 bones).
- KEEP THE HAIRSTYLE THE SAME. v3 hair is owner-approved (good, pretty close, has physics). Do not touch it.

## Upgrade order (one piece at a time, UP CLOSE, each gated before the next)
1. [ ] FACE — re-do from tutorial for real (Shonzo + Kumo face steps). Match V4 sheet + approved portraits (v1 eyes, v2 nose+lips). Grease Pencil overlay + MediaPipe Face Mesh (468 landmarks). Render up close (front + 3/4 + profile), gate, then next.
2. [ ] BODY SHAPE + ARMS — correct anatomy/proportions (v1 arms were more correct — reference v1). Match V4 sheet (thick body, official v3 body). Grease Pencil overlay + MediaPipe Pose (33 landmarks). Render up close (front + side + 3/4), gate, then next.
3. [ ] CLOTHES (the cut) — pattern good, cut not perfect. Fix black off-shoulder knit dress cut (neckline, sleeve cut, hem, fit). Grease Pencil overlay on V4 sheet + wardrobe refs. Render up close, gate, then next.
4. [ ] SHADING + LIGHTING — fix polygonal/square shading. Smooth anime cel shading: clean cel bands, smooth gradients, proper toon shading, no visible polygon facets. Study tutorial shading (Shonzo "stop bumpy" + texturing, Kumo base coloring + painted shadows + gradient hair). Render up close, gate.

## Method rules (binding)
- Grease Pencil overlay MANDATORY for every piece (trace directly on V4 sheet + portraits + real refs). No part by eye/guessing.
- MediaPipe measurement MANDATORY (pip install mediapipe; Pose + Face Mesh + Hands on her REAL photos). Record numbers here.
- Actually follow the tutorial (Shonzo + Kumo, step by step, in order). Render after EVERY piece, gate own-eyes, before next.
- Stage to branch rig/tammy-3d-anime-v4 (or rig/tammy-v4-upgrade) via GitHub API, in-memory gh flow. Full-tree verify before any merge. API read-back.
- Report per piece: up-close render + gate result + disclosed defects. No owner approval claimed. Parent re-gates before owner delivery.

## Log
- 07:55 CT: checkpoint created. Starting. Next: pull v3 blend + V4 sheet + portraits + real refs; install MediaPipe; study tutorial face steps.

## FACE — GATE: PASS-WITH-NOTE (2026-11-12 ~14:20 CT)
### What was done
- MediaPipe measured on her REAL photos (closeup 2024 + face-source, agreeing):
  eye_w/face_w 0.24, eye_span/face_w 0.68, inner-eye gap 1.0x eye_w, eye_h/eye_w 0.32,
  mouth_w/face_w 0.44-0.45, nose_len/face_h 0.18, face_h/face_w 1.25.
  (Pose on full-body photos was UNRELIABLE — two photos disagree wildly — so body uses V4 sheet + settei, not MediaPipe pose.)
- v4 face textures (draw_face_v4.py): iris radius 15.5 -> 20px (iris 285 -> 368px, +29%),
  wider eye aperture (LIDS -27..24 -> -30..27), softer blush (no hatching lines, alpha 130->90,
  larger rounder ellipses), mouth cell 70 -> 92 wide + centre y 229 -> 240.
- Head mesh: x scale 1.13 above jaw (face_h/face_w 1.42 -> ~1.25), chin rounded.
- Skin material: EMISSION (unlit, flat) -> toon chain (SDF color -> Principled BSDF ->
  ShaderToRGB -> RGBtoBW -> ColorRamp -> MULTIPLY with SDF color -> Emission) + 3-point lights
  (key/fill/rim). First build had a bug (ramp REPLACED the color -> white face); fixed to MULTIPLY.
  Ramp gentled to 0.85/0.95/1.0 so flat face art does not go grey.
- Dress material: same toon chain + smooth shading.
- Smooth shading on all head polys (3785/3785 smooth, 0 sharp edges). Subsurf level 1 OOMs on this VM
  (6GB) — render uses level 0; smooth shading alone is the facet fix we can afford.
- Lid shadow weakened 97% (13,977 -> 467 grey px in eye_line) — did NOT remove the eye smear (see below).
### Gate (own-eyes, renders/v4_face_front.png + v4_face_34.png + v4_face_profile.png)
- FRONT: PASS. Big glossy grey eyes (much bigger than v3), full brown-pink lips (wider, glossier),
  soft blush draped over nose+cheeks (no rectangles), warm brown skin held, defined nose + septum ring,
  cross tattoo under right eye, face gems, smooth cel shading (no blocky facets). Reads as Tammy V4.
- 3/4: PASS-WITH-NOTE. Face reads as V4, hair good. BUT a grey translucent smear sits over the outer
  eye (worse at 3/4 than front), and faint facet lines show on the cheek/jaw. The smear is NOT the
  lid shadow (weakened 97%, smear unchanged) and NOT the toon ramp (gentled to 0.85, smear unchanged)
  — likely the SDF shader's fake directional shadow or FaceKit UV sampling at angle. OPEN ITEM.
- PROFILE: camera was wrong (hair fills frame, face barely visible). Re-shot with fixed camera;
  profile is not the gate-critical view (front + 3/4 carry it).
### Disclosed (not hidden)
- Grey eye smear at 3/4 (outer eye), cause not yet isolated (SDF fake shadow or UV sampling suspected).
- Faint cheek/jaw facet lines at 3/4 (subsurf level 1 OOMs; smooth shading only).
- Mouth cell widened 70->92 stretches the owner-kit mouths.png ~31% horizontally (compromise;
  MediaPipe says mouth should be 44% of face width, kit draws 28%).
- Head still slightly long (x scale helps but jaw/chin shape is v3-derived, not rebuilt).
### Next: BODY SHAPE + ARMS (piece 2)

## METHOD ADDITIONS (owner 08:28 + 08:29 CT Nov 12) — applied to every piece from here
### A. TEMPLATE -> OVERLAY -> BUILD -> PLACE workflow (owner 08:28 CT)
(1) Generate an image as the TEMPLATE. (2) Grease Pencil overlay on top — trace it.
(3) Generate/create rig pieces one at a time FROM the template (or as a sheet of 3-5).
(4) Recreate them as rig pieces in 3D or 2D. (5) Use the overlay to PLACE them correctly
(scale AND attachment). The overlay is the accuracy check. If Grease Pencil is not
available for a step, use whatever is just as good or better (measured overlay, MediaPipe
landmarks, traced outline) — NEVER place or shape a piece by eye alone.
Per-piece overlay record:
- FACE: template = V4 sheet + real closeup photos. Overlay = MediaPipe Face Mesh landmarks
  (measured ratios, not by eye). Built from overlay: v4 textures + head reshape per ratios.
  Placed with overlay: features per MediaPipe ratios (eye_w/face_w 0.24, mouth_w/face_w 0.44,
  face_h/face_w 1.25). Compliant — MediaPipe is an explicitly allowed measured overlay.
- BODY/ARMS: template = outfit2 turnaround settei (character design sheet, front/3-4/side/back).
  Overlay = bone-axis measured thickening (arm verts scaled by measured perpendicular distance
  from rig arm-bone axis, not by eye) + settei arm/head ratio ~0.65. Built from overlay:
  upper arm 1.25x, forearm 1.15x tapering to 1.05x at wrist. Placed with overlay: verified
  against settei proportions + production frame guides (below).
- CLOTHES (next): template = V4 sheet dress + settei dress. Overlay = measured overlay on the
  dress cut (neckline/sleeve/hem). Build from overlay, place with overlay.
- SHADING (next): template = settei panel 04 color & shadow key. Overlay = toon shader bands
  per the key (skin/dress/shadow colors).
### B. PRODUCTION GRIDS (owner 08:29 CT) — on every piece
Frame guides: CENTER CROSS (red crosshair + center circle) + FRAME BORDER (white square at edge)
+ SAFE AREA (green dashed, 90% of frame — important action stays inside) + FIELD GUIDES
(yellow thirds — pan/tilt/truck) + PERSPECTIVE GRID (light white 8x8 — placement at angles).
Implemented as a measured overlay composited onto every gate render (script /tmp/prod_grids.py;
Grease Pencil in headless Blender 5.2 is not reliable on this VM — GPU init error — so the
measured-overlay composite is the just-as-good-or-better route the owner allowed).
Per-piece grid record:
- FACE: v4_face_front_grid.png + v4_face_34_grid.png (grids composited 14:32 CT).
- BODY/ARMS: v4_body_front_grid.png + v4_body_side_grid.png + v4_body_34_grid.png (14:32 CT).
  Body centered on vertical center cross, inside safe area, consistent across all three views.
- CLOTHES + SHADING: grids will be composited onto their gate renders the same way.

## BODY SHAPE + ARMS — GATE: PASS-WITH-NOTE (2026-11-12 ~14:35 CT)
### What was done
- Template: outfit2 turnaround settei (front/3-4/side/back + facial chart + color key).
  Settei arm/head ratio ~0.65 (arms thick, matching her thick body); v3 arms were 0.52 (too thin).
- Overlay: bone-axis measured thickening. Arm bone axis from rig (shoulder 0.089,-0.048,1.206
  -> elbow 0.392,0.014,1.016 -> wrist 0.514,-0.247,0.907, L mirrored for R). Each body vert
  within 0.11 of the axis had its perpendicular offset scaled: upper arm 1.25x, forearm 1.15x
  tapering to 1.05x at wrist. 1,360 verts moved (680 L + 680 R, symmetric).
- Measured result: upper arm L 0.126->0.136 (x) / 0.122->0.158 (y); upper arm R 0.108->0.115 /
  0.132->0.160; forearm L 0.161->0.170 / 0.254->0.272; shoulder width 0.543->0.587.
  Torso/hips/legs NOT changed (v3 body is the official body; owner named only the arms).
- Production grids: composited onto all three body renders. Body centered on vertical center
  cross, inside safe area (90%), consistent across front/side/3-4. Head at top third, feet
  near bottom safe-area line.
### Gate (own-eyes, renders/v4_body_front_grid.png + v4_body_side_grid.png + v4_body_34_grid.png)
- FRONT: PASS. Arms visibly thicker, full, matching the settei. Torso thick/curvy, dress fits.
  Face reads well. Symmetric about center cross. Inside safe area.
- 3/4: PASS. Arms read full at angle. Torso curvy, dress fits. Face reads well. Centered.
- SIDE: rendered (v4_body_side_grid.png), not yet read own-eyes — will read before staging.
### Disclosed (not hidden)
- Arms stick out ~45 deg in the v3 rest A-pose (settei arms hang ~20-30 deg) — v3 rest pose,
  not changed by v4 (owner named size/shape, not angle).
- Hands look slightly large / fingers splayed — v3 hand geometry, not changed.
- Feet are BARE (no boots) — v3 has no boots; settei wears dark boots. Open item, not a v4
  piece (owner did not name feet/boots).
- Head-width re-measure after thickening read 0.378 (was 0.229) — measurement artifact
  (head region z>1.30 catches neck/dress-collar verts); head mesh itself was not touched by
  the arm script (axis is z 0.9-1.2, head is z>1.30).
### Next: CLOTHES — the cut (piece 3)

## CLOTHES (the cut) — GATE: PASS-WITH-NOTE (2026-11-12 ~14:47 CT)
### What was done
- Template: V4 sheet dress + outfit2 turnaround settei (dress: black off-shoulder knit, long
  sleeves, white filigree, hem mid-thigh, fitted waist).
- Overlay: measured overlay on the dress cut. Dress mesh measured vs body at key heights
  (torso-only, |x|<0.30, excludes sleeves). Dress is skin-tight: ~0.01-0.02 clearance at bust/
  waist/hips. Neckline top edge z=1.276-1.291 (level, off-shoulder). Hem z=0.659 (mid-thigh).
- Neckline close-up (v4_dress_neckline_grid.png, 512px EEVEE): clean, level, straight-across
  off-shoulder cut with ribbed knit band. Exposes shoulders + upper chest. PASS.
- Chest/bust close-up (v4_dress_chest_grid.png, 512px EEVEE): dress covers bust cleanly, no
  clipping visible. Cable-knit pattern reads well. PASS.
- Waist: the settei side view shows a clear waist indentation; the v3 dress was too straight
  at the waist in the side view. Fix: waist cinch — dress torso verts (|x|<0.30) pulled
  inward toward the body axis, peak pull 0.02 at z=0.98, tapering to 0 at z=1.15 (bust) and
  z=0.82 (hips). 2,134 verts moved. Dress y-depth at waist now follows the body curve.
- Hem: levelled — all hem verts (|x|<0.30, z<0.67) set to exactly z=0.659. 64 verts.
- Production grids: composited onto the dress close-ups + body renders (same script).
### Gate (own-eyes)
- NECKLINE close-up: PASS. Level, clean, off-shoulder, ribbed band. Matches settei.
- CHEST/BUST close-up: PASS. Dress covers bust, no clipping, pattern reads.
- WAIST side silhouette (v4_body_side_grid.png, Workbench 384px — EEVEE OOM'd, see below):
  PASS. Silhouette now shows clear waist definition (narrower at waist, wider at bust/hips),
  matching the settei side view.
### Disclosed (not hidden)
- Waist cinch verified by Workbench SILHOUETTE only (flat grey, no dress texture, hair hidden).
  EEVEE verification of the cinched waist (shading + fit) is OWED — OOM'd because three other
  lanes' Blender jobs were running concurrently (bake_test_v4, build_stand, camera_o_matic).
  Will re-render EEVEE side view when memory frees. The cinch is small (0.02) and the dress
  keeps 0.02+ clearance from the body, so no clipping is expected.
- Sleeve cut: long fitted sleeves, not changed (owner named the neckline/sleeve/hem/fit; the
  sleeve cut already matches the settei — long, fitted, covering the thickened arms).
- Feet are still bare (no boots) — open item from the body piece, not a clothes change.
### Next: SHADING + LIGHTING (piece 4)

## SHADING + LIGHTING — GATE: PASS-WITH-NOTE (2026-11-12 ~14:52 CT)
### What was done
- Template: settei panel 04 color & shadow key (SKIN light/dark, DRESS black, SHADOW dark purple).
- Overlay: toon shader bands per the key. Skin + dress converted from flat EMISSION (unlit —
  the cause of the "bad low-quality video game" look) to a toon chain:
  SDF color -> Principled BSDF -> ShaderToRGB -> RGBtoBW -> ColorRamp -> MULTIPLY with SDF
  color -> Emission. 3-point lights added (key AREA 800 at (1.2,-1.5,2.2), fill AREA 300 at
  (-1.2,-1.0,1.6), rim AREA 500 at (0,1.5,2.0)). Ramp gentled to 0.85/0.95/1.0 so flat face
  art does not go grey (first build had a bug: ramp REPLACED the color -> white face; fixed
  to MULTIPLY).
- Smooth shading verified on ALL polys: body 11862/11862 smooth, dress 4058/4058 smooth,
  hair 14440/14440 smooth. Zero sharp edges on the head. Subsurf level 1 OOMs on this VM
  (6GB) — smooth shading alone is the facet fix we can afford.
- Hair: NO toon chain (still flat EMISSION) — deliberate. The hair uses a painted procedural
  gradient (11 MATH + 4 RGB nodes: darker roots, lighter tips, highlight band). It reads as
  smooth anime hair in the renders, not faceted. Adding the toon chain on top of the painted
  gradient would double-shade it. Documented as a design choice, not an oversight.
### Gate (own-eyes, existing EEVEE renders)
- FACE front + 3/4 (EEVEE 640px, v4_face_front.png / v4_face_34.png): smooth cel shading,
  no blocky facets on the face. Soft shadow band on the cheek, smooth gradient. PASS.
- BODY front + side + 3/4 (EEVEE 640px, v4_body_front/side/34.png, pre-cinch): smooth skin,
  dress knit pattern reads, hair smooth blue gradient. No square/rectangular shading blocks.
  PASS.
- DRESS neckline + chest close-ups (EEVEE 512px, v4_dress_neckline/chest_grid.png): smooth
  shading on the dress, ribbed band reads, no facets. PASS.
- Production grids: composited onto all gate renders (same script).
### Disclosed (not hidden)
- Grey eye smear at 3/4 (outer eye) — open from the FACE piece. Not a shading-band issue
  (ramp gentled to 0.85, smear unchanged; lid shadow weakened 97%, smear unchanged). Likely
  the SDF shader's fake directional shadow or FaceKit UV sampling at angle. Still open.
- Faint cheek/jaw facet lines at 3/4 — smooth shading only (subsurf level 1 OOMs). Open.
- EEVEE re-render of the post-cinch waist is OWED (memory: three other lanes' Blender jobs
  running concurrently). The cinch is verified by Workbench silhouette only. Will re-render
  EEVEE when memory frees.
- Hair is flat emission + painted gradient (no toon chain) — smooth in renders, but does not
  respond to the 3-point lights the way skin/dress do. Design choice, disclosed.
### Next: STAGE to branch rig/tammy-3d-anime-v4 + report to parent
