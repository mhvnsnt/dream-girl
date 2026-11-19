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

## TQ + BACK pieces (2026-11-12) — LANDED
- `pieces/tq/` (36 files, 1,524,493 B): 33 pieces — HAIR, HEAD_BASE,
  EYES_OPEN/HALF/CLOSED/HAPPY + blink strip, BROW, EAR, MOUTH_REST
  (extracted) + BMP/NS/FV/O1/O2/UW/L/A/SMILE (drawn in-style, labeled drawn —
  FRONT precedent), NECK_TATTOO, TORSO, arms/hands/legs/boots L/R +
  manifest.json + reassembly.png + reassembly_diff.txt.
  Reassembly IoU **0.9566, 0 px missing** (+3 px dilation halo, same class
  as FRONT's 0.9405).
- `pieces/back/` (18 files, 1,770,915 B): 15 pieces — HAIR (main mass +
  swept strand), HEAD_BASE (skin head, no face), TORSO, arms/hands/legs/
  boots L/R + manifest.json + reassembly.png + reassembly_diff.txt.
  Reassembly IoU **0.9642, 1 px missing**.
- `sources/tq_builtin_e1.webp` (108,812 B) + `sources/back_builtin_e2.webp`
  (156,042 B): the ACCEPTED bodies (image-edit route — see route note).
  `proofs/tq-back/`: tq_proof_trio.png, back_proof_trio.png (accepted |
  reassembly | diff — no red in either), tq_head_pieces.png (eye/mouth strip).
- ROUTE (Horde exhausted 20 gens / 0 usable; do not re-burn): Qwen-Image-Edit
  Space AppErrors server-side (3 attempts); prithivMLmods Qwen-Image-Edit-2511
  hit the anonymous ZeroGPU quota wall (official Kontext + all running edit
  Spaces are zero-a10g, rest PAUSED — HF-token auth is an owner decision, not
  taken); Gemini connector 403 key dead (reconnect needs the owner). The
  built-in `media.generate_image` edit route WORKED — both bodies in 3 calls.
  (Also flagged: gemini_edit.py's sys.path insert points at a moved
  templates/skill/bin — stale path, NOT edited, for the connector owner.)
- **⚠️ TQ ANCHOR DEVIATION (disclosed, inherited from r6a): dreads are TIED
  UP in a topknot/ponytail in the TQ body, NOT hanging in front of the face
  over the eyes** (a few strands fall over the forehead; the bulk is tied).
  The anchor says dreads ALWAYS hang over the eyes. Landed as-is with this
  disclosed — owner verdicts.
- Other residuals: TQ eye half-lidded looking down; tiny white marks on the
  thigh-pouch flap; BACK ground-shadow wedge excluded at extraction (shadow
  is not a body part); teal dread beads kept on BACK; HEAD_BASE inpaint
  rectangles visible only when the head base is viewed alone (fully covered
  by swap pieces in reassembly); TQ hanging-arm pieces are the visible sleeve
  sliver + hand (arm ~90% occluded in TQ); BACK BOOT_R carries a ~15x20 px
  left-shin sliver at its top-left corner (within the overlap logic); TQ
  EYES_OPEN/MOUTH_REST carry dreadlock strips (covered by HAIR, pasted last).
  The leg gap is diagonal (measured row runs — a vertical split cut through
  the left boot in v1, IoU 0.8549, fixed by measurement). Segmentation note:
  a dist-60 pinkness test eats pale skin (face/hand holes); flood-fill is the
  correct method here.

## Still owed (superseded by v9 below — v8 build is DONE)
~~.blend v8 build with TQ/BACK views (VIEW 1/2) + bone mapping from the
manifests' placed coords, the joint test, and Blender pose proofs.~~ — done in v9. (The
eye-fix lane owns the .blend right now — the views build follows once v8
eye repair lands; do NOT build a second .blend in parallel.) The v7 blend is
still HELD on the eye-swap defect (see Batch 3a above).

## v8 eye fix — PROVEN, but the blend is STILL HELD (mouth box found, 2026-11-12)
- `proofs/v8/` (7 files): v8_face_OPEN/HALF/CLOSED/HAPPY + v8_stand_OPEN/
  CLOSED + mouth-box-on-chest_2x.png (coordinator diagnostic crop).
- EYE FIX PROVEN (coordinator's own diffs, threshold 30): CLOSED vs OPEN
  1,701 px, bbox x190-323, y189-218 — eye band only; HALF vs OPEN 122 px,
  same band; HAPPY vs OPEN 1,769 px, same band; stand CLOSED vs OPEN 84 px
  at the eye band only. Throat OPEN vs CLOSED pixel-identical (same sha256)
  — zero white boxes. The eyes visibly change in every state; the throat is
  clean. Root cause (eye lane, proven three ways): Batch 1's eye centers
  (668,232)/(703,238) sat at the figure's NECK — the "iris" measured at
  (690,238) is the throat-eye tattoo. True eyes L(650,137), R(712,137).
  Fix: re-cropped true eye boxes with real alpha (the 8 eye PNGs were 100%
  opaque), moved eye.L/eye.R parent bones, resized meshes 48x24. 43/43
  images still relative; pouch driver intact; joint test stands.
- **🚨 BUT THE BLEND IS STILL HELD — MOUTH BOX FOUND. All head pieces share
  Batch 1's ~100px-low error. The coordinator's 2x neck/chest crop of
  v8_face_OPEN (`proofs/v8/mouth-box-on-chest_2x.png`) shows a WHITE
  RECTANGLE on the chest (over the tee print, below the collar) containing
  the lips — the MOUTH_REST plane, opaque and ~100px too low (mouth y315 vs
  true ~182). The mouth swap would change the chest box, not the lips on the
  face (which are baked into HAIR_FRONT) — the same defect class as the
  eyes. Per the eye lane's coordinate analysis, brows (y220/226 vs ~120),
  ears (y245 vs ~150) and neck tattoo (y365 vs ~220) share the error and
  MOUTH_REST + BROW_L/R PNGs are also fully opaque — NOT yet render-proven,
  to be verified by the v9 lane. HEAD_BASE also carries leftover eye
  fragments (its inpaint boxes were the wrong boxes too) and needs
  re-inpainting from the true eye boxes.**
- **v9 lane spawned: head realignment (mouth/brows/ears/neck-tattoo +
  HEAD_BASE re-inpaint, same method as the eye fix, re-prove EVERY mouth and
  brow state with diff bboxes at the mouth/brows) + TQ/BACK views build
  (VIEW 1/2 + bone mapping + joint test + Blender pose proofs) in one lane,
  from the local v8 blend. The v8 blend + v8 eye PNGs stay LOCAL until v9
  lands — do not present v8 as the puppet.**

## No owner approval claimed. Owner verdicts the puppet himself.

## v9 — HEAD REALIGNMENT + TQ/BACK VIEWS — LANDED (2026-11-12)
`DG_QUEZADA_PUPPET.blend` v9 (274,275 B, md5 d1387d5533515cf96c17bbf51817085b):
37 bones (template-v1 `DG_RIG`), 93 mesh objects, 90 images, all relative
`//pieces/...` paths; pouch driver intact (2 drivers on
DG_QUEZADA_FRONT_POUCH). The v8 blend is SUPERSEDED — v9 is the puppet.

### Part 1 — head realignment (the mouth-box fix)
Batch 1's study boxes were ~100px too low for EVERY head piece (same error
class as the v8 eye fix). Re-cropped with real alpha (tight skin-key + 4px
feather), moved parent bones + resized meshes, re-inpainted HEAD_BASE from the
true eye boxes. New: MOUTH_REST 75x16 @ (641,176); 9 phonemes redrawn 91x32
(A/BMP/FV/L/NS/O1/O2/SMILE/UW); BROW_L 51x13 / BROW_R 54x13; EAR_L/R 36x52;
NECK_TATTOO moved to (642,200). Front manifest.json updated with the v9
coords (44 pieces).

### Part 2 — TQ/BACK views
32 TQ + 15 BACK planes added, parented to the PUPPET root (identity,
world-positioned from the view manifests' placed coords — the single bone
set is FRONT-posed, so bone-parenting would displace the different-pose
TQ/BACK bodies; same as FRONT FX + Ozzie static precedent). VIEW-gated
(+EYES/MOUTH terms for TQ swaps). Placement err ≤0.0000. Visibility drivers
verified on the evaluated depsgraph: VIEW 0 → 26 FRONT + 2 FX; VIEW 1 →
20 TQ; VIEW 2 → 15 BACK; zero wrong-view planes.

### Proofs — `proofs/v9/` (22 files, 512px)
- 10 mouth states (ortho 0.35 true face fills), 4 eye states, 3 neck crops,
  FRONT/TQ/BACK stands, TQ swap, BACK spin40.
- COORDINATOR EYE-GATE (own diffs, threshold 30 — NOT the lane's numbers):
  mouths vs REST — BMP 2,804 / NS 3,305 / FV 3,208 / O1 4,060 / O2 7,273 /
  UW 4,281 / L 4,354 / A 7,369 / SMILE 2,800 px, ALL bbox x169–336, y364–433
  = mouth band ONLY; bottom band y450–512 = 0 px in every state (the old
  chest-box zone is clean). Eyes vs OPEN — HALF 718 / CLOSED 7,898 / HAPPY
  7,899 px, ALL bbox x138–377, y269–321 = eye band only. EYES_OPEN vs
  MOUTH_REST (same state) = 0 px. Neck REST vs O2 vs EYES_CLOSED =
  pixel-identical (0 px) — **the v8 mouth box on the chest is GONE**.
  Throat and chest clean in every state. FRONT v9 vs v8 stand diff: 109 px,
  face only (the head realignment itself). TQ swap diff vs TQ stand: 195 px,
  face only. Own-eyes: O2 mouth reads as an open mouth ON the face; CLOSED
  eyes read as closed eyes ON the face; FRONT stand (pouch + both Stand FX)
  matches v8; TQ stand coherent 3/4; BACK stand coherent.
- Reassembly silhouette (alpha-aware warp, thr-10): TQ missing 0.44% /
  extra 1.92% halo; BACK missing 0.35% / extra 1.68% — boundary-AA scale.
  Joint test (art-overlap centroids): TQ worst 93%; BACK 10/12 at 100%.

### Residuals — disclosed, not hidden
- FV + L phoneme arcs dip slightly below the lip line (inherited Batch 1
  drawn geometry) — reads fine, left as-is.
- BACK shoulder_L joint disc 20%: thin hanging-arm sliver (~5px wide at
  render scale); the 9x9 disc straddles it — reassembly shows the same
  arrangement, render matches reassembly.
- BACK hip_L has NO art overlap between TORSO and LEG_THIGH_L in the landed
  pieces themselves (44.6 frame-px gap, L thigh tucks under THIGH_R's art) —
  not a blend defect; render matches reassembly there.
- **Coordinator eye-gate note: thin 1px grey hairline seams are visible on
  the BACK torso in the stand render (T-shaped at the shoulder/center) —
  background showing between adjacent BACK planes. FRONT and TQ stands are
  clean. Quantified by the lane's reassembly missing 0.35%. Cosmetic.**
- Render colours are EEVEE/AgX-washed vs the raw reassembly (pale skin
  renders near the grey bg) — same pipeline as v8, not a v9 regression;
  placement is proved by silhouette + joints + eyes, not raw RGB.
- Brows/ears/neck are static planes (no driver states) — covered by their
  visibility/correctness in all 14 face closeups + the face-only FRONT diff.
- TQ dreads-tied-up deviation (from the TQ/BACK landing above) still stands.

### Still owed (after v9)
Nothing blocks the puppet: FRONT + TQ + BACK views are all rigged with
proven swaps. Follow-ons, not blockers: TQ-body generative completion was
already done via the image-edit route (the accepted bodies ARE the TQ/BACK
pieces); a hand-traced BACK torso seam fix (the hairline seams above);
proper BACK hip overlap if the owner wants the gap closed.

## Clean-cut re-cuts — square-crop originals marked UNUSED (2026-11-14, lane `_pieces-recut-clean-20261114/quezada/`)
Owner order 2026-11-14 ~16:13 CT: NEVER square crops — every piece must be
clean cut around the outlines. The 34 originals below are UNUSED (square
crop, superseded by clean cut). NOT deleted. Each has a `_cc` clean-cut
replacement beside it in the same view folder — EXCEPT FRONT_HAIR_SIDE_R
(no hair in its box; see below). The `_cc` pieces are staged, NOT merged
into the .blend (the rebuild lane 56c1ed77 owns the v10 rebuild; the .blend
v9 still references the originals until the rebuild lands).
Gate: every `_cc` composited over magenta and eye-checked — no square
edges, outline follows the silhouette, correct part, no missing chunks,
no halo. Full contact sheet: `~/workspace/_pieces-recut-clean-20261114/quezada/gate_all_cc.png`
(per-view sheets: gate_front_cc_v2.png, gate_tq_cc_v1.png, gate_back_cc_v1.png).
Inventory: 95 Quezada pieces; 34 addressed; 33 `_cc` staged; 34 UNUSED.

### FRONT (15 `_cc`, all PASS)
- `DG_QUEZADA_FRONT_BROW_L` / `BROW_R` — ink-only re-cut (thresh 120).
  BROW_R note: right edge touches the box — the stroke may be truncated
  by the 54px box; check against the head-study panel if it matters.
- `DG_QUEZADA_FRONT_EAR_L` / `EAR_R` — seed-enclosed, dread strips dropped.
- `DG_QUEZADA_FRONT_EYES_L_OPEN` / `EYES_L_HALF` / `EYES_R_OPEN` /
  `EYES_R_HALF` — ink-only re-cut (thresh 120, grey wash dropped).
- `DG_QUEZADA_FRONT_EYES_BLINK_CYCLE` — rebuilt from the re-cut L-eye inks.
- `DG_QUEZADA_FRONT_HEAD_BASE` — face-skin comps union (forehead+cheeks+
  chin+neck) + 3x3 closing + fill holes; dreads excluded (HAIR covers them).
- `DG_QUEZADA_FRONT_MOUTH_REST` — ink-only re-cut (thin lip line).
- `DG_QUEZADA_FRONT_NECK_TATTOO` — ink-only re-cut.
- `DG_QUEZADA_FRONT_TORSO` — **NO ARMS (tee + pants only)**; FX-free
  silhouette minus arm-skin. The baked-in left arm is REMOVED — arms are
  separate pieces. Shared with rebuild lane 56c1ed77: use this clean torso
  instead of making its own.
- `DG_QUEZADA_FRONT_HAND_L` — **CORRECTED BOX (798,617,79,113)** (was
  (776,711,79,113) — that box held only fingertips + pants). The real hand
  is at y617-730. The rebuild lane must reposition the plane to the new
  coords; the `_cc` keeps the same 79x113 size.
- `DG_QUEZADA_FRONT_HAIR_SIDE_L` — dread strand tips only (2-3 tips;
  hand outline + sleeve folds excluded). Small but real hair content.
- `DG_QUEZADA_FRONT_HAIR_SIDE_R` — **UNUSED, NO `_cc` STAGED.** Its box
  (781,248,63,256) holds the raised-arm sleeve + white cuff — NO dread
  strands (the right side dreads are occluded by the sleeve; they live in
  HAIR_FRONT). The rebuild lane decides whether a SIDE_R hair piece is
  needed at all. The v1 `_cc` (sleeve-fold fragments) was removed.

### TQ (12 `_cc`, all PASS)
- `DG_QUEZADA_TQ_BROW` / `TQ_EAR` / `TQ_EYES_OPEN` / `TQ_EYES_HALF` /
  `TQ_EYES_CLOSED` / `TQ_EYES_HAPPY` / `TQ_MOUTH_REST` /
  `TQ_NECK_TATTOO` — ink-only re-cuts from the TQ body (thresh 140, tan
  skin). CLOSED/HAPPY derived from the re-cut OPEN ink (bottom-lid line /
  top-lid arc); HALF derived as the bottom 45% of the OPEN ink band.
  EAR: dread bar on the right edge dropped. MOUTH_REST: dread bar on the
  right dropped.
- `DG_QUEZADA_TQ_EYES_BLINK_CYCLE` — rebuilt from the re-cut TQ eye inks.
- `DG_QUEZADA_TQ_ARM_FORE_L` / `TQ_ARM_FORE_R` / `TQ_ARM_UPPER_R` —
  silhouette∩box re-cuts (raised fist + hanging forearm).

### BACK (6 `_cc`, all PASS)
- `DG_QUEZADA_BACK_LEG_THIGH_L` / `LEG_THIGH_R` / `LEG_SHIN_L` /
  `LEG_SHIN_R` — silhouette∩box + per-row L/R gap split (overlap x471-489,
  split at the measured gap or gap_x=480). SHIN_R: the pale bg wedge
  between the legs (an enclosed bg pocket the silhouette had filled as a
  hole) is excluded by pink-bg colour mask.
- `DG_QUEZADA_BACK_ARM_FORE_L` / `BACK_HAND_R` — silhouette∩box re-cuts
  (hanging arm + hand with bracelets).

### Sources (per piece, in `recut_log.json`)
- FRONT body/torso/hand/hair: v1 webp sheet
  (`designs/media-generation-quezada-character-sheet-v1-0-2cb9ada8-...webp`).
- FRONT head features (eyes/brows/ears/mouth/neck/head-base RGB): current
  v9 piece RGB (head-study panel renderings) — re-segmented, not trimmed.
- TQ: `sources/tq_builtin_e1.webp` (1120x2016). BACK:
  `sources/back_builtin_e2.webp` (1168x2112).
- Silhouettes: `sil_front_fx.png` (FX-free), `sil_tq.png`, `sil_back.png`
  (BACK ground-shadow wedge excluded — verified on the overlay).
