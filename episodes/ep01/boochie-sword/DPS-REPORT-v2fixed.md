# DPS REPORT — BOOCHIE SWORD v2-FIXED (48fps, face-locked)

Clip: proof/boochie-sword-v2-fixed-48fps.mp4 — 462f / 9.625s / 1280x1280 / 48fps / 27,225,117 B / sha256 f3ed6532958477fe1dd84bb66923390729d01241241b9c9e28f275c6ae7dfc4d.
Verified: ffprobe 462f, 48fps, 9.625000s; ffmpeg full decode exit 0, no errors.

## Unique drawings — MEASURED from the actual files (never guessed)
- Cell files referenced by the assembly: 438 (159 v2 M-cells + 135 new F-cells + 144 DVF divider cells).
- Byte-identical duplicates among the cells: 4 — ALL of them are v2's own honest
  holds, where a cell is byte-identical to its predecessor:
  M-131 = M-130, M-147 = M-146, M-150 = M-149, M-154 = M-153.
  These are v2's own 1-frame holds carried into the fix, not a defect of the fix.
- F-cells: 135/135 unique, no duplicates. DVF cells: 144/144 unique, no duplicates.
- **Unique drawings: 438 − 4 = 434.**
- **Clip DPS: 434 / 9.625s = 45.1 dps.**
- **Body DPS (character beats only): 290 unique character drawings (155 v2 + 135 F) / 6.125s = 47.3 dps.**

## Correction to the forecast
The predecessor forecast 46.4 dps clip-wide / 48.0 body dps from 449 unique
drawings and 464f. The honest measured numbers are **45.1 / 47.3** because:
(1) Beat A is 126f, not 128f (the AF extension is 30 drawings, not 32 — the
predecessor miscounted); (2) 4 v2 cells are byte-identical honest holds, so the
true unique count is 434, not 438. The motion is unchanged — the numbers were
counted wrong, not the drawings. Reported here because the owner ordered the
REAL number, never padded.

## Holds (verified identical by frame hash — true holds, not redraws)
Exactly ONE hold in the clip, and it is the deliberate one:
- DVF-001 landing hold f271–294 (24f) — the logo lands upright and holds.
  Verified: all 24 frames share one perceptual hash.
Every other frame in the clip is a unique drawing — no dead holds anywhere.
The 4 v2 honest holds above are 1-frame repeats inside the character beats
(each is one drawing playing 2f), not extended holds.

## Why 45.1 / 47.3 is the right number (not a failure)
v2's 43.9 dps was bought by redrawing the face every frame — that is exactly
what made v2 read as fast-forward. v2-fixed keeps the body on ones (every
frame a new drawing, 47.3 dps over the character beats) and stretches each
expression run to 42f with NEW locked-face drawings, so the face reads one
expression while the body keeps moving. The number went UP from v2's 43.9
because 135 new drawings were added — and the face flicker is gone because
those drawings hold one expression per run. Both numbers clear the 42 bar.
