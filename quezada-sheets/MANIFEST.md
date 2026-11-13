# QUEZADA FULL SHEETS + CLEAN FLA PIECES — MANIFEST

Owner order 2026-11-12 23:07-23:08 CT (replying to the Quezada head cut proof). Two binding corrections:
(1) The FLA piece library was cut mostly from ACTION POSES (the pointing Quezada + one other
drawing, used over and over). He needs FULL SHEETS first, then pieces cut from the SHEETS
(the neutral turnaround), in DIFFERENT poses and stances — not just the same two drawings.
(2) The "head cut" proof included head + raised arm + blue flame + shoulders. That is NOT a
piece. A HEAD piece is JUST the head.

## BRANCH
`cuts/quezada-sheets` (base origin/main 74e92a51). No merge, no PR.

## CLEAN HEAD PIECES (NEW — this branch, commit 803788ed)
Cut by DIRECT ALPHA MATTING (chroma key) from the character sheet v1 head studies.
Each is JUST the head (+ dreads + neck, where the neck tattoo lives; the neck join is
covered by HIDE_NECK). No arm, no shoulders, no flame. RGBA, corners transparent,
own-eyes gated (likeness holds: septum ring, cheek crack mark, full neck tattoo with
eye symbol, dreads with beads/rings).
- `pieces/DG_QUEZADA_HEAD_FRONT_CLEAN.png` (500x420, 440,239 B) — from HEAD STUDY - FRONT.
  Alpha: 26.8% transparent, 57.5% opaque, corners 0,0,0,0. Source crop (1400,80)-(1900,500).
- `pieces/DG_QUEZADA_HEAD_PROFILE_CLEAN.png` (500x400, 391,148 B) — from HEAD STUDY - PROFILE (LEFT SIDE).
  Alpha: 32.4% transparent, 55.4% opaque, corners 0,0,0,0. Source crop (1400,570)-(1900,970).
- Proofs: `DG_QUEZADA_HEAD_FRONT_CLEAN_proof.png`, `DG_QUEZADA_HEAD_PROFILE_CLEAN_proof.png`
  (left: cut on white, right: cut on checkerboard) — in the workdir, not on the branch.

METHOD NOTE: potrace and inkscape are NOT installed on this VM (the tooling lane's apt
installs did not persist to this container — /usr/bin/inkscape and /usr/bin/potrace do not
exist). The v1 outline method also over-filled: morphological close (7x7 x2) + fill-holes
turned the fine dread strands into a solid blob (mask coverage 0.948, contour = crop
rectangle). v2 uses direct alpha matting: per-pixel distance from the pink background
palette -> soft alpha ramp (dist < 20 transparent, > 45 opaque). This preserves fine
strands and anti-aliased edges. Same raster-PNG format as the v11 pieces and the FLA
library. The Inkscape Pen/Bezier vector-outline re-cut is OWED once Inkscape is available.

## CLEAN BODY PIECES (v11 — verified, staged on this branch)
30 pieces, cut from the v11 clean T-pose (FRONT, arms out — limbs separated, ideal for
clean cuts) + a three-quarter view. Each is ONE body part, RGBA, own-eyes gated
(contact sheet read: every piece is a single part, no extras). Alpha audit: all RGBA,
transparent 15-69% (tight crops), opaque 31-85%.
- FRONT (17): TORSO, ARM_UPPER_R/L, ARM_FORE_R/L, HAND_R/L, LEG_THIGH_R/L, LEG_SHIN_R/L,
  HEAD_BASE, HAIR, BOOT_L/R, BROW_NEUTRAL_R, EYE_OPEN_R.
- THREE-QUARTER (13): TORSO, ARM_UPPER_R/L, ARM_FORE_R/L, HAND_L/R, LEG_THIGH_R/L,
  LEG_SHIN_R/L, BOOT_L/R.
- Source: `pieces/quezada/v11/` (local workdir `_guys-rigs-recut-20261111`), manifest
  `v11_manifest.json`. The v11 was the rebuild after v10.1 died (TQ open eyes did not
  render; FRONT_TORSO had a full left arm baked in). All 30 pieces PASS.
- NOTE: the v11 HEAD_BASE is a bald head (face + neck, no hair) meant to have the HAIR
  piece layered on top. The 2 new HEAD pieces above are full heads WITH hair (from the
  head studies) — use those for the FLA head, not HEAD_BASE + HAIR, unless the rig
  needs the split.
- NOTE: the v11 T-pose left wrist carries a wide black studded band that reads as the
  spiked leather wristband drift (the beaded bracelet is LOCKED; the spiked band was
  caught as a defect in v10). The v11 ARM_FORE_L / HAND_L pieces include that band.
  Flagged, not fixed here — a re-cut of the left forearm/hand from a corrected
  drawing is OWED.

## SHEETS (this branch, `sheets/`)
Built from EXISTING drawings only (no new generation — disk quota blocks it). Each sheet
is a single PNG, white background, labelled panels, title bar.
- `sheets/quezada-turnaround-provisional.png` (2100x512) — PROVISIONAL. Front = v11 T-pose
  (arms out, neutral; pink keyed to white; smaller scale than the others because it is
  wide). 3/4 = bank Q02 walk 3/4 (walking, NOT neutral — provisional). Profile = bank Q03
  walk profile (walking, NOT neutral — provisional). Back = bank Q04 stand back (neutral).
  3/4-back = OWED (no drawing exists). True neutral front / 3-4 / profile (arms at sides)
  + 3/4-back OWED — generation blocked by disk quota (see below).
- `sheets/quezada-expression.png` (1520x1288) — the 2 new clean HEAD pieces + bank Q08 laugh
  + bank Q12 head ECU + 8 v11 expression library pieces (brow/eye variants).
- `sheets/quezada-hands-feet.png` (1520x880) — v11 HAND_L/R (front + 3/4) + BOOT_L/R (front + 3/4).
- `sheets/quezada-action-poses.png` (1520x880) — bank Q01 point, Q05 arms-crossed, Q06
  summon-blue, Q07 summon-red, Q09 crouch, Q10 wave, Q11 pockets, Q02/Q03 walk.
  POSES, NOT piece sources. Pieces come from the TURNAROUND, never from action poses.

## SUPERSEDED (BAD-PIECES RULE — marked UNUSED, NOT deleted)
The pose-cut Quezada pieces in `cuts/fla-piece-library` (commit 6853ed2, DG_PIECE_LIBRARY_V001,
Quezada 124) were cut mostly from action poses (the pointing Quezada + one other drawing).
They are SUPERSEDED by the clean set on this branch (the 2 HEAD pieces + the 30 v11 pieces
+ the sheets). Do NOT use the pose-cut pieces for new rigs. They remain on their branch
for reference; do not delete them. The specific pose-cut Quezada piece IDs are in
`fla-library/MANIFEST.json` on cuts/fla-piece-library (Quezada 124 entries).

## GENERATION PLAN (for when the disk quota clears — exact grids + prompts)
The new drawings the owner ordered (more poses/stances, true neutral turnaround) could NOT
be generated: `media.generate_image` failed twice with "Disk quota exceeded (os error 122)"
(the pipeline cannot open its output spool). The system bars repeating those two calls.
When the quota clears, generate these 4 grids (condition on character sheet v1 + bank grid):
- GRID T (turnaround, piece source): 12 panels, 4x3, all NEUTRAL standing, arms relaxed at
  sides, same scale, same outfit (black eye tee, strapped cargo pants, platform boots),
  white bg, B&W manga + pink eye print, no text. Views: (1) front, (2) 3/4 front-right,
  (3) profile left, (4) back, (5) 3/4-back, (6) 3/4 front-left, (7) profile right,
  (8) front arms slightly out, (9) back arms at sides, (10) 3/4-back other side,
  (11) front full body, (12) front arms at sides.
- GRID P (new poses): 12 panels, 4x3, DIFFERENT dynamic poses. (1) running, (2) sitting
  cross-legged, (3) jumping, (4) kneeling on one knee, (5) leaning against a wall arms
  crossed, (6) reaching up one arm, (7) dancing, (8) one hand on hip, (9) crouching low,
  (10) walking, (11) arms outstretched to sides, (12) sitting knees up.
- GRID E (expressions): 12 panels, head-and-shoulders + full-face. neutral, smile, laugh,
  fierce, focused, surprised, eyes-closed, mouth open, smirk, angry, sad, wink.
- GRID H (hands/feet): 12 panels, close studies. Hands: open palm, fist, pointing, holding,
  relaxed, thumbs-up. Feet: boot front, boot side, boot back, bare foot front, bare foot
  side, boot 3/4.
After generation: crop into cells (grid method, crop only), own-eyes gate each (likeness,
no slimming, skin held, septum ring, branch mark, full neck tattoo, beaded bracelet, never
invent hand lettering), assemble into the four sheets (replacing the PROVISIONAL panels),
cut clean pieces from the TURNAROUND, stage.

## LIKENESS LOCK (binding, Quezada)
Septum ring always. Thin black branch/twig mark under one eye. FULL dark neck tattoo
wrapping the whole neck with an eye-like symbol at the throat (never a bare neck). Thick
shoulder-length dreads with locks always hanging in front of his face over his eyes.
Letters/symbols across his fingers and backs of both hands (exact letters partly unreadable
in refs — never invented). Beaded bracelet LOCKED (a drift to spiked leather wristband was
caught by owner = defect, NOT canon). Age 24, 182cm. Body thick/athletic, never slimmed.
Skin tone held (never lightened).

## WORKDIR
`~/workspace/_quezada-sheets-clean-pieces-20261112/` (CHECKPOINT.md, grids/, cells/, sheets/,
pieces/, proof/). Note: the disk quota wall (121G/150G, 81%) blocked most local writes
during this lane (Errno 122). The 2 HEAD pieces + the 4 sheets were built in /tmp (tmpfs)
and pushed to this branch via the GitHub API (in-memory base64, blobs API — no local writes).
The workdir CHECKPOINT.md may be behind the /tmp scripts; the scripts are /tmp/cut_clean_head_v2.py,
/tmp/build_sheets_v2.py, /tmp/push_head_pieces.sh. When the quota clears, copy the /tmp
deliverables + scripts into the workdir and re-sync the checkpoint.
