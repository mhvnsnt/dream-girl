# CUT 101 v4 — notes (GENGA KEY SET)

Dream Girl EP01, CUT 101 — QUEZADA, MORNING. Board: `episodes/ep01/storyboard-e-konte-v1.md`
§ CUT 101 (P-016 / P-017). 20 s, 480 f, 24 fps, 1920×1080, twos, Stand on threes.

## What this version is

The **genga (key-drawing) set** for the official-sheet redo: **8 distinct drawings**,
each separately generated with the official sheet as likeness-only reference
(built-in generation — the route that went 7/7 on Act 3). Every key is a newly
drawn pose, not a transform of another key. This is NOT a finished cut: there is
no mp4 yet, and assembling one from 8 keys would be a slideshow, which is banned
as episode content. The douga (in-between) set is the next step (see below).

## The 8 keys (all eye-gated at zoom vs the official sheet)

| Key | Frame | Beat | Gate |
|-----|-------|------|------|
| K1 | f001 | Wake / rest, arms hanging, head turning to mirror | PASS |
| K2 | f048 | Arm JUST leaving side, elbow 90°, forearm up, hand open, no finger extended; reflection in exact sync | PASS (v2; v1 rejected, see below) |
| K3 | f096 | Mid-arc, arm diagonal, finger extending | PASS |
| K4 | f144 | Point end, arm straight up, index up, reflection points back | PASS-WITH-NOTE |
| K5 | f216 | Hold / breath, point held, chest breath, eyes half-lidded | PASS |
| K6 | f336 | Stand half-forming in the mirror behind the reflection | PASS |
| K7 | f456 | Notice CU, eyes widen, Stand hand overlaps pointing hand | PASS-WITH-NOTE |
| K8 | f480 | End CU, face settles to calm recognition, Stand fully resolved | PASS |

Notes on the two PASS-WITH-NOTE keys:
- **K4:** the raised arm reads on the frame-left of his torso (consistent across
  K2/K3/K4/K5/K6 — same arm throughout, reflection correctly mirrored). Framing
  is tighter than K3, which follows the boarded slow push-in.
- **K7:** eyes read wider than the board's "widen 1 mm" — the notice beat lands
  as surprise; the septum reads as a double hoop where the sheet has one ring.
  Minor drift, disclosed, not a fail.
- **K6:** the Stand's hooded head sits where the reflection's head would be —
  the Stand reads as his spectral double wearing the eye-graphic tee, matching
  the official `stand_blue.png` art. The board says the Stand is *behind* the
  reflection; this key merges the two more than the board does. Disclosed.

## Rejected, NOT landed

- **K2 v1 (f048, first attempt):** arm already near-full-point (too far along
  for f048), reflection pose mismatched (bent arm, small hand), two fingers
  extended on the pointing hand. Regenerated as K2 v2 and re-gated PASS.
  The v1 file is not on the branch.

## What was looked at

- Official identity: `designs/cutout-quezada.png` (full-body sheet: eye-graphic
  tee, strapped pants, platform boots, dreads over eyes, septum, neck tattoo +
  throat eye-symbol, branch mark, lettered hands) and `stand_blue.png`.
- Motion reference: v3 check frames f001 / f096 / f144 (arm-arc poses only —
  the v3 *body* was NOT reused: own-eyes read confirms v3 is a blocky 3D
  mannequin with sausage limbs and a face/graphic card pasted on; v4 draws the
  body in every key).
- Every key was read at full frame before landing: anchors held (dreads over
  eyes, septum, branch mark, neck tattoo, eye-graphic tee, strapped pants,
  lettered pointing hand), reflection X-flipped and in sync in every MS key,
  hands anatomically correct (five fingers) in the CUs.

## Framing / build notes

- Keys are 2048×1152 (16:9); the build downscales to 1920×1080.
- Per-key framing drifts slightly (K1 is tighter than K2/K3; K4/K5/K6 tighten
  toward the CU). The boarded slow push-in is applied at comp time by
  reframing per key — the keys are drawn with headroom for that. Not a fail.
- No rig pieces were used in this lane, so no Grease Pencil overlay pass was
  applicable here; the eye-gate at zoom against the official sheet is the
  overlay-equivalent check that was performed on every key.
- DreamBot's v4 char lookdev (`work/char/q_char_v4b.blend`) was NOT used for
  these drawings: its own WIP-STATUS says it still fails the gate (face
  texture is the sheet projected onto the head with dreads baked across the
  eyes; body still an MPFB mannequin). The drawn route was taken instead.

## NOT in this version (owed)

- **Douga set:** the board needs ~156 unique drawings for the full 20 s
  (72 point-extend on twos + breath-hold keys + 48 Stand-forming on threes +
  24 notice on twos). This lane delivers the 8 genga keys. The in-betweens
  are a follow-up lane: generate each douga as its own drawing from the
  neighbouring keys, same method, same eye-gate — never interpolate, never
  slide.
- **No mp4.** Do not assemble one until the douga set exists.
- **VOX-QUEZADA** ("…you're early.") is still MISSING_CLIP.
- SFX and plates are inherited from the v3 staging already on this branch
  (`work/sfx/`, `work/plates/`); no new SFX was made in this lane.
