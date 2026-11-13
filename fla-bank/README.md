# FLA BANK — Phase 2 (2026-11-12)

**45 new drawings** (48 generated in 4 grids of 12; 3 UNUSED) for future intro/show use and for Blender puppet pieces. No merge, no PR — branch `cuts/fla-bank`.

## What it is

More poses, more drawings, more perspectives per character, conditioned on the
cut-out FLA pieces (DG_PIECE_LIBRARY_V001, 410 pieces, branch
`cuts/fla-piece-library` commit 6853ed2) + the approved sheets + the Phase 1
intro reference set (1,337 shipped douga drawings).

## Counts

| Character | Banked | Poses in this batch |
|---|---|---|
| Tammy | 12 | stand front/back, walk 3/4 + profile, glance-back, laugh, hands-on-hips, wave, tablet-point, sit-crosslegged, jump, smile ECU |
| Quezada | 12 | point, walk 3/4 + profile, back, arms-crossed, summon-blue, summon-red, laugh, crouch, wave, pockets, head ECU |
| Janae | 9 | hands-on-hips, walk 3/4, back, wave, sit-crosslegged, dance, hair-flip, arms-crossed, smile ECU |
| Ozzie (zombie form) | 12 | snarl, shamble-lunge, walk profile, back, roar x2, crouch, point, arms-crossed, jump-attack, shamble-reach, grin ECU |

Not in this batch: Valerie, Montray, Boochie, Terico, Freakyt, Cutout
(media pipeline limit is 4 image calls per response — later batches).

## Layout

- `characters/<char>/poses/<pose>/<char>_<pose>_<angle>_<nn>.png` — one drawing per file (native crop size ~400–480 px per side; NOT upscaled).
- `characters/<char>/unused/` — failed drawings, kept on file, never used as reference.
- `grids/` — the 4 source 3×4 grids (1344×1792) + 4 crop-verification montages.
- `MANIFEST.md` — every drawing: id, pose, angle, use, exact conditioning reference (FLA piece + sheet + intro ref), gate verdicts.
- `STRUCTURE.md`, `INVENTORY.md` — bank structure + Phase 1 reference inventory.

## Gates (own-eyes, every drawing)

Likeness holds vs the approved sheet/portrait; body NOT slimmed
(NO-SLIMMING LAW); skin tone held (never whitewash/lighten). 3 Janae cells
FAILED and are UNUSED: the generator invented a tattoo sleeve on her arm,
which is not in her canon and is inconsistent with the rest of the grid.

## Honest notes

- Tammy's grid came back borderless/freeform (rows overlap in y), so it was
  cropped with per-column cut lines measured from ink bands; cols 2/3 row-1/2
  cut sits just below the boot soles and clips a few px of hair-crown tip
  (noted per cell in the manifest). All 12 Tammy figures are whole.
- Banned material NOT used as reference: Ozzie v1, Montray v2, gap pieces
  G-1 through G-6.
- Cell size is native crop size, not the 1280×1280 named in STRUCTURE.md §2
  (that figure is a target, not the shipped size).
