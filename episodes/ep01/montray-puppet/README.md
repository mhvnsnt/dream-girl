# MONTRAY BROOKS — Puppet — v01 (2026-11-11)

**Status: rig puppet v01, landed. FRONT/BACK/TQ piece sets + .blend + 24 proofs.**
74 rig pieces (FR 40 / TQ 23 / BK 11) + PIECE-MANIFEST.json; .blend v01
(236,028 B, 37 bones, 70 piece planes, EEVEE, 24fps). Placement verified
70/70 within 0.01 m, worst err 0.0000 m. Reassembly re-run independently:
FR 0.9481 / BK 0.9949 / TQ 0.8894. Joint test: no open gap at any rotated
joint (worst is a thin 2-3 px background sliver at the rotated R armpit).

## Files
- `pieces/` — 84 PNGs (74 rig pieces + FIGURE/FACE/EXPR reference crops)
  + PIECE-MANIFEST.json (49,188 B).
- `blend/DG_MONTRAY_PUPPET_v01.blend` (236,028 B).
- `manifest.json` (50,492 B) — full piece index + sizes + reassembly + flags
  + residuals + joint numbers.
- `proofs/` — 24 files: all 18 renders + joint_test + 3 reassembly PNGs
  + pieces_contact (74/74) + stage-1 diag.

## ⚠️ UNVERDICTED: body + outfit sheet v1 (2026-11-10 ~13:29 CT) has NO owner
verdict — used as-is. No owner approval claimed for anything here.

## Residuals (disclosed honestly)
1. **TQ vertical white bar + pink streak** through the figure centre (also in
   the 2D reassembly; 14,998 px / 11% of the TQ figure uncovered, worst
   columns x200-280) — stage-2 piece gap, inherited, NOT a rig defect.
   Visible in proofs/turntable_1_TQ.png. TQ 0.8894 is otherwise explained by
   the black-Champions-cap replacement (correct).
2. **CTRL_GAZE is a DEAD CONTROL (template-level):** the bone exists but has
   no children, no constraints, zero driver references (140 drivers total,
   all hide_render/hide_viewport). eyes_gaze_right.png is pixel-identical
   to eyes_0_OPEN.png. NOT rewired here — that changes shared template
   behaviour and needs a template-level order.
3. **POSES_LIBRARY akimbo (f20) does NOT read as hands-on-hips
   (template-level):** authored keys bend both forearms UP-INWARD so they
   cross over the face in an X. The rig executes the keys exactly — the pose
   itself is badly authored in the template library. Wave (f10) reads as a
   wave with the R arm flung up-across — messy but recognisable.
4. Faint mid-thigh horizontal seam (bodycomp bottom edge); small black dashes
   at mid-shin on BACK legs; arms sit slightly off the torso at the shoulders;
   visible horizontal band at the collar in the FRONT stand.
5. Neutral TQ stand owed (no neutral 3/4 body drawn on any sheet).
6. Proof renders were OOM-killed twice mid-run by sibling Blender lanes;
   resumed via SKIP each time; all 18 + joint test landed.

## No owner approval claimed. Owner verdicts the puppet himself.

## Clean-cut re-cut — 2026-11-15 (owner order 2026-11-14 ~16:13 CT)
All puppet pieces were square-cropped, none cut cleanly. Per the owner order,
every piece is now clean cut around the outlines. **62 originals are UNUSED**
(reason: "square crop, superseded by clean cut") and **62 `_cc` re-cuts are
staged beside them in `pieces/`** (same name + `_cc`, same canvas size + pivot
as the original, rig-compatible). No files deleted. The 62 are marked
`status: "UNUSED"` in `manifest.json` (61 manifest pieces) + the top-level
`clean_cut_recut` section (all 62, incl. the non-manifest `FRONT_BROW_L`
placeholder). **22 pieces stay in use** (9 feature passes + 4 body passes +
9 FIGURE/FACE/EXPR reference crops, not rig pieces, not re-cut).

UNUSED (62) — FRONT body: BODYCOMP, ARM_F_L/R, ARM_U_L/R, LEG_SHIN_L/R,
LEG_THIGH_L/R, CHAINS; FRONT head: HEADCOMP, HAIR_BACK, NECK_COVER;
FRONT features: EYES_HAPPY_L/R, MOUTH_02_BMP, MOUTH_04_NSTD, MOUTH_06_O1,
MOUTH_07_O2, MOUTH_08_UWQ, MOUTH_09_L, MOUTH_10_SMILE, MOUTH_11_BIGGRIN,
MOUTH_12_LAUGHING, MOUTH_13_FOCUSED, BROW_L; BACK: BODYCOMP, ARM_F_L/R,
ARM_U_L/R, LEG_SHIN_L/R, LEG_THIGH_L/R, HAIR_BACK, HEADCOMP; TQ body:
BODYCOMP, ARM_F_L/R, ARM_U_L/R, LEG_SHIN_L/R, LEG_THIGH_L/R, HEADCOMP,
HEAD_UNDER, PROP_BOARD_HAND, PROP_BOARD_FEET; gear: DETAIL_CAP, DETAIL_SHOE;
TQ features: EYES_HAPPY_L/R, EYES_OPEN_L/R, MOUTH_01_REST, MOUTH_07_O2,
MOUTH_09_L, MOUTH_10_SMILE, MOUTH_11_BIGGRIN, MOUTH_12_LAUGHING.

Gate: all 62 `_cc` passed own-eyes on magenta (contact sheets + reassembly
vs the figure + ARM_F_L 20-degree rotation test per view: no torso chunk
moves with the arm). FRONT reassembly 0.8041, BACK 0.9791, TQ 0.7976
(TQ missing is mostly foreign: the FRONT figure's legs/shoes at the top,
the sketch paper, the ground shadow — correctly excluded — plus the known
white vertical bar, a source-figure flaw). Full method, per-piece verdicts,
and residuals: `~/workspace/_pieces-recut-clean-20261114/montray/CHECKPOINT.md`.

**FRONT_HAIR_BACK corrected bbox/pivot:** the original bbox [112,131,176,162]
points at the nose/mustache (mis-cut). The `_cc` uses corrected bbox
[0,162,289,319], pivot (145,170) — dread masses flanking the neck below the
jaw. Recorded in `manifest.json` (`clean_cut_bbox_px` / `clean_cut_pivot_px`
on `DG_MONTRAY_FRONT_HAIR_BACK`) and in the lane checkpoint.

**TQ_HEAD_UNDER:** the hole follows the head's outline (HEADCOMP_cc mask),
not a rectangular punch-out — dread tips above/beside the head + the
shoulders/torso below it.

Pre-existing manifest gaps (not fixable under the same-bbox rule, flagged
for the rebuild lane): shoe/leg outer edges outside the SHIN bboxes (FRONT
+ BACK); the TQ board's right end outside PROP_BOARD_HAND's bbox; a 13px
strip (x255-268, y485-538) where the TQ lower board sits in no piece's bbox.
No BROW_R piece exists (pre-existing gap); HEADCOMP retains its brows, so
BROW_L_cc double-draws harmlessly.
