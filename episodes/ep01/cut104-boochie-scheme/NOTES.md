# CUT 104 — NOTES (working notes for the lane + coordinator)

## What this cut is
BOOCHIE, THE SCHEME — Dream Girl EP01, CUT 104. 22s / 528f / 24fps /
1920×1080. Boochie leans on a brick wall at a sunny street corner and
pitches a scheme to two background characters (backs to camera, "the
town"), finger raise, grin peak + brow snap on ones f480–492, close-up
laugh to end. Winged money-bag-with-heart doodle in a thought bubble
throughout (his motif, PRIMARY — NOT a buckle face; the bag has NO face).

## How it was made
GENERATED WAY (CUT 101 v4 / CUT 103 v4). 5 keys + 26 grids generated with
built-in generation, conditioned on Boochie's v1 sheet + face-ref as
likeness-only references, every one eye-gated at full size. Horde blocked
(403 KudosUpfront, same day as CUT 103); Gemini 403, not used. True-boundary
re-crop per grid (never assume uniform pitch — D3, B6, B7 are MIXED grids:
rows 1–2 are 3-wide, row 3 is 4-wide = 10 panels each). 271 unique drawings,
12.32/sec, 0 holds, snap on ones f480–492.

## The three things the coordinator should know
1. **Mixed grids bit twice.** B6 and B7 were first cropped on an even-pitch
   fit that shipped neighbor slivers — caught by the check sheets, re-cropped
   per-row from a strict border scan, and PROVED with a red-line overlay
   (lines sit on the grids' own black borders). D3 was caught the same way.
   Lesson carried from CUT 103 held: detect every grid's true boundaries,
   own-eyes gate every frame.
2. **The double-bubble habit.** The generator puts TWO thought bubbles in
   some grids (B2 v1, C2 v1 + r2 — both failed; B6's wide panels). B2 was
   fixed by r2; C2 never fixed (2 rounds spent) and the beat closed without
   it. B6 c03 was dropped for two full bubbles; c04 keeps a small bubble
   fragment straddling its border (disclosed).
3. **The pitch beat is held together by pause cells.** B9 (7 used) and B11
   (5 used) are near-identical smile cells sequenced as the delighted pause
   and the beat-end settle. They ARE distinct generated drawings, but the
   DIFF between them is ~0% — disclosed in DIFF-REPORT, not hidden.

## Voice + SFX
- VOX-BOOCHIE: MISSING_CLIP (no held voice reference; lines are [PH]).
- SFX coin glint f457–480: synthesized stand-in (make_glint.py), placed at
  mux via -itsoffset 19.0s. No library pull.

## Staging
Stage to coordinator worktree `~/workspace/_panels-fill-20261114/repo`,
branch `cuts/panels-fill`, `episodes/ep01/cut104-boochie-scheme/` — commit +
push, NO MERGE, no PR. Do NOT deliver to the owner directly.
