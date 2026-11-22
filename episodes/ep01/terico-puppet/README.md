# Terico Vega — Puppet v1 (DG_TERICO_PUPPET.blend v5)

**Character:** Terico Vega — Dream Girl cast. Design base: **v3 LOCKED** (v1 drag error
superseded — he does NOT do drag). Face close-up v1 ACCEPTED as default likeness;
body+outfit v1 APPROVED. Real look: heavier build, full thick beard, short fade.
Skin never lightened; heavier build held. Body-sheet "approx 5'9\" / ~220lb" is
generator-invented, NOT canon — never reproduced.

**Status:** rig-ready, landed on main. NO owner approval claimed — he verdicts it himself.

## Blend

`DG_TERICO_PUPPET.blend` — **v5**, 157,824 B, md5 `e18e30a8a92ef3628f4efbb8c4cf66b4`.
37 bones (template-v1 `DG_RIG`), 96 drivers, 34 piece objects. Engine BLENDER_EEVEE.

**v5 = v4 + relative-path fix ONLY, no art change.** v4 (158,511 B) stored all 34 image
paths as bare relative paths (`pieces/front/...`), which Blender resolves against its
working directory — the blend only loaded when opened from the puppet dir. v5 stores
all 34 as `//pieces/...` (relative to the blend file): 34/34 resolve from a foreign
CWD, and a 2-frame verify render run from `/tmp` renders the figure correctly.
v4 kept locally as `DG_TERICO_PUPPET_v4.blend` (not landed). Cosmetic leftover: a
duplicate image datablock `DG_TERICO_FRONT_VINYL.png.001` (same file).

## Pieces — 40 PNGs, 5,145,603 B (`pieces/`)

- `front/` — 32: FULLFIGURE, BODYCOMP, HEADCOMP, EYES (OPEN/HAPPY/CLOSED/HALF),
  MOUTH (REST/CLOSED/GRIN/LAUGH/SMILE), FADE, BEARD, arms (UPPER/FORE L+R),
  HAND_L/R, THIGH/SHIN/FOOT L+R, VINYL, outfit FLANNEL/INGOT/JEANS/SNEAKERS/TEE.
- `back/` — 3: BODYCOMP, HEADCOMP, LEGS (full-size, contiguous).
- `tq/` — 5: HEADCOMP, FADE, BEARD, EYES_OPEN, MOUTH_NEUTRAL (head only).
- Reassembly: alpha overlap 0.9965, mean RGB diff 0.87.

## Clean-cut re-cut — 28 originals UNUSED (2026-11-14)

Owner order 2026-11-14: all puppet pieces were square-cropped; every piece must be
clean cut around the outlines. 28 originals are UNUSED (reason: "square crop,
superseded by clean cut") and replaced by new `_cc` pieces staged beside them in
`pieces/` — same canvas size + same manifest offset, so placement is unchanged.
Originals NOT deleted. NO `.blend` rebuild — the rebuild lane / owner gate swaps
the `_cc` pieces in. Gate: **28/28 PASS own-eyes on magenta** (21 clean + 7
borderline-pass, notes below); sheets in `_pieces-recut-clean-20261114/terico/`:
`cc_magenta_all_r3.png`, `cc_magenta_features_r3.png`, `cc_magenta_mouths_r4.png`.
Straight edges that remain are joint cuts (neck/elbow/knee/waist/wrist/ankle) or
the disclosed arm/torso column partition — not square crops. The 12 pieces not
listed here (EYES ×5, VINYL, FULLFIGURE, outfit cards ×5) stay in use unchanged.

- `front/` (21): ARM_FORE_L/R, ARM_UPPER_L/R, BEARD, BODYCOMP, FADE, FOOT_L/R,
  HAND_L/R, HEADCOMP, MOUTH_CLOSED/GRIN/LAUGH/REST/SMILE, SHIN_L/R, THIGH_L/R.
- `back/` (3): BODYCOMP, HEADCOMP, LEGS.
- `tq/` (4): BEARD, FADE, HEADCOMP, MOUTH_NEUTRAL.
- Borderline-pass notes: FRONT_BEARD (cheek hatch sparse; chin solid; gaps are
  skin-through hatching per source), TQ_BEARD (4 hatch fragments; gaps
  skin-through), HAND_R (thin 161×23 slice; straight long edges are the manifest
  slice boundaries), MOUTH_GRIN (beard strip at left edge from source cell),
  MOUTH_LAUGH (beard strip at right edge), MOUTH_REST (tight-crop rectangle —
  lips fill the frame; no skin tile), TQ_MOUTH_NEUTRAL (sparse; small top-left
  fragment). See `pieces_manifest.json` → `recut` section for the per-piece list.

## Proof set — 18 frames, 800px (`proofs/renders/`)

Turntable 0 (TQ head), 1 (front), 2 (40°), 3 (side — BLANK, see residuals), 4 (back);
mouth REST/BMP/NSTD/O1/O2/SMILE; eyes OPEN/HALF/BLINK/HAPPY; gaze right; poses
wave f10, akimbo f20. Contact sheet: `proofs/contact_sheet.png`.

**Coordinator eye-gate (own diffs, not the lane's):** every eye swap differs ONLY in
the eye band (HALF 421 px, BLINK 538, HAPPY 537, gaze-right 298 — all inside
x374–422, y152–178 @800px); every mouth swap ONLY in the mouth band (BMP 141,
NSTD 126, O1 162, O2 162, SMILE 144 — all inside x390–413, y178–187 @800px).
Front stand reads correctly (both eyes on anchors, peach smear gone); back is
full-size and contiguous. O1 and O2 render identically — both map to LAUGH in the
phoneme map (disclosed limitation, not a wrong-location defect).

## Joint test — 4 renders, 400px (`proofs/joint_test/`)

Diffpx vs unposed front (lane): arm45 6,943; arm90 9,183; leg45 2,675; leg90 2,577.
**PASS with disclosed limits.** Arm follows the bone, forearm bends, hand follows,
no hole or tear at 45° or 90° (14px seam overlap holds). L/R labels verified
correct (arm_upper.L at −X is the character's anatomical left; the +90° test pose
swings the left arm across the body — the joint is proven, the pose direction is
across-body, not an outward raise). Leg 45° foreshortens (X-rotation on flat
planes); leg 90° shin+foot go edge-on and disappear from the front — a flat-puppet
limitation, not a seam failure; knee edge clean, thigh intact.

## Residuals — disclosed, not hidden

- **turntable_3_side is BLANK** (pure grey, mean 194, std 0.41): at exactly 90° the
  zero-thickness planes are edge-on. No side pieces were extracted; the body sheet
  HAS a side view — extracting side pieces is follow-on work.
- **Shoulder wedge:** lifting the arm reveals a background wedge at the armpit —
  the torso piece has no art under the arm (column partition gives those pixels to
  the arm piece). Small at 45°, larger at 90°.
- **Arm/torso flannel strip:** visible along the arm's inner edge when it lifts
  (same known residual; rest-pose reassembly is exact).
- **TQ body still owed:** no 3/4 full-body source exists; needs Horde generative
  completion (lock-gated), NOT attempted. Front is rig-ready, back is body-complete.
- **Phonemes 5 (F/V) and 8 (U/W/Q)** reuse MOUTH_CLOSED — no teeth-over-lip or
  pucker source exists. HALF eye state is the 3/4 thoughtful single eye. Brows
  travel with the eye strips; head base keeps its own drawn brows underneath.
- Vinyl: ~40×60px jacket wedge top-right + ~6px paper sliver at top-centre
  (accepted as-is).
- **Follow-on:** hand-traced ink arm/torso boundary (would fix the shoulder wedge +
  flannel strip); proper phoneme 5/8 mouths (need a source that does not exist).

## Scripts (`scripts/`)

- `build_terico_puppet.py` — v4 rebuild (back-scale fix, face re-cut, drivers).
- `render_proof_batch.py` — 18-frame proof batch (frame-subset + resolution args).
- `recut_face_strips.py` — grid-measured face-strip re-cut.
- `joint_test.py` — joint test (action-unlink + quaternion fix).

## Manifest

`pieces_manifest.json` — 40 pieces with coords, phoneme map, eye states, blink
cycle, reassembly numbers, `blend_v4` / `blend_v5` / `proof_v4` / `joint_test` /
`v5_verify` sections.
