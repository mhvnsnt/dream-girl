# CUT 104 — BOOCHIE, THE SCHEME (Dream Girl EP01)

22s | 528f | 24fps | 1920×1080 | twos, brow snap on ones f480–492.
Manga p.07 panel 3 (P-021) → p.08 panel 1 (P-022).

Boochie leans on a brick wall at a sunny street corner and pitches a scheme
to two background characters (backs to camera — "the town"), finger raise,
grin peak + brow snap, close-up laugh to end. A winged money-bag-with-heart
doodle floats in a thought bubble throughout (his motif, PRIMARY — NOT a
buckle face; the bag has NO face).

## Deliverable
- `dreamgirl_ep01_cut104_v1.mp4` — 528f / 22.000s / 1920×1080 / 24fps /
  h264 + aac (coin glint f457–480). ffprobe-verified.
- 271 unique drawings, 12.32 unique/sec, 0 holds, snap on ones f480–492.
- DIFF (measured from the mp4): intra 257/257 ~0%, boundary 270/270 real
  drawing changes, max luminance jump 10.40% — FLASH PASS.

## Method
GENERATED WAY (CUT 101 v4 / CUT 103 v4): separately generated 2D drawings,
likeness-only reference (Boochie v1 sheet + face-ref), eye-gated, no
interpolation, no AI inbetweeners, no Blender renders, no PIL composites.
True-boundary re-crop per grid (D3, B6, B7 are MIXED grids — rows 1–2 are
3-wide, row 3 is 4-wide = 10 panels each). JPEG-q95 stills, image2 fixed
-framerate 24 encode.

## Known gaps (disclosed, not hidden)
- VOX-BOOCHIE: MISSING_CLIP — no held voice reference; lines are [PH].
- SFX coin glint: synthesized stand-in (make_glint.py).
- Drift: BG drift between keys; pouch color drift; listener identity drift
  ("the town"); inter-grid skin-tone drift; mixed B&W-vs-color treatment;
  B6 double bubbles (c03 dropped); C2 both rounds failed (double bubbles);
  D4 B&W-leaning + paler skin; D2 snap reads via eyes as well as brow.
  Full list in GATE-REPORT.md; all unused cells listed in DIFF-REPORT.md.

## Files
- `PREPRO.md` (gated pre-pro pack), `FRAME-MAP.md`, `timesheet.csv`,
  `GATE-REPORT.md`, `DIFF-REPORT.md`, `PROVENANCE.md`, `NOTES.md`,
  `CHECKPOINT.md`, `SHA256SUMS`
- `keys/` (5 keys, webp originals + PNG), `grids/` (28 grid webps),
  `drawings/douga/cells/` (306 PNG cells), `stills/` (271 JPEG),
  `frames/` (528 symlinks), `sfx/coin-glint.wav`, `gate/` (contact sheets,
  border detection, overlays, spot frames, diff frames)
- Scripts: `crop104.py`, `assemble104.py`, `diff_report104.py`,
  `make_glint.py`, `detect_borders104.py`, `make_contact_sheets104.py`
