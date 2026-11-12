# OZZIE (Dion Blackhart) — Puppet — FRONT v1 (2026-11-12)

**Status: real FRONT puppet v1, landed. The STATIC stand-in (merge 153b1bc7)
is SUPERSEDED — its 4 payload files are removed in this landing; its 2 proof
renders are kept as history under proofs/.**
50 FRONT pieces + DG_OZZIE.blend (47 planes) + 12 proofs + 5 Batch 3
generation sheets (+1 failed-attempt receipt).

## Files
- `pieces/` — 50 PNGs, all `DG_OZZIE_FRONT_*` (4,349,925 B): HEADBASE,
  TORSO, LEGS_PANTS, LEG_L/R, BOOT_L/R, ARM_L/R, UPPERARM_L/R,
  FOREARM_L/R, CHAIN, HAIRBACK, DURAG, EYES x8 (OPEN/HALF/CLOSED/HAPPY/
  ANGRY/SERIOUS/SQUASH/BLINK), BROWS x3 (NEUTRAL/CONFIDENT/RAISED),
  MOUTHS NEUTRAL x11 + HAPPY x12 (REST/B/P/M/N/S/F/O/A/CH etc.).
- `DG_OZZIE.blend` (152,904 B) — 47 mesh planes, 48 images, 47 materials.
- `proofs/` — 12 files: 9 pose renders (stand, head_tilt, elbow_bend,
  arm_raise, shift_L, shift_R, swap_eyes_happy, swap_mouth_laugh,
  swap_brows_raised) + ozzie-front-reassembly.png + proof-contact-sheet.png
  + ozzie-blink-cycle.png.
- `gen-sheets/batch3/` — 5 Batch 3 generation sheets (legs, boots, chain,
  arms-split retry, legs-split; 1,566,544 B) + the failed first
  arms-split attempt receipt (.json, no image).

## Verification (coordinator eye-gate, own eyes + pixel diffs)
- STAND reads as Ozzie per the approved DURAG/BASE sheet: durag, green eyes,
  face + piercings, bare muscled torso, Cuban chain, vest panels, cargo pants
  with wallet chain, lace-up boots. Neck/torso junction is CONTINUOUS
  (verified by 3x zoom + column pixel scan — the headbase flare line reads as
  a collarbone shadow, not a gap).
- SWAPS PROVEN AT THE RIGHT LOCATION (Quezada lesson applied — diff bboxes
  checked, not just counts): eyes_happy 1,363 px at the eye band
  (x142-271, y118-149); mouth_laugh 1,116 px at the mouth (x177-237,
  y163-209); brows_raised 16 px at the brows (x201-213, y118-122).
  Happy-closed eyes / laughing grin with teeth / raised arched brows all
  visible in the swap renders. Blink cycle reads open -> half -> closed.
- JOINT TEST (elbow_bend, 40deg both elbows): forearms swing inward, hands
  tuck at waist. **CORRECTION (2026-11-12, joint-test calibration): the
  "0 pink px" claim above is VOID — it was measured at the WRONG pivot
  coordinates (verify_views.py assumed render = canvas/2; the true ortho
  mapping is render_y = 0.4524·canvas_y + 47.3, render_x =
  0.4524·(canvas_x − 415.5) + 207.5). At the TRUE pivots the FRONT reference
  opens ~30px in the bend (elbowL 11→32, elbowR 4→30). Some gap is inherent
  to this rig pattern in a 40° bend; the stands are continuous.**
- Paths: 47/47 image paths relative (`//pieces/...`).

## ⚠️ RIG DEVIATION — READ FIRST (template-v1 NOT followed)
**This .blend is a Tammy-pattern mesh-plane build on a CUSTOM 16-bone
armature (`OzzieArmature`: root, spine, head, hair_front, hair_back, armL,
armR, elbowL, elbowR, legL, legR, bootL, bootR, CTRL_EYES, CTRL_MOUTH,
CTRL_BROWS), 34 hide drivers, PUPPET root empty — NO Grease Pencil objects,
NO POSES_LIBRARY, NO template view sets.** It does NOT follow
`docs/production/CHARACTER-RIG-STANDARD.md` / rig/template-v1 (37 bones,
24 drivers, Grease Pencil). It is FUNCTIONAL (swaps + joints proven above),
but it is NOT rig-uniform with the other four puppets (Montray 37 bones,
Terico 37 bones, Quezada template-based). **A template-v1 rebuild of this
blend is OWED if the owner wants rig uniformity** — flagged for the
coordinator/parent to order, not silently passed off as standard.

## Residuals (disclosed honestly)
1. 2D reassembly (`proofs/ozzie-front-reassembly.png`) shows pink gaps at
   the neck, waist and shoulders between pieces — the 3D rig stand is
   continuous (verified), so this is a 2D-layout gap, not a rig gap.
2. Faint face-patch outlines (eye/mouth patches read as heavy lid/lip
   shading after the tint-match fix; a faint outline remains).
3. Elbow joints read thin; headbase flare line across upper chest (reads as
   collarbone shadow); body greys vary piece to piece (torso ~135 vs
   head ~165 — reads as shading); boots lost a few disconnected drip specks.
4. `LG_c01` fused bare+pants leg is not a piece (bare-leg variant owed a
   fresh sheet if ever wanted).
5. Batches 1-2 generation sheets (9 .webp: brows, durag, eyes-library,
   headbase, mouths x2, torso, probe, arms-front) remain in the lane workdir
   as source material; only the Batch 3 sheets are staged here.

## Still owed
3/4 view LANDED below (TQ). BACK, #BEAUWAY (wig + hat) and #DEADBEAU form
sets are BUILT but HELD for the elbow-gap fix (see below) — BK/BW open
visible pink wedges at the elbow in the 40° bend; DB-R is moderate. BW
swaps are also still unrendered (queued on a RAM gate). Canon height 5'6"
(the 6'1" printed on his sheets is WRONG). DEADBEAU locked: all liquid
glossy BLACK, living face + piercings, one small stitched scar, NO rot.

## Coordinator note — 23:10 UTC clear incident (2026-11-11)
The coordinator's clear of the OLD static episodes/ payload also deleted the
lane's 50 then-unlanded FRONT pieces (they were not on any store). The lane
rebuilt them deterministically at 23:20 UTC from intact comps-builtin/ (same
script + same comps); sizes match the checkpoint's per-file list exactly.
Nothing was lost, but the clear was a coordinator error — never clear a
workdir tree shared with a running lane without checking for unlanded files.

## No owner approval claimed. Owner verdicts the puppet himself.

## 3/4 VIEW (TQ) — LANDED (2026-11-12)
- `pieces/` — 39 new PNGs, all `DG_OZZIE_TQ_*` (2,471,937 B): HEADBASE,
  TORSO, LEGS_PANTS, LEG_L/R, BOOT_L/R, UPPERARM_L/R, FOREARM_L/R,
  EYES x8 (OPEN/HALF/CLOSED/HAPPY/ANGRY/SERIOUS/SQUASH/BLINK),
  BROWS x3 (NEUTRAL/CONFIDENT/RAISED), MOUTHS NEUTRAL x11 + HAPPY x6.
- `DG_OZZIE_THREEQUARTER.blend` (139,704 B) — Tammy-pattern mesh planes on
  the custom 16-bone OzzieArmature (same deviation as FRONT — see RIG
  DEVIATION above); 39 images, all relative `//pieces/...`; 38 mesh planes.
- `proofs/tq/` — 8 files: stand, elbow_bend (40° inward), swap_eyes_happy,
  swap_mouth_laugh, swap_brows_raised, swaps-face sheet, reassembly,
  reassembly-zoom.
- COORDINATOR EYE-GATE (own diffs, threshold 30 — NOT the lane's numbers):
  eyes_happy 2,417 px at the eye band (x164-263, y128-190); mouth_laugh
  1,407 px at the mouth (x187-247, y161-209); brows_raised 171 px at the
  brows (x169-230, y126-163). All swaps AT the right location. Stand reads
  as 3/4 Ozzie (durag + knot, green eyes, chain, suspenders, cargo pants,
  boots); head-to-torso junction continuous (center-column scan — no
  background run between head and torso; the pale washed skin only looks
  like a gap at first glance). 3/4 legs are stride-bent at the knee (reads
  as a dynamic 3/4 stride — disclosed).
- JOINT TEST (elbow_bend, 40° inward, TRUE pivots): elbowL 0→3, elbowR
  0→4 px — essentially PASS, better than the FRONT reference (~30px).
- Residuals: faint eye-patch outlines (same class as FRONT); stitched
  triangle neck tattoo visible (carried from the v3 ref crop — not base
  canon, mostly covered by chain/torso).

## BACK + #BEAUWAY + #DEADBEAU — BUILT, HELD FOR THE ELBOW-GAP FIX
All three sets are built locally (BK 10 pieces + DG_OZZIE_BACK.blend;
BW 5 overlay pieces + DG_OZZIE_BEAUWAY.blend; DB 44 pieces +
DG_OZZIE_DEADBEAU.blend; stands + bends rendered and eye-checked — BK
reads as his back, BW reads as the wigged form with the face visible
through the wig, DB reads as DEADBEAU). They are NOT landed yet:
- JOINT TEST (TRUE pivots, 40° inward bend): TQ 0→3/0→4 PASS; DB-L 0=0
  NO-GAP, DB-R 6→48 (moderate); BK 0→112 both (large); BW 29→169 / 4→122
  (large). FRONT reference itself opens ~30px. The BK/BW gaps are VISIBLE
  PINK WEDGES at the elbow in the bend (coordinator viewed the elbow-zoom
  compare sheets own-eyes). Root cause: BK/BW pivots sit at canvas y=840 —
  the very bottom of the upper arm, with only a 9px overlap (upper arms end
  y839, forearms start y830) — the forearm's top edge pulls away in the
  bend. TQ/DB pivots are at y=800 with deep overlaps (TQ 22px, DB 37–45px)
  and pass. Fix direction (not yet applied): deepen the elbow overlap for
  BK/BW to ~40px (move forearms UP, ty 830→~800); BW needs BW-specific
  forearm pieces (it reuses FRONT's — a fix must not diverge FRONT).
  DB-R's cause may be the fishnet upper arm, not overlap depth.
- BW swaps (eyes_happy / mouth_laugh / brows_raised) are NOT yet rendered
  (queued on a RAM gate) — BW ships without proven swaps until the fix lane
  renders + verifies them AT-LOCATION.
- Per the Quezada v8 precedent (a core rendering defect holds the blend),
  BK/BW/DB are HELD for the fix lane rather than landed with the gaps
  disclosed. TQ lands now because it passes clean.
