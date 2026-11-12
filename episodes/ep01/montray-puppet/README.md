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
