# CUT 001R v4 — CHECKPOINT
Lane: CUT 001R v4 (Dream Girl EP1, Tammy's 4s turn/blink scene). REBUILD from the real Tammy rig v3.
Owner REJECTED v3 outright (07:33 CT Nov 12): "Is this in Blender? Is this 3D? This looks like our 2D character sheet pieces." + "Do you not understand human anatomy and proportion? Why are you still making the little arm a little small and placing the face not correctly?"

## WHY v3 FAILED (the failure mode, named so it is never repeated)
v3 took flat 2D character-sheet pieces (cropped images) and mapped them 1:1 onto planes in Blender (build_v3b.py), posed by hand with a 19-bone puppet armature. The pieces are STATIC IMAGES — they have no skeleton. Rotating/translating a plane moves a rigid card; a real limb deforms at joints. A flat image cannot do that.
- The pieces' proportions are whatever the DRAWING shows. The sheet's arm was drawn smaller than the rig's measured arm (0.63 units). The piece was scaled to its content bbox, never calibrated against any bone length. So the arm reads small.
- The head/neck junction seam: the head piece and neck piece are separate flat images overlapping in 3D. They share no skeleton, so they cannot connect cleanly. The face "sits wrong" because the face is baked into the head-piece image and the head piece was positioned BY HAND, not by the head bone.
- FIX: pose the rig's bones. The rig's skeleton ENFORCES the proportions (bone lengths are fixed). IK controls place the hands. The head bone places the face. No hand-scaling, no piece positioning.

## RESEARCH 1 — How the Tammy rig v3 is posed/rendered (inspected 2026-11-12, inspect_rig.py + inspect_arms.py)
- Blend: ~/workspace/_tammy-rig-v3-20261111/tammy_rig_v3.blend (8,306,621 B, 399 pose bones, on PR #9 branch rig/tammy-3d-anime). DO NOT modify the original — v4 saves its own cut001r_v4.blend.
- Armature object: TAMMY_rig. Pose bones P = RIG.pose.bones.
- Head turn: P["head"] gets 60% of yaw, P["neck02"] gets 40% (rotation_euler XYZ). Proof max yaw 35 deg. Positive Z rotation turns her face toward her right (-X, viewer's left).
- Blink: P["CTRL_face"]["eyes"] — 0=OPEN, 1=HALF, 2=CLOSED, 3=HAPPY, 4=SURPRISED, 5=WINK. Keyframed on twos.
- Mouth: P["CTRL_face"]["mouth"] — 0=CLOSED, 1=A, 2=E, 3=I, 4=O, 5=U, 6=SMILE.
- ARMS ARE IK-DRIVEN: lowerarm02.L/R has an IK constraint targeting IK_hand.L/R. wrist.L/R has Copy Rotation targeting IK_hand.L/R. Pose by moving IK_hand (position + rotation) + POLE_elbow (elbow direction). DO NOT rotate the FK arm bones directly.
- LEGS ARE IK-DRIVEN: lowerleg02.L/R IK targeting IK_foot.L/R. Feet stay planted (IK_foot at rest).
- Hair: Wiggle 2 spring chains (23 chains: HAIR_front_13-18 + HAIR_back_19-35). Bake per-frame: sim runs on frame change, record bone transforms, key them, mute wiggle. Loader: repo/tools/rig/v2/hair_chains.py load_wiggle() + setup_wiggle(); Wiggle 2 at repo/third_party/blender-wiggle-2/wiggle_2.py. Proof's bake_hair() in v3scripts/render_v3_proofs.py is the pattern.
- Render: BLENDER_EEVEE, view_transform Standard, 8 TAA samples, ORTHO camera. The blend has NO camera and NO world — the scene script creates them.
- Visible meshes: TAMMY_body (11,845 verts, ARMATURE+SUBSURF), TAMMY_dress (4,170 verts, ARMATURE+SHRINKWRAP), TAMMY_hair (14,515 verts), TAMMY_choker_heart, TAMMY_chokers_black/metal, TAMMY_chest_cross_tattoos, TAMMY_nails_coffin, TAMMY_rings_silver, TAMMY_earrings_V4_right. REF_* meshes are hidden (hide_render=True). WGT_* are rig widgets — hide in render.
- Proof reference: rig/tammy-3d/proofs-v3/test_headturn_blink_mouths_24fps_1280x720.mp4 (96f, head turn + blink + mouths, on twos, hair baked on ones). Turnaround: proofs-v3/turnaround_8.jpg.

## RESEARCH 2 — Anime proportion standard (measured from the rig, not re-derived)
- Total height 1.61 units (z_crown 1.610, feet z~0). Head height 0.228 → 7.06 heads tall. Standard anime heroine proportion. USE IT, don't re-derive it.
- Arm shoulder->wrist 0.63-0.65 (upper arm 0.363, forearm 0.308). Leg hip->foot 0.694. Torso pelvis->neck ~0.56.
- Rest pose: arms hang at sides, slightly out (A-pose-ish). Hands at x=+/-0.51, z~0.90. Head bone head (0,-0.117,1.427) tail (0,-0.081,1.608).
- The character faces -Y (front = -Y; REF_FR at y=-0.3, REF_BK at y=+0.45). Camera sits at -Y looking toward +Y. In the camera view: viewer's LEFT = her RIGHT (-X). Viewer's RIGHT = her LEFT (+X).

## RESEARCH 3 — v3's failure mode (see "WHY v3 FAILED" above)
Flat 2D pieces have no skeletal structure. Their proportions are whatever the drawing shows. Hand-positioning cannot reproduce the rig's measured anatomy. Only posing the rig's bones produces correct proportions.

## V4 PLAN
- Open tammy_rig_v3.blend, save as cut001r_v4.blend in this workdir. Build the scene in the same file.
- Camera: ORTHO, 940x2282, sensor_fit HORIZONTAL, ortho_scale 0.94, at (0,-5,1.141) (v3's framing — fits the 1.61 figure + headroom + floor). EEVEE, Standard, 8 TAA samples. Pink world background.
- Pose (IK controls):
  - LEFT hand (her left, +X, frame RIGHT): raised to hold the tablet at chest height, in front of her body. IK_hand.L ~ (0.35,-0.35,1.15). Tablet parented to the hand (Child Of constraint on wrist.L / IK_hand.L). Tablet moderate size/angle, stays INSIDE the frame (v3's tablet reached the frame edge — do not repeat).
  - RIGHT hand (her right, -X, frame LEFT): hangs at her side near the hip, slightly out. IK_hand.R ~ (-0.30,-0.15,0.85). FULL SIZE — the rig's arm IS full size (0.63); leaving it at rest gives a correct arm. Do not shrink it.
  - Head: yaw from -12 deg (f1, turned to her left) to 0 deg (f64, facing camera), hold to f96. Head 60% / neck02 40%. Subtle head tilt for life.
  - Blink: eyes HALF f84, CLOSED f86-88, HALF f90, OPEN f92. Mouth CLOSED throughout.
  - Weight shift: root/pelvis slight X shift + spine slight rotation, peak f36, back by f64. Subtle breathing sway (spine01 +/-1 deg).
  - Hair: bake Wiggle 2 over f1-96 so the hair lags the head turn naturally.
- Room (all 3D primitives, flat cel colors, NOT pasted 2D pieces):
  - Floor plane z=0 (light wood/pink). Rug: pink disc under her feet (r~0.6).
  - Back wall plane at y=+0.6 (pink).
  - Window: frame-left (her right, -X), z~1.3-1.5. Frame + blue panes + sun + clouds. CLEAR of her head.
  - Poster: frame-right (her left, +X), z~1.3-1.5. White board + red apple + leaf. Large + visible.
  - Plant: bottom-left (her right, -X), on the floor. Terracotta pot + green leaves.
  - Floor papers: bottom-right (her left, +X), on the floor. White sheet + pen.
  - String lights across the top of the wall (small glowing spheres on a curve).
- Tablet: thin dark box (~0.28 x 0.02 x 0.38) + white screen plane. Grease Pencil doodle on the screen (simple chibi face) if it works cleanly, else plain white screen.
- Render: on TWOS (48 unique frames, f1,3,5,...,95), 940x2282, EEVEE. Assemble with ffmpeg -framerate 12 -r 24 (each drawing held 2 frames), crf 18. 96f / 4.000s.
- Gate own-eyes: full-frame + zoomed. Check EVERY item: left arm FULL SIZE + connected, face placement (head/neck junction clean, face correctly placed), tablet in hand (not torso-wide, not floating, not at frame edge), boots ~head width on rug, poster large + visible, window clear of head, legs proportional, head correct size, plant real, floor papers full-size. Compare against v2 rejection list AND owner's v3 rejection (small arm, face placement). Do NOT pass if any is wrong.
- Stage to branch cuts/cut001r-v4 via GitHub API (in-memory gh flow; TMPDIR=~/workspace/_tmp-big; /tmp is 512MB tmpfs). Full-tree verify before any merge. API read-back (mp4 size+SHA, tree count). No PR opened (branch only, per task).

## METHOD RULES (owner-set, binding)
- NO 2D pieces on planes. NO flat cutouts. NO PIL grafts. NO Horde. NO interpolation/RIFE. NO video-gen.
- The rig's OWN proportions — do not re-derive them, do not scale pieces by hand.
- Blender: extracted Blender 5.2 in the v3 workdir (blender-5.2.4-linux-x64/). Headless via xvfb-run -a env -u PYTHONPATH.
- Report to the parent: mp4 path/size/sha256/duration + branch + commit + tree count + gate frames + disclosed defects. Do NOT claim owner approval. Do NOT claim it is fixed — the parent re-gates full-frame own-eyes before owner delivery.

## STATUS
- [x] Research done (rig inspected, proportions measured, failure mode named, checkpoint written).
- [ ] Build scene script (build_v4.py) — rig + pose + room + tablet + camera + lights.
- [ ] Test render f1 + f64 — check pose/framing/arm size/face placement BEFORE the full render.
- [ ] Bake hair (Wiggle 2, f1-96).
- [ ] Full render on twos (48 frames) + ffmpeg assembly.
- [ ] Own-eyes gate (full-frame + zoomed).
- [ ] Stage to branch cuts/cut001r-v4 + API read-back + report.

## MEDIAPIPE MEASUREMENT (2026-11-12 ~07:50 CT) — computed, not guessed
Tool: MediaPipe 1.2.3 (Google, Apache 2.0, free) in mp-venv/ (pip install mediapipe).
Legacy `mp.solutions` was REMOVED in 1.2.3 — used the Tasks API (vision.PoseLandmarker /
FaceLandmarker / HandLandmarker) with .task models in mp-models/ (pose_landmarker_lite.task
5.8MB, face_landmarker.task 3.8MB, hand_landmarker.task 7.8MB, downloaded from
storage.googleapis.com/mediapipe-models). NOTE: the Tasks API needs libEGL.so.1 — it is NOT
in the system path; it exists vendored at ~/workspace/vendor/egl/usr/lib/x86_64-linux-gnu/.
Run with LD_LIBRARY_PATH=~/workspace/vendor/egl/usr/lib/x86_64-linux-gnu:$LD_LIBRARY_PATH.
Script: measure_mediapipe.py. Output: measurements.json.
Photos (Tammy's REAL photos, ~/workspace/mguide/docs/cast-refs/):
- tammy-fudo-blue-2.png (mirror selfie, head->thighs, R arm hanging, L arm raised w/ phone;
  Facebook chrome cropped: img[210:h-130]). POSE DETECTED. FACE DETECTED (via face run).
  HANDS: 1 hand detected (Left, holding phone).
- tammy-fudo-lead-1.jpg (head->thighs, arms crossed, face front). POSE DETECTED. FACE DETECTED.
  HANDS: NONE (arms crossed, hands occluded — recorded, not guessed).
- tammy-fudo-ref-blue-closeup.jpg (face closeup). FACE DETECTED.
- tammy-fudo-black-closeup-2024.png (face closeup). FACE DETECTED.

### POSE numbers (pixels, blue-2 = the reliable one, 921x1708 cropped)
- R arm (hanging at side, in image plane, MOST RELIABLE): upper 349.8, forearm 326.0,
  total 675.8, upper/forearm ratio 1.073.
- L arm (raised holding phone, foreshortened): upper 347.6, forearm 248.1, total 595.7,
  ratio 1.401 (forearm foreshortened — angled toward camera).
- Shoulder width 382.9, hip width 229.8, torso L 568.1 / R 530.2.
- Leg L thigh 413.0 / shin 237.5; leg R thigh 335.9 / shin 212.0 (foreshortened, mirror angle).
- Eye-to-eye 76.5, shoulder-mid-to-nose 209.0.
- lead-1 arm ratios UNRELIABLE (arms crossed: L ratio 4.014, R 1.488 — forearms occluded).
  Do NOT use lead-1 for arm length.
### RIG CROSS-CHECK (pose)
- Rig arm: upper 0.363, forearm 0.308, ratio 1.179. Photo R arm ratio 1.073.
  Rig is within ~10% of the in-plane photo measurement (photo has perspective noise).
  CONCLUSION: the rig's arm is NOT small. It matches the computed measurement.
  The v3 arm piece was small; the rig's arm is correct.
### FACE numbers (pixels)
- blue-closeup (most front-facing, most reliable): face H 496.8, W 367.8, H/W 1.351,
  eye-to-eye 256.6, nose len 222.0, nose-tip-to-chin 223.4, mouth width 156.7,
  eye line at 0.293 of face height, nose tip 0.408, mouth 0.622.
- black-closeup: H/W 1.257, eye line 0.158, nose tip 0.132, mouth 0.28.
  (Fractions differ — face tilted, hair covers forehead, landmark 10 sits at the hairline.
  NOT used for fractions; H/W is the reliable number.)
- lead-1: H/W 1.223, eye line 0.34, nose tip 0.61, mouth 0.751.
- CONCLUSION: face is a long oval, H/W 1.22-1.35 across all three photos. The rig's face
  (built from the V4 sheet, which was built from these photos) is consistent.
### HANDS numbers (pixels, blue-2)
- Left hand (holding phone): wrist->middle tip 91.4, wrist->index tip 99.6, palm width 101.1.
  (Fingers curled around phone — length foreshortened; palm width is the reliable number.)
- lead-1: NO hands detected (occluded). Recorded.
### V4 SHEET Panel 1 — MediaPipe Pose DETECTED the drawn figure (33 landmarks, presence 0.95-1.0)
- Panel 1 (620x1030): L_shoulder (421.7,446.4), R_shoulder (186.4,430.8),
  L_elbow (432.4,619.3), R_elbow (75.9,651.6), L_wrist (313.3,497.2), R_wrist (47.7,884.4),
  L_hip (363.6,800.5), R_hip (215.0,788.8), nose (296.7,284.9),
  L_eye (342.1,259.4), R_eye (273.8,250.3).
- Face Mesh on the sheet: NONE (anime face not detected — expected; use GP overlay for the
  sheet's face, MediaPipe for the real photos' face, per the brief).
- COMPUTED from Panel 1 landmarks:
  - L arm (raised, holding tablet): upper 173.2px, forearm 170.6px, ratio 1.015.
    (Foreshortened — elbow lower than wrist, arm folded to hold the tablet.)
  - R arm (hanging, in-plane): upper 246.9px, forearm 234.5px, ratio 1.053.
  - Shoulder width 235.8px, hip width 149.1px, torso L 358.8px / R 359.1px.
  - Eye-to-eye 68.9px. Nose-to-eye-line 32.1px.
  - Shoulder/torso ratio 0.657 (panel) vs rig joint-to-joint 0.468 — NOT directly comparable
    (panel measures outer-shoulder width; rig measures joint-to-joint; the deltoid extends
    beyond the joint). Not a discrepancy, a measurement-definition difference. Recorded.
- CROSS-CHECK (overlay vs MediaPipe): Panel 1 arm ratios (L 1.015, R 1.053) and real-photo
  arm ratios (R 1.073) and rig ratio (1.179) ALL agree within ~10%. The proportions agree
  across the real photos, the drawn sheet, and the rig. The overlay (traced from Panel 1's
  computed landmarks) and the MediaPipe numbers (from real photos) are consistent.
- The Panel 1 landmarks CONFIRM the pose: LEFT hand raised (wrist y=497, above elbow y=619),
  RIGHT arm hanging (wrist y=884, below elbow y=652). Tablet is at the LEFT wrist.

## GREASE PENCIL OVERLAY (owner 2026-11-11 18:21 CT law + 07:37 CT correction — MANDATORY)
- References traced: V4 sheet Panel 1 (main full body, the CUT 001R pose) + Panel 2 (room)
  + Panel 3 (head study) + Tammy's real photos (MediaPipe-measured, above).
- The overlay is built in Blender as Grease Pencil layers, traced DIRECTLY on the Panel 1
  reference (loaded as a reference image plane, aligned to the rig). Stroke points come from
  the COMPUTED Panel 1 MediaPipe landmarks (shoulders/elbows/wrists/hips/nose/eyes, listed
  above) — not from memory, not from bbox, not from guessing.
- Layers: body_outline, arm_L_tablet (raised), arm_R_hanging, face, head, tablet, boots, legs, dress, room.
- EVERY part is posed/placed to match the overlay exactly. Before the final render, the rig
  is compared against the overlay and any mismatch is fixed to the overlay. If the overlay
  reveals a proportion error, it is fixed to the overlay — not shipped.
- The overlay is rendered WITH the test frame (visible) for the own-eyes check, then hidden
  for the final render.

## SUCCESSOR LANE (2026-11-12 ~08:00 CT) — resumed from V4 PLAN, previous lane interrupted 07:55 CT
- Read the full checkpoint + research. Previous lane's work stands: rig inspected, MediaPipe measurements done, GP test scripts written, V4 PLAN written.
- RIG v4 UPGRADE LANE (fe73d7bc, ~/workspace/_tammy-rig-v4-20261111/): checked 08:00 CT — checkpoint only, NO upgraded rig file yet (only tammy_rig_v3.blend copy + CHECKPOINT.md). Strategy per task: build scene + animation NOW on v3 rig as placeholder (composition/timing), swap in the v4 rig for the FINAL RENDER when it delivers. Scene/turn/blink/room/tablet/boots work stays; only the character model swaps.
- HAND POSITION REVISION (from Panel 1 image, own-eyes + MediaPipe landmarks, torso scale 0.000982 world/px):
  - Panel 1 shows the tablet OUT to her left (frame right) at chest height, hand gripping its left edge — NOT at chest center. Tablet center maps to world (0.21, -0.30, 1.19). Hand at ~(0.10-0.13, -0.35, 1.10-1.12).
  - REVISED: IK_hand.L target (0.13, -0.35, 1.12) [plan said (0.35,-0.35,1.15) — too far out; that was v3's error repeated]. Tablet center (0.22, -0.38, 1.19), 0.28w x 0.38h, tilt -15 deg, fully inside frame.
  - MediaPipe L_wrist landmark (313.3,497.2) maps to (0.009, -0.30, 1.24) — SUSPECT (hand occluded by tablet in the drawing). Do NOT use it for the hand; use the image-derived tablet-edge position. Noted here.
  - RIGHT hand: R_wrist maps to (-0.25, -0.30, 0.86). Plan said (-0.30,-0.15,0.85). Using IK_hand.R = (-0.28, -0.18, 0.86) (close to plan; y from the body side plane, not the 2D projection).
  - GP overlay anchor mapping: shoulder-mid panel (304.05, 438.6) -> rig shoulder-mid (0, 1.3); scale 0.000982 world/px from shoulder-hip (panel 356.4px <-> rig 0.35). Overlay strokes at y=-0.30 (in front of character, camera side).
  - No "pelvis"/"hips" bones exist in the rig (MISSING). Weight shift uses spine01/spine02 lean on the computed roll axis (local axis most aligned with world Y). Root bone exists (child of CTRL_master) — do NOT move it (would slide the feet).
  - IK confirmed: lowerarm02.L/R -> IK_hand.L/R; lowerleg02.L/R -> IK_foot.L/R. All IK controls parented to CTRL_master. Pose-bone location is in bone-local space — the build script converts world targets via the rest matrix.
  - WGT_* widgets have hide_render=False in the rig blend — the build script hides them (plus REF_*, collider, censor meshes).
  - Camera: ORTHO 940x2282, sensor_fit HORIZONTAL, ortho_scale 0.94, at (0,-5,1.141), rot (pi/2,0,0). World x range +/-0.47, z range 0..2.282. EEVEE, Standard, 8 TAA.
  - Hair bake: pre-roll f-24 (yaw 0) -> f1 (yaw -12) so the Wiggle sim settles into the turned pose; bake f-24..96, render f1..96 on twos.

## PRODUCTION GRIDS (owner 08:29 CT Nov 12 — METHOD ADDITION, binding)
Owner: use anime production frame guides for the CUT 001R v4 scene. V1/V2 choppiness was acceptable for the sketchbook feel — V3/V4 is NOT. At V3/V4 the motion must be smooth and the placements exact.
- Frame guides implemented in build_v4.py as a Grease Pencil object GP_GUIDES (50 strokes, 7 layers), rendered thin (line_width 2, point radius 0.5) on the test frames, HIDDEN for the final render (final render script sets GP_GUIDES.hide_render=True).
- Camera: ORTHO 0.94, 940x2282 (aspect 2.4277), sensor_fit HORIZONTAL. Frame half-width 0.47, half-height 1.141.
- CENTER CROSS (red): crosshair at the frame centre (0, 1.02). Tammy's vertical axis (X=0) must sit on the vertical hair; her figure centre on the cross. 2 strokes.
- FRAME BORDER (white): the square around the edge — X [-0.47, 0.47], Z [-0.121, 2.161]. Nothing important cut by it; the tablet fully inside it. 1 stroke (closed rect).
- SAFE AREA (green): action-safe, 5% inset — X [-0.423, 0.423], Z [-0.007, 2.047]. ALL important action (face, hands, tablet, feet) must stay inside it. 1 stroke.
- TITLE SAFE (yellow): 10% inset — X [-0.376, 0.376], Z [0.107, 1.933]. Titles/captions zone. 1 stroke.
- FIELD GUIDES (cyan): camera is STATIC (no pan/tilt/truck), so these mark the key levels the figure must hold through the turn: head level Z=1.50, tablet level Z=1.19, waist level Z=0.95 (horizontal lines across the frame), and the figure's shoulder width lines X=+-0.25 (vertical). If the head/tablet drift off their level lines between f1 and f64, the framing is wrong. 5 strokes.
- PERSPECTIVE GRIDS (grey): floor grid (z=0.002, 0.1 step, X -0.47..0.47 x Y -0.4..0.6) + wall grid (y=0.59, X step 0.1, Z step 0.2, Z 0..2.161). For placing room things at consistent angles: rug/plant/papers on the floor grid, window/poster/lights on the wall grid. 20 + 20 strokes.
- CAMERA FIX FROM THE GRID CHECK: camera Z was 1.141, so the frame bottom was Z=0.000 = exactly the floor — her feet sat ON the bottom edge, outside the 5% safe area. Moved to Z=1.02: frame Z [-0.121, 2.161]; feet (Z=0) sit 0.121 above the bottom edge, inside the safe area (safe bottom -0.007). String lights (Z~2.05) stay in frame (0.11 below the top). Build prints: "GUIDES: frame X[-0.470, 0.470] Z[-0.121, 2.161] centre Z=1.020 | safe X[-0.423, 0.423] Z[-0.007, 2.047]".

## V3 PLACEHOLDER BAKE + F1 TEST RENDER (own-eyes, 14:34 CT Nov 12)
- Bake on the v3 rig: 280 hair bones, f1-96, max bone rotation 149.3 deg (worst HAIR_front_18_08@f10:149, HAIR_front_18_07@f32:121, HAIR_front_18_03@f33:97). Same ballpark as the v3 proof's 144.5 deg (front locks whip on the turn — transient, disclosed). Saved to cut001r_v4.blend (backed up as cut001r_v4_rig3_baked.blend, 10,235,363 B).
- bake_test_v4.py FAILED at the contact sheet: system PIL broken (ImportError: cannot import name '_imaging'). Fixed: bake script now bakes + saves only (no PIL); renders done separately by render_test_v4.py (no PIL). render_test_v4.py gained --hide-overlay (face check) and --hide-guides (final render) flags.
- Test render f1 (test_v3_f001.png, 1,243,481 B) rendered OK. f64 was OOM-KILLED (rig v4 lane rendering the dress at the same time; VM 6GB). Re-render f64 alone when memory is freer.
- F1 OWN-EYES FINDINGS (v3 rig, no grids, old camera Z=1.141, old light-pink wall):
  - GOOD: Tammy centred, full body head-to-feet; head turn reads (slight 3/4); tablet in left hand at chest height, inside frame; poster (red apple) large + visible top-right, clear of head; window (blue panes + sun + clouds) top-left, clear of head; right hand at hip with rings; choker + heart pendant; black knit dress + blue hair read as Tammy.
  - DEFECTS FIXED in build_v4.py after this read:
    (1) GP OVERLAY TOO THICK — rendered as thick opaque bars over the face (eyes/nose/mouth covered, face gate impossible). Cause: line_width 4 + a material stroke_width=4. Fix: line_width 2, point radius 0.5, material stroke_width REMOVED. If still thick, render the face check with --hide-overlay.
    (2) BACKGROUND READ WHITE, NOT PINK — wall (0.96,0.87,0.89) + world (0.96,0.82,0.84) washed out under the sun. Fix: wall + world + floor strengthened to clear pink (wall/world 0.98,0.68,0.74; floor 0.95,0.72,0.76; rug 0.95,0.62,0.70). The diary/pink language must read.
    (3) FEET ON THE BOTTOM EDGE — frame bottom Z=0.000 = the floor. Fix: camera Z 1.141 -> 1.02 (see PRODUCTION GRIDS above).
    (4) FLOOR PAPERS NEARLY INVISIBLE — flat on the floor, edge-on to a horizontal ORTHO camera. Fix: sheet tilted up 70 deg about X (centre z=0.14, bottom edge on the floor), pen laid on the sheet's front face.
    (5) PLANT READ AS ONE GREEN CONE — 5 leaf cones merged. Fix: 6 cones, spread wider (+-0.07), varied heights/depths (0.26-0.38).
  - OPEN (not yet fixed, needs a call): BOOTS — the rig is BAREFOOT (bare feet, toes visible; no boot meshes in the rig). The v2/v3 2D versions had boots and the gate list says "boots ~head width". Verify against V4 sheet Panel 1 whether she wears boots in this scene; if yes, add simple 3D boots parented to the feet. The tablet covers most of the left hand — the grip is not clearly readable (fingers visible at the tablet's bottom edge); check again on the v4 test render.
  - Tablet screen chibi face renders (grey circle + eyes + mouth doodle) — crude but reads as a doodle. OK for now.

## V4 RIG — BUILD ON IT (14:40 CT Nov 12)
- Rig v4 lane status: piece 1 FACE done (gate PASS front, PASS-WITH-NOTE 3/4 — grey eye smear open item), piece 2 BODY+ARMS done, piece 3 CLOTHES in progress (rendering dress), piece 4 SHADING not yet. File tammy_rig_v4.blend (7,817,740 B, 14:23 CT).
- Compatibility inspected (inspect_v4rig.py): armature TAMMY_rig, 399 pose bones, MISSING: none (all 12 required + CTRL_master + CTRL_face). ik_arm_L/R=0.0, ik_leg_L/R=1.0 (same as v3). CTRL_face props brows/eyes/mouth. dg_hair 23 chains / 280 bones (same). No world/camera (build creates them). NEW meshes: TAMMY_hair_normal_proxy + TAMMY_head_normal_proxy (helper meshes — build_v4.py now hides *_normal_proxy).
- BUILD ON V4 RIG DONE (14:40 CT): build_v4.py --blend tammy_rig_v4.blend -> cut001r_v4.blend. BONES OK; GP overlay 8 layers; GP_SCREEN 4 strokes; GUIDES 7 layers / 50 strokes; IK SWITCH all influences 1.0 (keyframed); VERIFY wrist.L=(0.130,-0.350,1.120) EXACT, wrist.R=(-0.280,-0.180,0.860) EXACT. Camera (0,-5,1.02), ortho 0.94, HORIZONTAL.
- HAIR BAKE ON V4 RIG: started 14:40 CT (background proc_1aa4fa81976a), f1-96, 280 bones. ~17 min expected (same as v3 bake). THEN: test render f1 + f64 WITH guides (placement/grid check) + a --hide-overlay pass (face check). Render ONE frame at a time if memory is tight (the f64 OOM lesson: do not render while the rig v4 lane is rendering).
- FINAL RENDER: on the COMPLETE v4 rig (all 4 pieces) when the lane finishes pieces 3+4 — re-run build_v4.py against the updated tammy_rig_v4.blend, re-bake, full render on twos (48 frames), gate, stage. Do NOT final-render on the partial v4 rig or the v3 rig.

## NEXT STEPS (in order)
1. Wait for the v4-rig hair bake to finish; confirm max rotation + save.
2. Test render f1 + f64 on the v4 rig WITH guides visible — own-eyes grid check: Tammy's axis on the centre cross, feet inside the safe area, tablet inside the frame border, head/tablet on their field-guide level lines at f1 AND f64, window/poster on the wall grid, rug/plant/papers on the floor grid.
3. Test render f1 with --hide-overlay — own-eyes face check (v4 face: big glossy grey eyes, full lips, blush, no smear blocking the gate).
4. Check the rig v4 lane: when pieces 3 (clothes) + 4 (shading) land, re-run build + bake + full render on the final v4 rig.
5. Full render on twos (48 frames f1,3,..,95), 940x2282, EEVEE, ffmpeg -framerate 12 -r 24, crf 18, 96f/4.000s. Guides + overlay HIDDEN for the final.
6. Own-eyes gate full-frame + zoomed (left arm FULL SIZE 0.63, face correctly placed, head/neck clean, tablet in hand moderate + inside frame, boots question resolved, poster visible, window clear of head, legs/head correct, plant real, floor papers full-size; vs v2 rejection list + owner's v3 rejection + rig v3 rejection + grid check).
7. Stage to branch cuts/cut001r-v4 via GitHub API (in-memory gh flow; TMPDIR=~/workspace/_tmp-big), full-tree verify, API read-back. No PR opened.
8. Report to parent (mp4 path/size/sha256/duration + branch + commit + tree count + gate frames + disclosed defects). Do NOT claim owner approval. Parent re-gates before owner delivery.

## BOOTS — DECISION (14:45 CT Nov 12)
- Panel 1 (ref_panel1_main.png, read own-eyes) is a HALF-BODY shot (head to mid-thigh) — it does NOT show the feet/boots. It confirms: blue hair, face gems, cross tattoo, spiked choker + bat-wing heart pendant, black off-shoulder cable-knit dress, LEFT hand holding the tablet out to her left (frame right), RIGHT hand hanging at her side (frame left) with rings, bare thighs below the hem.
- Rig v4 lane's checkpoint (line 128): "Feet are BARE (no boots) — v3 has no boots; settei wears dark boots. Open item, not a v4 piece (owner did not name feet/boots)."
- DECISION: add dark boots as SCENE work (the task lists "the boots" as part of this lane's scene work). The settei wears dark boots and this is a full-body shot — bare feet would deviate from the approved look. Simple dark cel boots (foot box 0.10x0.24x0.10 + shaft cylinder r=0.065, h=0.34, to mid-calf z=0.41) per side at x=+-0.135, placed STATICALLY — valid because the feet never move in this cut (legs IK-driven, IK_foot fixed, no leg keyframes). Added to build_v4.py (BOOTS section) AND as add_boots.py (adds them to an already-baked blend without a rebuild, so the running bake is not wasted). For the FINAL render, build_v4.py (with boots) is the source of truth — rebuild + re-bake on the complete v4 rig.

## SUCCESSOR LANE (2026-11-12 09:06 CT) — resumed, predecessor bc918bf5 died sqlx pool timeout 09:04 CT
- Partial-rig hair bake (PID 68045) SURVIVED the predecessor death, still running at resume (25 min elapsed, over ~17 min estimate — CPU contention, 1.5 shared CPUs, 3 other lanes rendering). frames/ has only test_v3_f001.png; bake has not saved yet.
- Complete v4 rig PULLED from branch rig/tammy-3d-anime-v4: tammy_rig_v4_complete.blend, 8,308,907 B, sha256 06599b84a5fbcbd661608ba1c3dafc19e9fde0006ea7ad2ad32d99c7b73b0d74 — MATCHES task. Pieces 3+4 condition met.
- Memory at resume: 181MB free / 1122MB available; other lanes running Blender renders concurrently. Will wait for the partial bake to finish (NEVER-KILL-IN-PROGRESS), then rebuild + re-bake on the COMPLETE rig (partial build superseded per task).

## REBUILD ON COMPLETE V4 RIG (15:19 CT Nov 12)
- build_v4.py --blend tammy_rig_v4_complete.blend --out cut001r_v4_final.blend — BUILD OK, exit 0. File 8,567,959 B.
- VERIFY: wrist.L=(0.130,-0.350,1.120) EXACT, wrist.R=(-0.280,-0.180,0.860) EXACT; IK switches all 1.0 keyframed; GP overlay 8 layers, GP_SCREEN 4 strokes, GUIDES 7 layers/50 strokes; camera (0,-5,1.02) ortho 0.94 HORIZONTAL; frame range 1-96.
- PARTIAL BAKE (PID 68045) FINISHED ~15:19 CT: PID gone, cut001r_v4.blend grew 8,073,499 -> 9,750,620 B (hair keyframes saved). Max rotation NOT captured (stdout lost with predecessor session). Partial file is superseded; kept as backup.

## RUNTIME RESTART — RE-BAKE KILLED, RE-RUNNING (15:31 CT Nov 12)
- The re-bake on cut001r_v4_final.blend (started ~15:20 CT) was killed by a runtime restart at ~15:31 CT, ~11 min in. No Blender processes survive; the exec log is empty. cut001r_v4_final.blend UNCHANGED (8,567,959 B, mtime 15:19) — bake did NOT save. The partial cut001r_v4.blend is intact (9,750,620 B, the partial bake's save).
- Restart cleared other lanes' Blender jobs (contention lower now). Re-running the re-bake on the final file.

## RE-BAKE ON FINAL FILE — DONE (16:01 CT Nov 12)
- bake_test_v4.py on cut001r_v4_final.blend: BAKE cut001r frames 1-96, 280 bones, max bone rotation 149.3 deg. Worst: HAIR_front_18_08@10:149, HAIR_front_18_07@32:121, HAIR_front_18_03@33:97 — SAME as the v3 bake (149.3 deg, same worst bones). Front locks whip on the turn — transient, disclosed.
- BAKE SAVED, BAKE_TEST OK, exit 0. File 8,567,959 -> 10,245,354 B.

## BREAKTHROUGH — GP OBSCURES SCENE (16:27 CT Nov 12)
- 4 EEVEE OOMs at full res / default settings (contention + subsurf + TAA 8 + shadows). Reduced settings (EEVEE 50%, no-subsurf, TAA 1, no-shadows) complete but render WHITE + cyan doodle only.
- Workbench renders white too (materials have no viewport colors — dead end for this scene).
- DIAG: scene/camera/collections/materials/world ALL correct (wall pink 0.98,0.68,0.74; world pink; meshes present; TAMMY_RIG not excluded; no holdout). v3 blend renders correctly with same script (control).
- FIX FOUND: hiding ALL GP objects -> meshes appear (diag_f001_nogp.png, 193,888 B). Tammy v4 rig renders (real 3D, face/hair/dress/arms/legs). So a GP object has a white fill covering the frame. GP_GUIDES is the suspect (overlay was already hidden in the white renders).
- REMAINING DEFECTS in no-GP render: background WHITE not pink (wall renders white/blown out, floor pink strip at bottom only); feet/boots cut off at bottom edge; tablet = white rectangle (screen blank, GP_SCREEN hidden); window/poster/rug not visible.
- NEXT: isolate which GP object/layer whites out the frame (render guides-only, then overlay-only).

## GP RADIUS FIX — WHITE-OUT SOLVED (16:34 CT Nov 12)
- ROOT CAUSE: build_v4.py set GP stroke point radius=0.5. In GPv3 radius is WORLD UNITS: 0.5 = 1.0 wide, wider than the 0.94-wide frame. The white frame_border stroke covered the whole frame. Doodle default radius=0.01 (thin).
- FIX: fix_gp_radius.py set all GP radii to 0.01 in cut001r_v4_final.blend (backup cut001r_v4_final_pre_fix.blend kept). build_v4.py lines 306 + 433 changed 0.5 -> 0.01, comment corrected.
- f1 grid render (test_v4_f001.png, 212,204 B, EEVEE 50%, guides visible, overlay hidden): guides now thin lines, Tammy visible. GRID: axis on center cross, head/tablet/waist on cyan level lines. DEFECTS: feet/boots cut off at bottom (bare feet show, no black boots); wall NOT pink (background white, floor pink strip only); tablet invisible (white screen on white bg); window/poster/rug not visible.

## RM EMISSION FIX — ROOM RENDERS (16:44 CT Nov 12)
- ROOT CAUSE: RM_* Principled materials blow out to white under 800W/300W/500W area lights. Rig uses Emission (unlit) so it was fine; room was all Principled.
- FIX: fix_rm_emission2.py converted 13 RM_* materials to Emission (same base colors). First attempt segfaulted on node removal; v2 (add Emission + relink, no removal) worked.
- f1 grid render test_v4_f001b.png (414,794 B): PINK WALL, window, poster, plant, papers, rug, DARK BOOTS at feet all visible. GRID PASS at f1: axis on center cross, head/tablet/waist on cyan level lines, feet inside safe area, tablet inside frame border.

## FULL-RES TEST OK + BATCH LAUNCHED (16:57 CT Nov 12)
- Full-res single frame (940x2282, EEVEE, no-subsurf, TAA 2, no-shadows, guides+overlay hidden): OK, 2,206,806 B, ~114s. Full-res fits in memory with reduced settings.
- Grid check f1 + f64: PASS (axis on center cross, head/tablet/waist on level lines, feet in safe area, tablet in frame). Turn animates (face/hair pixel diff f1->f64: 2,396 + 4,758 px changed).
- Face check f1 (clean): v4 face reads as Tammy (big grey eyes, full lips, blush, cross tattoo, septum ring). DISCLOSED: nose small/subtle (not broad/prominent); slight grey wash on right eye outer edge (front view); tablet screen doodle NOT visible (blank white screen).
- Boots: rescaled to 1.3x (shaft) / 1.3,1.2,1.2 (foot), moved forward to enclose legs. Now dark shapes covering lower legs; feet blobs still poke at bottom. Simple placeholder geometry — disclosed.
- FULL BATCH: 48 frames f1,3,...,95, 940x2282, EEVEE, TAA 2, no-subsurf, no-shadows, guides+overlay hidden -> frames/full/. Launched, ~75 min expected.

## FULL-RES BATCH OOM — FALLING BACK TO 50% + UPSCALE (17:02 CT Nov 12)
- Full-res batch OOM'd at 91s (0 frames) — VM memory at 1997MB available, mocap (18%) + SFX (20%) jobs holding ~3GB. Single full-res frame had succeeded minutes earlier; batch is marginal.
- DECISION: render 48 frames at 50% (470x1141, reliable — 100% success rate), then ffmpeg upscale to 940x2282 for the mp4. Disclosed: effective detail is 50%, upscaled. Full-res re-render possible later when VM is quiet.

## BATCH OOMs ON FRAME 2 — SWITCHING TO PER-FRAME LOOP (17:04 CT Nov 12)
- 50% batch: f001 done (75s), then OOM-killed on f003. Batch process accumulates memory across frames; single-frame invocations succeed reliably.
- render_loop.sh: one Blender invocation per frame, skips existing >50KB, 3 retries per frame, resumable. f001 already done (from batch). 47 frames left, ~75-90s each = ~60-70 min.

## ALL 48 FRAMES RENDERED + GATED (17:50 CT Nov 12)
- render_loop.sh COMPLETED: 48/48 frames in frames/full50/ (470x1141, EEVEE, no-subsurf, TAA 2, no-shadows, guides+overlay hidden). All 589-593KB, consistent. Loop died once (service restart ~17:31 CT, at f031) and was relaunched with nohup; resumed from f031, no frames lost. f003 + f027 needed a 2nd try (OOM); rest try-1.
- PIXEL DIFF: f001 vs f095 mean 0.95, 6,866 px >30 (1.28%); f001 vs f049 mean 1.47, 8,565 px (1.60%).
- GATE — HEAD TURN: reads in face crops. f001 head at -12 deg (slight 3/4, eyes glancing to her left); f049/f095 front-on, eyes forward. 12 deg yaw f1->f64 per design (build_v4.py: head 60% / neck02 40%). SUBTLE at full-frame — the body is static by design (head-turn scene, not a body spin).
- GATE — BLINK: READS CLEARLY. Eyes CLOSED f085/f087/f089 (lash lines, no eyeballs), OPEN f049/f095. Keyed f83 OPEN -> f84 HALF -> f86-88 CLOSED -> f90 HALF -> f92 OPEN. Blink is the most visible motion in the clip.
- GATE — HAIR: front locks sway (Wiggle bake, max 149.3 deg transient).
- DISCLOSED DEFECTS (carry to parent): (1) turn is subtle — 12 deg head yaw only, body static; at full-frame the motion reads mainly as the blink + slight hair sway. (2) nose small/subtle, not broad/prominent as owner wants. (3) grey wash on right eye outer edge (visible in face crops). (4) tablet screen doodle NOT visible — blank white screen. (5) boots are blocky grey monoliths, feet blobs poke at bottom. (6) renders at 50% (470x1141) upscaled to 940x2282 — effective detail is 50%; no-subsurf + TAA 2 + no-shadows (VM memory). Full-res re-render owed when VM is quieter.
- NEXT: ffmpeg assemble (upscale to 940x2282, -framerate 12 -r 24, crf 18, 96f/4.000s), verify, stage to cuts/cut001r-v4, report.

## MP4 ASSEMBLED + VERIFIED (17:51 CT Nov 12)
- proof/cut001r-v4.mp4: 544,346 B, sha256 5244a99f77d71010d2f75ba9334eaa644cba702fae3baea0cbaec58c3df8e3ca, 940x2282, h264, 24fps, 96f, 4.000s. ffmpeg -framerate 12 (48 drawings on twos) -r 24, lanczos upscale from 470x1141, crf 18, yuv420p.
- Sanity: mp4 frame 48 extracted, not black/corrupt (brightness/std checked).
- NEXT: stage to branch cuts/cut001r-v4 via GitHub API (in-memory gh flow), full-tree verify, API read-back. No PR.
