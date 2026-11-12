# QUEZADA CHRISTOPHER — Puppet — FRONT BATCH 1 (2026-11-11)

**Status: FRONT view rig-ready, landed as Batch 1. TQ/BACK/pouch owed (Batch 2).**
42 rig pieces + blink-cycle strip + 2 Stand FX pieces; .blend v6 (42 planes);
eyes/mouth z=-0.050 fix + mouth phonemes re-centered on REST (680,315).
Reassembly IoU 0.9405 vs source sheet; joint test worst gap 0 px (18 checks).

## Files
- `pieces/front/` — 44 PNGs + manifest.json (md5 f043e3c6ffd1d95cb80ff57f536bc5b6)
  + reassembly_diff.txt. (manifest.json.orig NOT landed — pre-recenter backup.)
- `DG_QUEZADA_PUPPET.blend` (191,122 B) — v6.
- `proofs/` — final 15: stand/spin/wave/akimbo poses, mouth strip (REST/BMP/FV/O2/
  SMILE), eye strip (OPEN/HALF/CLOSED/HAPPY), gaze_right, contact_sheet.

## Eye/mouth swap — NUMERICALLY proven, NOT eye-verifiable at this resolution
Pixel diffs at the mouth/eye bboxes: mouths 15-21 px, eyes 21-25 px, gaze 52 px.
The delivered renders are 256px (face ~30px tall) and the contact-sheet 4x face
crops are too blurry to distinguish the states by eye. A higher-resolution face
proof is OWED before the swap is called eye-verified. The full-body assembly,
poses, reassembly and joint test ARE eye-verified (see stand_front + contact sheet).

## Anchors held
Septum ring; branch/twig tattoo under one eye; FULL neck tattoo + throat eye
symbol (never bare neck); dreads ALWAYS hanging in front of face over eyes;
finger lettering as the source shows it (never invented); black gothic tee with
occult eye print; stacked strapped pants + chains; platform boots. Stand
light-bodies (BLUE calm + RED-PINK rage) are separate FX pieces, not body parts.

## Owed (Batch 2)
TQ body, BACK body — Horde route EXHAUSTED (7 rounds, 20 generations, 0 usable
bodies; closest: horde/tq_body_r6a.webp + back_body_r6.webp in the lane workdir,
image-edit route next). FRONT_POUCH DONE — see Batch 3a below.

## Batch 3a — FRONT_POUCH + .blend v7 proofs (2026-11-12)
- `pieces/front/DG_QUEZADA_FRONT_POUCH.png` (46,501 B) + `manifest_pouch.json`
  (583 B): diagonal strap + hip pouch (flap + metal clasp), sketch-conditioned
  Horde generation, eye-verified on the FRONT figure and in the v7 renders.
  Caveat: NO eye emblem is visible on the pouch (flap + clasp only).
- `proofs/v7/` (10 files): stand_front_v7, stand_view1_nopouch (blank — correct,
  VIEW 1 is the empty TQ view), eyes_2_CLOSED, face closeups OPEN/CLOSED,
  pouch closeups, contact_sheet_v7. The 512px face closeups are the proof of
  record for the owed Batch 1 face proof — and they EXPOSED A DEFECT (below).
- **.blend v7 NOT LANDED — HELD. EYE-SWAP DEFECT (Batch 1, inherited by v7):**
  the 512px closeups prove the eye swap does NOT change the eyes — OPEN vs
  CLOSED eye crops are pixel-identical (same sha256). The ONLY change between
  the two closeups is a 516-px patch at the THROAT (diff bbox x229-297,
  y306-342): the CLOSED state renders two opaque white boxes bearing
  closed-eye arcs ON THE THROAT; the OPEN state also shows a white box on the
  throat (left side). Full-figure diff is 12 px at the chin/throat (y145-151),
  not at the eyes. Batch 1's "numerically proven" eye swap was wrong — the
  pixel diffs were real but at the throat, not the eyes; the 256px renders were
  too blurry to see it. Blend inspection: eye-plane origins sit at eye height
  (L (0.018, 1.532, -0.05), R (-0.034, 1.523, -0.05); neck tattoo at 1.334),
  so the defect is in mesh geometry / UVs / material assignment, not object
  placement. FIX LANE SPAWNED: repair the 8 eye planes, re-prove EVERY eye
  state (OPEN/HALF/CLOSED/HAPPY) with 512px closeups each visibly changing
  ONLY the eye band, preserve the pouch + the relative-path fix, deliver as v8.
- v7's other fix is REAL and preserved for v8: all 43 image paths re-pathed to
  relative `//pieces/front/*` (verified via bpy.data.images; landed v6 has the
  same absolute-path latent defect; the .blend is Zstandard-compressed, so raw
  grep finds no paths). Pouch driver proven: visible at VIEW 0, hidden at
  VIEW 1. v6-vs-v7 stand diff is 1,845 px, all inside the strap+pouch bbox
  (x204-291, y195-376) — FRONT otherwise untouched, Batch 1 joint test
  (worst gap 0 px, 18 checks) stands.

## No owner approval claimed. Owner verdicts the puppet himself.
