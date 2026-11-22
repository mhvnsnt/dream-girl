# BOOCHIE BOO — Puppet — RIG PUPPET v3 (2026-11-11)

**Status: rig puppet v3, landed. Rig-ready bar MET for FRONT/BACK/TQ.**
112 pieces (FRONT/BACK/TQ + katana prop), eye library 6 states x 2 sides,
blink cycle STD->HALF->CLOSED->HALF->STD, mouth library 10 Blair slots
(4 distinct drawings), arms split with front parts, 37 bones, 24 drivers.
Joint test (FRONT, all 6 seams overlap): worst knee R -0.0056 (still overlap,
no gaps). Reassembly vs source: FRONT 0.968 / BACK 0.989 / TQ 0.788.

## Eye-swap bug — FIXED and PROVEN in v3
Two root causes: (1) baked-in eyes in the GLASSES piece (eye slots stripped,
frames only now); (2) eye planes misplaced by an unevaluated GAZE empty matrix
(view_layer.update() fix). Proof: proofs/quick_FACE_STD_v3.png vs
quick_FACE_SURPRISE_v3.png — 3,195 px differ in the eye band; STD narrow
scheming eyes, SURPRISE wide round white eyes, glasses frames intact.

## Files
- `DG_BOOCHIE_PUPPET.blend` (299,010 B) — v3, 112 pieces placed, 0 missing-bone
  fallbacks, 120 objects, 112 images, on rig/template-v1.
- `pieces/` — 112 PNGs: FRONT (42) / BACK (20) / TQ (39) / KATANA (1).
- `manifest.json` — piece index + reassembly numbers.
- `contact-sheet.png` / `contact-sheet-pink.png` — all pieces.
- `proofs/` — v3 face-swap pair + full-body FRONT/TQ/BACK + joint + swap checks.

## Residuals (disclosed honestly)
- Full 21-frame proof set NOT run (v2 run died on VM OOM with 3 sibling Blender
  lanes); v3 face-swap pair + full-body quick checks are the verified proof in hand.
- TQ jacket flare tip cut at source frame edge — generative completion owed (Horde).
- Katana prop is a ~9x upscale from a ~107px detail panel (soft); pink band wedge
  still partly visible below the blade.
- BACK EAR_L only 41 px. REST/BMP mouths read soft. Glasses pieces still carry the
  brows (static, correct-looking; separate BROW pieces redundant behind them).
- Skin renders pale beige under EEVEE flat-plane lighting; piece pixels verified
  mid-tone grey-brown (HEAD_BASE mean RGB 147,133,125) — render-side washout.
- Faint hairline seam in close-up. FRONT HAND_R absent — hand in pocket, recorded
  not faked.
- Body sheet prints "HEIGHT: 6'1"" — generator-invented, NOT canon; never reproduced.

## No owner approval claimed. Owner verdicts the puppet himself.

## CLEAN-CUT RE-CUT — UNUSED ENTRIES (2026-11-15)

Owner order 2026-11-14 ~16:13 CT: all puppet pieces were square-cropped, none cut
cleanly. All 112 originals are UNUSED — superseded by clean-cut `_cc` versions staged
beside them in `pieces/` (same name + `_cc` suffix, drop-in replacement, same canvas
size + manifest offset). Nothing deleted. Gate: 112/112 `_cc` PASS own-eyes on
magenta (gate2 sheets) + HEAD_BASE composites (gate3); soft-alpha haze gone
(gate2_stats semi_frac 0.0000 on all 50 body pieces); v1 ink-only feature ghosting
fixed by v2 colour-matched skin patches (seams improved vs original on every
worst case measured). Full per-piece gate record: workdir
`_pieces-recut-clean-20261114/boochie/CHECKPOINT.md` + `gate2_stats.txt` +
`gate3_comp_stats.txt` + `gate3_orig_vs_cc.txt`.

Reason for every entry below: square crop, superseded by clean cut.

- `DG_BOOCHIE_BACK_ARM_L_FO` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_BACK_ARM_L_FO_cc`).
- `DG_BOOCHIE_BACK_ARM_L_UP` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_BACK_ARM_L_UP_cc`).
- `DG_BOOCHIE_BACK_ARM_R_FO` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_BACK_ARM_R_FO_cc`).
- `DG_BOOCHIE_BACK_ARM_R_UP` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_BACK_ARM_R_UP_cc`).
- `DG_BOOCHIE_BACK_BODYCOMP` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_BACK_BODYCOMP_cc`).
- `DG_BOOCHIE_BACK_EAR_L` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_BACK_EAR_L_cc`).
- `DG_BOOCHIE_BACK_EAR_R` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_BACK_EAR_R_cc`).
- `DG_BOOCHIE_BACK_HAND_L` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_BACK_HAND_L_cc`).
- `DG_BOOCHIE_BACK_HAND_R` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_BACK_HAND_R_cc`).
- `DG_BOOCHIE_BACK_HEAD_BASE` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_BACK_HEAD_BASE_cc`).
- `DG_BOOCHIE_BACK_JACKET_L_FRONT` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_BACK_JACKET_L_FRONT_cc`).
- `DG_BOOCHIE_BACK_JACKET_R_FRONT` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_BACK_JACKET_R_FRONT_cc`).
- `DG_BOOCHIE_BACK_LEG_L_SH` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_BACK_LEG_L_SH_cc`).
- `DG_BOOCHIE_BACK_LEG_L_TH` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_BACK_LEG_L_TH_cc`).
- `DG_BOOCHIE_BACK_LEG_R_SH` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_BACK_LEG_R_SH_cc`).
- `DG_BOOCHIE_BACK_LEG_R_TH` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_BACK_LEG_R_TH_cc`).
- `DG_BOOCHIE_BACK_MOHAWK` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_BACK_MOHAWK_cc`).
- `DG_BOOCHIE_BACK_NECK` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_BACK_NECK_cc`).
- `DG_BOOCHIE_BACK_SHOE_L` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_BACK_SHOE_L_cc`).
- `DG_BOOCHIE_BACK_SHOE_R` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_BACK_SHOE_R_cc`).
- `DG_BOOCHIE_FRONT_ARM_L_FO` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_FRONT_ARM_L_FO_cc`).
- `DG_BOOCHIE_FRONT_ARM_L_UP` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_FRONT_ARM_L_UP_cc`).
- `DG_BOOCHIE_FRONT_ARM_R_FO` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_FRONT_ARM_R_FO_cc`).
- `DG_BOOCHIE_FRONT_ARM_R_UP` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_FRONT_ARM_R_UP_cc`).
- `DG_BOOCHIE_FRONT_BODYCOMP` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_FRONT_BODYCOMP_cc`).
- `DG_BOOCHIE_FRONT_BROW_L` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_FRONT_BROW_L_cc`).
- `DG_BOOCHIE_FRONT_BROW_R` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_FRONT_BROW_R_cc`).
- `DG_BOOCHIE_FRONT_CHAINS` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_FRONT_CHAINS_cc`).
- `DG_BOOCHIE_FRONT_EAR_L` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_FRONT_EAR_L_cc`).
- `DG_BOOCHIE_FRONT_EAR_R` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_FRONT_EAR_R_cc`).
- `DG_BOOCHIE_FRONT_EYES_CLOSED_L` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_FRONT_EYES_CLOSED_L_cc`).
- `DG_BOOCHIE_FRONT_EYES_CLOSED_R` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_FRONT_EYES_CLOSED_R_cc`).
- `DG_BOOCHIE_FRONT_EYES_HALF_L` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_FRONT_EYES_HALF_L_cc`).
- `DG_BOOCHIE_FRONT_EYES_HALF_R` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_FRONT_EYES_HALF_R_cc`).
- `DG_BOOCHIE_FRONT_EYES_HAPPY_L` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_FRONT_EYES_HAPPY_L_cc`).
- `DG_BOOCHIE_FRONT_EYES_HAPPY_R` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_FRONT_EYES_HAPPY_R_cc`).
- `DG_BOOCHIE_FRONT_EYES_SNEAKY_L` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_FRONT_EYES_SNEAKY_L_cc`).
- `DG_BOOCHIE_FRONT_EYES_SNEAKY_R` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_FRONT_EYES_SNEAKY_R_cc`).
- `DG_BOOCHIE_FRONT_EYES_STD_L` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_FRONT_EYES_STD_L_cc`).
- `DG_BOOCHIE_FRONT_EYES_STD_R` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_FRONT_EYES_STD_R_cc`).
- `DG_BOOCHIE_FRONT_EYES_SURPRISE_L` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_FRONT_EYES_SURPRISE_L_cc`).
- `DG_BOOCHIE_FRONT_EYES_SURPRISE_R` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_FRONT_EYES_SURPRISE_R_cc`).
- `DG_BOOCHIE_FRONT_GLASSES` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_FRONT_GLASSES_cc`).
- `DG_BOOCHIE_FRONT_HAND_L` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_FRONT_HAND_L_cc`).
- `DG_BOOCHIE_FRONT_HEAD_BASE` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_FRONT_HEAD_BASE_cc`).
- `DG_BOOCHIE_FRONT_JACKET_L_FRONT` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_FRONT_JACKET_L_FRONT_cc`).
- `DG_BOOCHIE_FRONT_JACKET_R_FRONT` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_FRONT_JACKET_R_FRONT_cc`).
- `DG_BOOCHIE_FRONT_LEG_L_SH` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_FRONT_LEG_L_SH_cc`).
- `DG_BOOCHIE_FRONT_LEG_L_TH` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_FRONT_LEG_L_TH_cc`).
- `DG_BOOCHIE_FRONT_LEG_R_SH` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_FRONT_LEG_R_SH_cc`).
- `DG_BOOCHIE_FRONT_LEG_R_TH` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_FRONT_LEG_R_TH_cc`).
- `DG_BOOCHIE_FRONT_MOHAWK` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_FRONT_MOHAWK_cc`).
- `DG_BOOCHIE_FRONT_MOUTH_01_REST` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_FRONT_MOUTH_01_REST_cc`).
- `DG_BOOCHIE_FRONT_MOUTH_02_BMP` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_FRONT_MOUTH_02_BMP_cc`).
- `DG_BOOCHIE_FRONT_MOUTH_03_P_M` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_FRONT_MOUTH_03_P_M_cc`).
- `DG_BOOCHIE_FRONT_MOUTH_04_N_S_T_D` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_FRONT_MOUTH_04_N_S_T_D_cc`).
- `DG_BOOCHIE_FRONT_MOUTH_05_F_V` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_FRONT_MOUTH_05_F_V_cc`).
- `DG_BOOCHIE_FRONT_MOUTH_06_O1` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_FRONT_MOUTH_06_O1_cc`).
- `DG_BOOCHIE_FRONT_MOUTH_07_O2` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_FRONT_MOUTH_07_O2_cc`).
- `DG_BOOCHIE_FRONT_MOUTH_08_U_W_Q` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_FRONT_MOUTH_08_U_W_Q_cc`).
- `DG_BOOCHIE_FRONT_MOUTH_09_L` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_FRONT_MOUTH_09_L_cc`).
- `DG_BOOCHIE_FRONT_MOUTH_10_SMILE` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_FRONT_MOUTH_10_SMILE_cc`).
- `DG_BOOCHIE_FRONT_NECK` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_FRONT_NECK_cc`).
- `DG_BOOCHIE_FRONT_SHOE_L` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_FRONT_SHOE_L_cc`).
- `DG_BOOCHIE_FRONT_SHOE_R` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_FRONT_SHOE_R_cc`).
- `DG_BOOCHIE_KATANA_PROP` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_KATANA_PROP_cc`).
- `DG_BOOCHIE_TQ_ARM_L_FO` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_TQ_ARM_L_FO_cc`).
- `DG_BOOCHIE_TQ_ARM_L_UP` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_TQ_ARM_L_UP_cc`).
- `DG_BOOCHIE_TQ_ARM_R_FO` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_TQ_ARM_R_FO_cc`).
- `DG_BOOCHIE_TQ_ARM_R_UP` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_TQ_ARM_R_UP_cc`).
- `DG_BOOCHIE_TQ_BODYCOMP` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_TQ_BODYCOMP_cc`).
- `DG_BOOCHIE_TQ_BROW_L` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_TQ_BROW_L_cc`).
- `DG_BOOCHIE_TQ_BROW_R` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_TQ_BROW_R_cc`).
- `DG_BOOCHIE_TQ_CHAINS` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_TQ_CHAINS_cc`).
- `DG_BOOCHIE_TQ_EAR_L` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_TQ_EAR_L_cc`).
- `DG_BOOCHIE_TQ_EAR_R` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_TQ_EAR_R_cc`).
- `DG_BOOCHIE_TQ_EYES_CLOSED_L` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_TQ_EYES_CLOSED_L_cc`).
- `DG_BOOCHIE_TQ_EYES_CLOSED_R` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_TQ_EYES_CLOSED_R_cc`).
- `DG_BOOCHIE_TQ_EYES_HALF_L` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_TQ_EYES_HALF_L_cc`).
- `DG_BOOCHIE_TQ_EYES_HALF_R` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_TQ_EYES_HALF_R_cc`).
- `DG_BOOCHIE_TQ_EYES_HAPPY_L` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_TQ_EYES_HAPPY_L_cc`).
- `DG_BOOCHIE_TQ_EYES_HAPPY_R` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_TQ_EYES_HAPPY_R_cc`).
- `DG_BOOCHIE_TQ_EYES_SNEAKY_L` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_TQ_EYES_SNEAKY_L_cc`).
- `DG_BOOCHIE_TQ_EYES_SNEAKY_R` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_TQ_EYES_SNEAKY_R_cc`).
- `DG_BOOCHIE_TQ_EYES_STD_L` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_TQ_EYES_STD_L_cc`).
- `DG_BOOCHIE_TQ_EYES_STD_R` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_TQ_EYES_STD_R_cc`).
- `DG_BOOCHIE_TQ_EYES_SURPRISE_L` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_TQ_EYES_SURPRISE_L_cc`).
- `DG_BOOCHIE_TQ_EYES_SURPRISE_R` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_TQ_EYES_SURPRISE_R_cc`).
- `DG_BOOCHIE_TQ_GLASSES` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_TQ_GLASSES_cc`).
- `DG_BOOCHIE_TQ_HAND_L` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_TQ_HAND_L_cc`).
- `DG_BOOCHIE_TQ_HAND_R` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_TQ_HAND_R_cc`).
- `DG_BOOCHIE_TQ_HEAD_BASE` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_TQ_HEAD_BASE_cc`).
- `DG_BOOCHIE_TQ_JACKET_L_FRONT` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_TQ_JACKET_L_FRONT_cc`).
- `DG_BOOCHIE_TQ_JACKET_R_FRONT` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_TQ_JACKET_R_FRONT_cc`).
- `DG_BOOCHIE_TQ_LEG_L_SH` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_TQ_LEG_L_SH_cc`).
- `DG_BOOCHIE_TQ_LEG_L_TH` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_TQ_LEG_L_TH_cc`).
- `DG_BOOCHIE_TQ_LEG_R_SH` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_TQ_LEG_R_SH_cc`).
- `DG_BOOCHIE_TQ_LEG_R_TH` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_TQ_LEG_R_TH_cc`).
- `DG_BOOCHIE_TQ_MOHAWK` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_TQ_MOHAWK_cc`).
- `DG_BOOCHIE_TQ_MOUTH_01_REST` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_TQ_MOUTH_01_REST_cc`).
- `DG_BOOCHIE_TQ_MOUTH_02_BMP` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_TQ_MOUTH_02_BMP_cc`).
- `DG_BOOCHIE_TQ_MOUTH_03_P_M` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_TQ_MOUTH_03_P_M_cc`).
- `DG_BOOCHIE_TQ_MOUTH_04_N_S_T_D` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_TQ_MOUTH_04_N_S_T_D_cc`).
- `DG_BOOCHIE_TQ_MOUTH_05_F_V` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_TQ_MOUTH_05_F_V_cc`).
- `DG_BOOCHIE_TQ_MOUTH_06_O1` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_TQ_MOUTH_06_O1_cc`).
- `DG_BOOCHIE_TQ_MOUTH_07_O2` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_TQ_MOUTH_07_O2_cc`).
- `DG_BOOCHIE_TQ_MOUTH_08_U_W_Q` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_TQ_MOUTH_08_U_W_Q_cc`).
- `DG_BOOCHIE_TQ_MOUTH_09_L` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_TQ_MOUTH_09_L_cc`).
- `DG_BOOCHIE_TQ_MOUTH_10_SMILE` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_TQ_MOUTH_10_SMILE_cc`).
- `DG_BOOCHIE_TQ_NECK` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_TQ_NECK_cc`).
- `DG_BOOCHIE_TQ_SHOE_L` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_TQ_SHOE_L_cc`).
- `DG_BOOCHIE_TQ_SHOE_R` — UNUSED — square crop, superseded by clean cut (`DG_BOOCHIE_TQ_SHOE_R_cc`).
