# CUT 001R — Tammy puppet cut (4s, 24fps, on twos)
Status: STEP 1 DONE (2026-11-11) — 10 pieces separated + verified. STEP 2 NEXT — puppet build.
Source figure: designs/tammy-figure-fullbody-v1.png (owner-approved full-body completion; her v4-sheet figure + generated legs).
Rig: branch rig/template-v1 (DG_PUPPET_TEMPLATE.blend, 37 bones, mouth/eye swap libraries).
Pieces separated by separate_pieces.py (measured blue-hair mask + anatomical zones, precedence order, full-canvas):
[x] hair_back (86,488 px) [x] hair_front (16,101) [x] head = face oval + neck + choker (60,722)
[x] torso/dress + pendant (324,078) [x] armL sleeve+hand (139,531) [x] armR_tablet combined (127,888)
[x] legs_L (104,854) [x] legs_R (118,578) [x] boots_L (87,784) [x] boots_R (85,521)
VERIFIED: coverage 1.0000 (every figure px claimed once); reassembly vs original mean abs diff 0.12
(1.1% of px differ >8, all at softened seams); head-zone contact sheet eye-checked by parent:
head piece is clean (face/choker/pendant), bangs+front locks in hair_front, crown+falls in hair_back,
pale underside hair strand correctly routed to hair_back on the fix pass.
HONEST LIMITS for the rig step: (a) eyes/mouth swap sets are NOT separate pieces yet — they get drawn
from the head piece during the puppet build (template swap system); (b) armR+tablet is ONE piece
(her arm is behind the tablet in the source; they move together in this cut); (c) crown hair sits in
hair_back, so head turns stay subtle in this cut (rotation + hair_front sway carries it).
Then: puppet build -> genga (6 keys) -> douga (48 drawings on twos) -> bg plate (2 parallax layers)
-> fx layer (sparkles/petals on threes) -> composite 96 frames -> MP4 + 48-drawing contact sheet + count card.
Owner verdict on this cut gates CUT 002.

## OWNER REJECTION + REDRAW ORDER (2026-11-11 08:42 CT)
The step-1 geometric-mask separation is REJECTED by the owner: the head is a visible oval mask-cut,
limbs split by straight lines — "circular and square crops that don't follow the outlines on the
character... not industry standard." Only the hair separation read acceptably (color-keyed to her
actual hair outline). The pieces/ set is SUPERSEDED. Puppet renders built on them are void.
REDRAW LANE LAUNCHED (same day): every piece REDRAWN as a complete production drawing with anatomy
outlines + overlap under neighbors (rig standard), incl. featureless face base + drawn eye/mouth swap
libraries. Gate before anything reaches the owner: tight-crop piece sheet + reassembly vs source +
joint-gap test at +-8 deg, all eye-checked. See REDRAW-CHECKPOINT.md.
LESSON (standing): reassembly math (coverage/diff) does NOT make a separation good. A piece is only
good if its drawn outline follows the character. Never present mask-cut pieces as production pieces.

## CLEAN-CUT RE-CUT — UNUSED ENTRIES (lane _pieces-recut-clean-20261114/tammy, 2026-11-14)
Owner order 2026-11-14 ~16:13 CT: all puppet pieces are square-cropped, none cut cleanly. NEVER square
crops — every piece must be clean cut around the outlines. The square-cropped pieces below are marked
UNUSED and superseded by clean-cut versions (same name + `_cc` suffix, staged beside the original).
Files are NOT deleted. Gate: each `_cc` was composited over magenta and own-eyes checked (no square
edges, outline follows the silhouette, correct part, no missing chunks, no halo); the 10 v1 `_cc`
reassemble EXACTLY to the source figure (alpha diff 0 px, RGB equal where opaque).
Re-cut scripts + gate sheets: ~/workspace/_pieces-recut-clean-20261114/tammy/ (recut_v1d.py v5,
recut_v1e.py v6, recut_v1g.py v8 post-process; magenta_cc_v1.png, magenta_cc_kit.png, reassembly_cc.png).
- UNUSED pieces/pieces-v2 (19):
  - pieces/tammy-head.png — square crop, superseded by clean cut (tammy-head_cc.png)
  - pieces/tammy-hair_front.png — square crop, superseded by clean cut (tammy-hair_front_cc.png)
  - pieces/tammy-hair_back.png — square crop, superseded by clean cut (tammy-hair_back_cc.png)
  - pieces/tammy-torso.png — square crop, superseded by clean cut (tammy-torso_cc.png)
  - pieces/tammy-armL.png — square crop, superseded by clean cut (tammy-armL_cc.png)
  - pieces/tammy-armR_tablet.png — square crop, superseded by clean cut (tammy-armR_tablet_cc.png)
  - pieces/tammy-legs_L.png — square crop, superseded by clean cut (tammy-legs_L_cc.png)
  - pieces/tammy-legs_R.png — square crop, superseded by clean cut (tammy-legs_R_cc.png)
  - pieces/tammy-boots_L.png — square crop, superseded by clean cut (tammy-boots_L_cc.png)
  - pieces/tammy-boots_R.png — square crop, superseded by clean cut (tammy-boots_R_cc.png)
  - pieces/contact-head-zone.png — superseded documentation (contact sheet, not a piece); do NOT re-cut as a piece
  - pieces/contact-pieces.png — superseded documentation (contact sheet, not a piece); do NOT re-cut as a piece
  - pieces-v2/kit/head_front.png — square crop / stray sheet-label text in crop, superseded by clean cut (head_front_cc.png)
  - pieces-v2/kit/head_front_bare.png — square crop / stray sparkle star in crop, superseded by clean cut (head_front_bare_cc.png)
  - pieces-v2/kit/hair_back_cobalt.png — square crop / stray sliver of adjacent drape in crop, superseded by clean cut (hair_back_cobalt_cc.png)
  - pieces-v2/kit/mouth_Closed.png — square crop / stray black "U" fragment in crop, superseded by clean cut (mouth_Closed_cc.png)
  - pieces-v2/pieces-kit/DG_TAMMY_KIT_FRONT_HEADBASE.png — square crop / stray sparkle, superseded by clean cut (DG_TAMMY_KIT_FRONT_HEADBASE_cc.png)
  - pieces-v2/pieces-kit/DG_TAMMY_KIT_FRONT_HAIRBACK_COBALT.png — square crop / stray sliver, superseded by clean cut (DG_TAMMY_KIT_FRONT_HAIRBACK_COBALT_cc.png)
  - pieces-v2/pieces-kit/DG_TAMMY_KIT_FRONT_MOUTH_CLOSED.png — square crop / stray "U", superseded by clean cut (DG_TAMMY_KIT_FRONT_MOUTH_CLOSED_cc.png)
- NOT UNUSED — pieces-v2/gen/*.webp (7 source sheets): retained as re-cut sources, not pieces.
- STAY IN USE (34, passed the magenta gate): kit 16 (brows, eyes x4, hair_back crimson/jet, hair_front x3, mouth A/E/I/O/U/Smirk) + pieces-kit 18 (BROWS x3, EYES x4, HAIRBACK CRIMSON/JET, HAIRFRONT x3, MOUTH A/E/I/O/U/SMIRK). mouths.png strip = documentation, stays as reference.
- RE-CUT COUNT: 17 _cc files (v1 10 + kit 4 + pieces-kit 3), all gated PASS. V1 source: designs/tammy-figure-fullbody-v1.png. Kit source: designs/tammy-rigkit-baseheads-hair-OWNER-20261111.jpg. Pieces-kit derived from the kit _cc with build_kit.py placement math (registration preserved).
- NOTE (EARRING-LAW FLAG, not this lane to fix): head_front_bare_cc.png + HEADBASE_cc.png carry double-hoop earrings — the owner rig-kit sheet's Front Head itself draws hoop earrings on all four base heads, so the hoops come from the source art; the _cc re-cuts preserve the source as-is (cut fix only). Earring disposition belongs to the parent/rebuild lane.
