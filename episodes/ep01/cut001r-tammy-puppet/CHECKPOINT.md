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
