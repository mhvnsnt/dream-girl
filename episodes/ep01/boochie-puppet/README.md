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
