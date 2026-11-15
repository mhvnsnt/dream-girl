# Tammy cutout v2 — rebuild notes (2026-11-15)

Old file `designs/tammy-figure-cutout-v2-tablet.png`: hand-made sheet
crop, NOT a rembg rebuild (semi fringe 7.99% on the old figure
cutout). It is NOT replaced yet — v2 sits next to it as
`designs/cutout-tammy-v2.png` until Jay picks it.

## Method (industry-standard tools, no flood fill)

- Source: `designs/media-generation-tammy-character-sheet-v6-*.webp`
  (1376x1824) — v6 is the latest sheet (timestamp 1794327994, newer
  than v5/v4b/v4/v3/v2/v1). Panel 1 MAIN FULL BODY, blue hair,
  black cable-knit dress, holding her drawing tablet.
- Crop: (40, 280, 700, 1330).
- Tool: rembg 2.0.87 (open source), CPU, 1 thread.
  - Base mask: `u2net` wins (opaque 44.7%, semi 10.7%; dress 98%,
    thighs 100% opaque). `isnet-general-use` rejected as base
    (semi 18.3%, thighs 19% — it drops her legs).
  - Tablet: BOTH models drop the tablet's white screen (u2net
    mean alpha 0.3 on the screen, isnet 16.7 in the middle).
    isnet keeps the top of the tablet (72% >120 alpha) but not
    the middle. A model-composite gave a half-tablet and was
    REJECTED on the light check. Final method: source-pixel
    pink-sheet rule in the tablet's own box (430,560,660,745) —
    the Janae rule (R>200, G 140–235, B>170 = sheet background),
    non-pink pixels taken from the source at full alpha, heart
    button kept by a small exception box. The tablet's box was
    measured from the sheet: bottom edge maxes at y~740, the
    "Outfit:" caption starts at y~785, so the box cannot touch
    the text. A first, taller box (to y=920) dragged the caption
    in and was caught on the light check and fixed.
  - Caption ghost below the tablet zeroed in (500,780,660,1050)
    — no figure there (hair and thigh are at x<500).
  - Pad 20 px transparent margin all round.

## Numbers (final v2, 700x1090)

- opaque 49.7%, semi-transparent 9.4%, transparent 40.6%
- Checked on dark (#111111) and light pink (#FFD6E8) backgrounds
  in `designs/work/rembg-pilot/tammy-v2-final-check-*.png`.

## Known defects (honest, not hidden)

- The drawing ends at mid-thigh by the sheet's own design — no
  feet, no lower legs in this pose (same as Janae's MAIN pose).
- The tablet is a source-pixel pink-rule recovery, not a model
  mask — it reads clean on both backgrounds, but it is the one
  part of the figure that did not come from a model pass. The
  chibi drawing on the screen, the stylus, and her left hand
  holding it are all from the source.
- Her right hand is cut at the bottom edge of the panel by the
  sheet's own frame; the fingers are just inside the crop.

## Reproduce

- venv: `~/workspace/dream-girl-work-venv` (rembg 2.0.87, onnxruntime)
- script: `rebuild_tammy_v2.py` in this folder (same steps, same
  crop, same model, same boxes — rerun it and you get the same file).
