# Tammy v1 cutout — NOTES

**File:** `designs/cutout-tammy-v1.png` — 730×1044, opaque 52.7%, semi 3.9%.
SHA-256: `22023726bbab2b769a463427555687b3cab99bc645f8fb37a15e8a98728b7402`
**Status:** Tammy version **2** — Jay's pick (2026-11-15 ~12:35 EST: "the top first one
with the white design on the front will be the second version").
Rebuild script: `designs/work/tammy-sheet-pick/rebuild_tammy_v1.py` — verified
byte-identical (re-run SHA matches the landed file).

## Source

The ORIGINAL v1 sheet: `designs/media-generation-tammy-character-sheet-v1-0-9796d5fe-fd63-475a-a883-edbd7f648793.webp`
(1344×1792). v1 = black dress with the ornate WHITE FILIGREE pattern (Outfit A, BIBLE
component lock). MAIN FULL BODY panel, blue hair, drawing tablet in her left hand.

## Method (proven rembg method)

1. Panel-crop MAIN FULL BODY: (30,250,760,1400) → 730×1150. Tall to y=1400 so her
   right hand's fingertips are whole (they end ~y=1400, just above the HAIR COLOR
   STUDIES header).
2. rembg isnet-general-use, OMP_NUM_THREADS=1. Measured: isnet opaque 47.9% / semi 3.7%;
   u2net 43.6% / 6.9% — isnet wins, and isnet ALONE keeps the tablet whole (top edge,
   chibi, heart button, hand + stylus). No composite needed.
3. Ghost cleanups (dark-source rule — zero alpha only where the SOURCE pixel is dark,
   R,G,B all < 120, so no figure pixels are touched):
   - Bottom band rows 1125-1150: the "HAIR COLOR STUDIES" header text leaked into the
     alpha as a ghost (1,421 px). Zeroed.
   - Left edge x 0-8, y 600-1150: the sheet's panel border line (55 px).
4. Trim to alpha bbox (x 0-710, y 126-1150), pad 20px top and right only (figure touches
   the left and bottom edges), crop (0,106,730,1150).
5. Left-line cleanup on the final file: the border line survived as a faint
   semi-transparent ghost (final x 0-8, y 494-1044) — zeroed alpha < 150 there only.

## What is in it

- Face: v1 eyes + v1 face (her original look). Blue hair, spiked + bat-wing heart
  choker, cross tattoo, face gems, black dress with the white filigree, tablet WHOLE
  with the chibi drawing, heart button, left hand + stylus, right hand whole with
  rings + coffin nails.
- Clean on dark (#111111) AND light pink (#FFD6E8) checks — viewed both.

## Known defects (named plainly)

- Her thighs touch the bottom edge — the figure ends at mid-thigh by the sheet's own
  design (same as v4b/v6). A full-body shot needs the lower legs drawn as a separate
  settei job first (see cut 001 v2 NOTES.md).
- Hair tips at the left edge are thin/ghosty on light backgrounds.
- The stylus reads pink on light pink — it is white in the source; the pink is the
  background showing through its semi-transparent edge, not a wrong color.
