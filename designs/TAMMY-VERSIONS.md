# Tammy — versions, saved so Jay can always choose

**Picked by Jay 2026-11-15 ~12:35 EST** (his words in substance): "go with v4b" now;
"the top first one with the white design on the front" is the second version; "the one
we just switched from" is the third version. Save all three so he can always choose
which one he wants.

## The ranking

| Rank | Sheet | Cutout file | What it is |
|------|-------|-------------|-----------|
| **1 — USE NOW** | v4b | `designs/cutout-tammy-v4b.png` (742×1073) | v2 nose + v3 lips (BIBLE component lock). Blue hair, black cable-knit off-shoulder dress, tablet WHOLE. Cut from the original v4b sheet. |
| **2** | v1 | `designs/cutout-tammy-v1.png` (730×1044) | Black dress with the ornate WHITE FILIGREE pattern (Outfit A). The "top first one with the white design on the front." |
| **3** | v6 | `designs/cutout-tammy-v2.png` (700×1090) | The one we just switched from. Tablet top is CLIPPED in this cutout — that is the named defect; kept only as a saved choice, never the main. |

## The rule (Jay, re-stated 2026-11-15)

Cut clean around the edges, no square crops. Cut from the ORIGINAL sheet so the tablet
isn't cropped off — the tablet must be whole (top edge, chibi drawing, heart button,
hand + stylus).

## How each was made

All three use the proven rembg method (panel-crop the MAIN figure, measure u2net vs
isnet-general-use per figure, composite only inside measured boxes, dark + light
checks, trim to alpha bbox, pad 20px). Rebuild scripts + notes:
- v4b: `designs/work/tammy-sheet-pick/rebuild_tammy_v4b.py`, `TAMMY-V4B-NOTES.md`
- v1: `designs/work/tammy-sheet-pick/rebuild_tammy_v1.py`, `TAMMY-V1-NOTES.md`
- v6: `designs/work/rembg-pilot/` (see `TERICO-V2-NOTES.md` family; the v6 cutout predates
  the tammy-sheet-pick work — its tablet-top defect is recorded in `TAMMY-V4B-NOTES.md`)

## Relation to the BIBLE

`docs/BIBLE.md` TAMMY COMPONENT LOCK (owner, 2026-11-10) still stands as the historical
record: eyes v1 locked, nose + lips v2, body v3 = the official body, outfits A/B/C all
saved, sheet of record V4 (the composite). Jay's 2026-11-15 pick SUPERSEDES the V4
sheet-of-record for production use: v4b is what cut 001 is built from now. The BIBLE
lock is not rewritten — this file is the production chooser.

## Where v4b is used

- `episodes/ep01/cut001-tammy-weight-shift-v2/` — layout board, storyboard, and LAYOUT
  are built on the v4b cutout (rebuilt 2026-11-15 after the pick).
