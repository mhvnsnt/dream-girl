# GATE REPORT — Blender Quality-Bar Proof Clip (FINAL — clip rendered + gated 2026-11-14)
Lane: successor lane (subagent, 2026-11-14). Spec: BLENDER-QUALITY-BAR.md §5.
Workdir: ~/workspace/_blender-quality-bar-proof-20261114/
Clip: proof_clip.mp4 — 168f @48fps (3.5s), 960×540, h264 yuv420p, Eevee, Standard color management.
Base: tammy_rig_v4_fix.blend (sha256 aa77ffbf…, COPY ONLY — base untouched).

## What was read (own-eyes)
- probe_axes.png (f1 probe pose): figure reads as Tammy — blue hair + bangs,
  warm medium-brown skin, black cable-knit dress, choker + heart pendant,
  thick/curvy v3-official body. NOT orbs/cubes/shapes. Head euler map read
  from this frame: X=pitch, Y=yaw, Z=roll.
- timing_f1.png (rest pose, fixed set): full body head-to-feet in frame;
  pink wall + mauve floor, ZERO white pixels (pixel-counted). No void.
- test/f0001.png (build v1, f1): head turned 3/4 (yaw -0.42) as keyed;
  framing/set hold. PASS as a starting pose.
- test/f0096.png + test/f0168.png (build v1): head faces camera (turn worked)
  BUT the R arm stayed in A-pose — the point did NOT land. FAIL (rig cause,
  see below — fixed in v3, re-verification pending).
- test/f0096.png (build v2): arm STILL at rest — v2 fix was incomplete
  (influence stomped by driver + wrong goal space). FAIL (fixed in v3).
- test/f0048.png, f0072.png, f0096.png (build v3, all own-eyes 18:5x CT):
  f48 anticipation PASS (head partway turned, tilt reads); f72 mid-arc —
  raised-elbow mid-swing pose (odd as a still, normal in motion); f96 POINT
  LANDS (arm forward, elbow soft-bent, head front + tilt). f96 hand close-up
  (v3): fingers splayed open, NOT curled — X is the wrong curl axis.
- test/f0096.png (build v4, own-eyes 18:54 CT): point held, hand reads as a
  POINT (middle/ring/pinky folded via Z-primary curl, index forward). PASS.
  Full-frame: figure reads as Tammy in every test frame; set holds (pink
  wall + mauve floor, no void); skin tone held; hair frames the face.

## Gates passed (measured, logged)
- RIG GATE (§4 step 4): transforms identity; rest pose clean; no degenerate
  bones; TAMMY_body 11,845 verts / 0 zero-weight; bend test REAL on all 5
  (head 0.0579m, lowerarm02.R 0.1139m, spine02 0.0743m, neck01 0.0579m).
  Logs: probe/rig_check2.log, probe/bend_test.log.
- IK INSPECTION: lowerarm02.R IK target IK_hand.R, pole POLE_elbow.R,
  chain 4, pole_angle -2.094. Noise modifier verified: scale 6.0,
  strength 0.012, phase 3.0, depth 1, blend ADD, range 1-168.
- SET: Emission materials + flipped winding + sc.collection link (diag5
  proven). Principled set materials render near-black here and the world
  background does not render — recorded as environment facts, worked around
  with Emission (consistent with the character's own Emission toon mats).
- TIMING: 45–67s/frame at 960×540 TAA2, one subsurf L1 (software raster).
  168f ≈ 2.0–2.5h in 24f chunks.

## Defects found + fixed (with the evidence)
1. WHITE VOID BACKGROUND (probe): set planes linked via bpy.context.collection
   (not the scene collection in background mode) + Principled mats near-black
   + world bg not rendering. Fixed: Emission set, flipped winding,
   sc.collection link. Proven: timing_f1.png, 0 white pixels.
2. POINT NEVER LANDED v1: IK influence 0.0 in the base rig (FK rig).
   v2 fix (set c.influence=1.0) FAILED — a driver
   (pose.bones["CTRL_master"]["ik_arm_R"]) stomps it on evaluation.
   v2 ALSO had the goal in the wrong space (armature-space offsets applied
   to a rest-rotated bone: goal went to (-0.54,+0.14,1.708), up behind her
   head) AND the target out of reach (0.906m vs 0.682m arm).
   v3 fix (verified numerically, diag_ik5.log): the designed switch
   CTRL_master["ik_arm_R"]=1.0 → influence 1.0; placement formula
   loc = rest_rot.T @ (target - rest_head), err 0.0006m; wrist follows goal
   exactly; target (-0.12,-0.68,1.30) is 0.640m — soft elbow bend kept.
   Visual re-verification (f48/f72/f96 own-eyes 18:5x CT): f48 anticipation
   PASS; f72 mid-arc; f96 POINT LANDS. Full-render re-verification at f96
   (diag_point.py): wrist lands exactly on target, finger aims at camera
   within ~30°. See Clip sections below.
3. OOM KILLS (recurring, environmental): renders die (137) when other lanes'
   concurrent Blenders saturate the VM (MemAvailable ~2.3GB). Mitigation:
   RAM-gated waits (≥3.5GB + no other Blender), chunk renders, frame-file
   verification (exit 139 is a post-save segfault — PNGs still valid).
4. FINGER CURL AXIS (v3 f96 close-up): fingers splayed open — X rotation is
   a weak curl axis (tip-wrist -0.0158). Z is the true curl axis (-0.0356).
   Fixed in v4: Z-primary (-0.6) + X secondary (-0.2); v4 f96 hand reads
   as a point. Logs: probe/diag_finger.log.
5. BROW/GAZE CONTROLS UNCONNECTED (diag_ctrl.log): CTRL_brow and
   CTRL_eye_look have only a Limit Location constraint — no children, no
   drivers, nothing driven. Their keys animate nothing visible on this
   base. The clip's expression rung is head tilt/turn + breath; held-beat
   gaze micro-drift comes from head micro-keys (±0.01 yaw), not the
   eye_look control. NOT faked — disclosed here.

## HONEST CAN / CAN'T (this base — disclosed, not faked)
- CAN: breathing (spine02/03 micro-motion), head tilt/nods, slight hands
  (IK_hand.R + finger bones, wrist leads / fingers lag 2–4f), hair wind
  (hand-keyed chain overlap + F-Curve Noise, roots pinned / tips free).
  Brow/gaze CONTROL keys are keyed in the build but animate NOTHING visible
  (see defect 5 — the controls are unconnected); expression change in this
  clip is head tilt/turn + breath only, stated plainly.
- CAN'T (rig gaps, owner-gated face fixes — NOT built here): talking MOUTH
  (painted-texture face, no mouth shape keys, no jaw bone — mouth stays in
  plausible lip seal; "talking" is head/brow/gaze beats only); BLINKING
  (no lid bones/shape keys — eyes are texture); expression change is
  brow/gaze/tilt only.
- LEAD FOR THE FACE-FIX LANE (not chased here): the rig carries a dg_build
  JSON listing mouth presets [CLOSED, A, E, I, O, U, SMILE], eye presets
  [OPEN, HALF, CLOSED, HAPPY, SURPRISED, WINK] and brow presets
  [NEUTRAL, CONFIDENT, RAISED], plus a dg_hair JSON (Wiggle 2 hair sim,
  third_party — not installed on this VM). Whether those presets drive
  anything usable is UNVERIFIED — the face-fix lane should check before
  assuming talking/blinking needs new geometry.
- KNOWN BASE DEFECTS (pre-existing, not mine to fix — see v4-fix
  GATE-REPORT.md): nose small/narrow/pointed in front view; lid line sits
  high (eyes show white above iris, slightly surprised); ears stick out;
  skin material is flat Emission (normals/proxy have no effect); two open
  torso loops hidden by the dress; TWO subsurfs = 16x (capped to one L1
  for this clip).

## Clip sections (full render — own-eyes gated 2026-11-14 ~21:00 CT)
- [x] f1–48 V3 talking-stand base / anticipation — f1 head 3/4 (yaw −0.42), f24
      mid-nod beat, f48 head partway turned (yaw −0.30, tilt 0.12). Standing,
      breathing, head-nod/brow/gaze beats, hair wind gentle. PASS.
- [x] f48–96 ACTION, point lands f96 — f72 mid-arc (raised-elbow swing),
      f84 arm coming in, f96 POINT LANDS. Measured (scripts/diag_point.py,
      evaluated depsgraph at f96): wrist = (−0.12, −0.68, 1.30) — EXACTLY the
      keyed target; index-finger direction (−0.142, −0.858, −0.493) — 86%
      toward the camera (within ~30°, down-tilted); elbow points forward
      (−Y), natural for a straight reach. The flat front view foreshortens
      the finger so it LOOKS left-down in a still — the 3D measurement says
      it points at the viewer. PASS.
- [x] f96–168 HELD BEAT (V4/V5 proof) — f96 ≡ f120 ≡ f144 ≡ f168 arm pose
      (diag_point: wrist/tip/elbow identical to 3 decimals at f96 and f168);
      only head micro-drift (±0.01 yaw), breath exhale, hair decay + wind
      wobble + noise move. Flash checker: mean frame-to-frame delta 0.0004
      (continuous micro-motion, never a frozen hold). PASS — holds, breathes,
      does not drift or collapse.
- [x] Safety pass check_flash.py: PASS (exit 0, 2026-11-14 ~20:53 CT).
      WCAG 2.3.1 PASS, Japan broadcast PASS. 0 general flashes, 0 red
      flashes, peak luminance swing 0.0132, worst 1s swing 0.0119 @ 0.917s,
      max flash-area fraction 0.004 @ f56. Mean luminance 0.5785.
- [x] Slideshow / rigid-puppet check: NOT a slideshow, NOT a rigid puppet.
      Real arc with overlap (arm swings f48→f96, fingers lag wrist 2–4f,
      hair lags head 4–8f with decay after f96), S-curve eases, breath
      through the whole 168f, held beat breathes. The figure reads as Tammy
      — real forms, real anatomy — in every gated frame (f1, f24, f48, f72,
      f96, f120, f144, f168). No white void (pink wall + mauve floor, full
      body head-to-feet). Skin tone held as in her refs; blue wig main.
- [x] Noise settings recorded: scale=6.0 strength=0.012 phase=3.0+0.7/chain
      depth=1 blend=ADD range=1-168 (138 modifiers on hair tips).
- [x] Frame integrity: 168/168 PNGs present, 0 under 100KB, all 960×540.
      ffprobe: h264, 960×540, yuv420p, 48/1 fps, duration 3.500000s,
      248,241 bytes.

## Render history (why it took 3 passes)
- Pass 1 (18:55–19:54 CT): chunks 25–48, 49–72, 121–144, 145–168 completed;
  chunks 1–24, 73–96, 97–120 OOM-killed (137) by VM saturation from other
  lanes' concurrent Blenders. 102/168.
- Pass 2 (19:57–~20:35 CT): chunk 1–24 + 97–120 completed; chunk 73–96
  OOM-killed again. 146/168.
- Pass 3 (~20:40–20:52 CT): chunk 73–96 completed in a quiet window
  (MemAvailable 5.1GB). 168/168. Encode DONE 20:52:47 UTC.
- Lesson: the chunk + RAM-gate + frame-file-verify + re-run design converged
  despite 5 OOM kills; no frame was ever re-rendered from scratch by hand.

## Staging
- [x] proof clip + this report + build notes → branch tools/blender-quality-bar (NO MERGE) — staged 2026-11-14 (see CHECKPOINT.md for commit)
