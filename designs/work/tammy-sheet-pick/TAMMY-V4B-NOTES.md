# Tammy v4b cutout — NOTES

**File:** `designs/cutout-tammy-v4b.png` — 742×1073, opaque 53.1%, semi 2.6%.
SHA-256: `8e32b94b25ba25407bb6430fa7a03a2804d3caeaed7c195b10998dff80da265b`
**Status:** Tammy version **1** — Jay's pick (2026-11-15 ~12:35 EST: "go with v4b").
Rebuild script: `designs/work/tammy-sheet-pick/rebuild_tammy_v4b.py` — verified
byte-identical (re-run SHA matches the landed file).

## Thigh fix (2026-11-15, Jay: "the cut out on her thigh is kind of faded")

isnet gave partial alpha across the big flat thigh skin, so the pink showed
through and her warm brown skin read pale/washed. Fixed in the rebuild
script: inside the measured thigh band (cutout y 850–1073), where the SOURCE
panel pixel is NOT pink (it is her skin/dress) AND the model's alpha is
already > 10, alpha is forced to 255 — 98,917 pixels. Pink-source pixels
stay 0 and model-0 pixels stay 0, so the clean cut edge and background are
untouched. Thigh-band semi pixels dropped from ~17,300 to 2,011 (soft edges
only). New SHA above; the old file (SHA `25af9c8e…`) is superseded. The cut
001 v2 layout board was rebuilt from the fixed cutout
(`build_layout_v4b.py`).

## Source

The ORIGINAL v4b sheet: `designs/media-generation-tammy-character-sheet-v4b-v2no-0-3c224361-48e0-4987-8d77-e84f66ea5a2d.webp`
(1376×1824). v4b = v2 nose + v3 lips (BIBLE component lock). MAIN FULL BODY panel,
blue hair, black cable-knit off-shoulder dress, drawing tablet in her left hand.

## Why this build exists

Jay rejected the v6 cutout (`designs/cutout-tammy-v2.png`) as the main Tammy:
the tablet's TOP was cut off (the recovery box clipped it), and v6 is not the approved
sheet. He picked v4b as version 1, v1 (white filigree dress) as version 2, and v6 as
version 3 — all three saved so he can always choose. His words: cut it from the
original so the tablet isn't cropped off, clean around the edges, no square crops.

## Method (proven rembg method)

1. Panel-crop MAIN FULL BODY, WIDE + TALL: (40,280,820,1400) → 780×1120.
   - Wide to x=820: the tablet + her hand + stylus extend past the old v6 panel's
     right edge (x=700) — the old narrow panel cut the tablet's right side off.
   - Tall to y=1400: her right hand extends below the old panel bottom (y=1330);
     her fingertips end ~y=1400, just above the HAIR COLOR STUDIES header (~y=1405).
2. rembg isnet-general-use, OMP_NUM_THREADS=1 (venv python). Measured on this panel:
   isnet opaque 46.3% / semi 4.5%; u2net 44.5% / 15.9% — isnet wins. isnet ALONE keeps
   the tablet whole (top edge, chibi drawing, heart button, hand + stylus) — no composite
   needed. The RARE GLIMPSE desk scene at the panel's top-right is dropped entirely —
   no ghost cleanup boxes needed.
3. Trim to alpha bbox (alpha > 10): x 0–722, y 67–1120. Pad 20px top and right only;
   the figure touches the panel's left edge (hair) and bottom edge (thighs), so no pad there.

## What is in it

- Face: v2 nose + v3 lips (v4b). Blue hair, spiked + bat-wing heart choker, cross
  tattoo, face gems, black cable-knit dress, tablet WHOLE with the chibi drawing,
  heart button, her left hand + stylus, right hand whole with rings + coffin nails.
- Clean on dark (#111111) AND light pink (#FFD6E8) checks — viewed both.

## Known defects (named plainly)

- Her thighs touch the bottom edge — the figure ends at mid-thigh by the sheet's own
  design (same as the v6 cutout). A full-body shot needs the lower legs drawn as a
  separate settei job first (see cut 001 v2 NOTES.md).
- Hair tips at the left edge are thin/ghosty on light backgrounds.
- The stylus reads pink on light pink — it is white in the source; the pink is the
  background showing through its semi-transparent edge, not a wrong color.
