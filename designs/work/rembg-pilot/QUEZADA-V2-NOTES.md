# Quezada cutout v2 — rebuild notes (2026-11-15)

Old file `designs/cutout-quezada.png`: sheet crop, semi fringe 5.82%.
It is NOT replaced yet — v2 sits next to it as
`designs/cutout-quezada-v2.png` until Jay picks it.

## Method (industry-standard tools, no flood fill)

- Source: `designs/media-generation-quezada-character-sheet-v1-*.webp`
  (1920x1280), center figure only — black eye-print tee, strapped
  cargo pants, platform boots, signature pointing pose.
- Crop: (440, 10, 970, 1270). A first crop at x0=480 cut through
  his raised hand — widened to 440 after the panel check showed it.
- Tool: rembg 2.0.87 (open source), CPU, 1 thread.
  - Base mask: `u2net` wins (opaque 52.3%, semi 8.1%, face and
    shirt 100% opaque). `isnet-general-use` rejected as base
    (semi 23.7% — too much spectral-guardian flame ghost).
  - Raised hand: u2net drops it (mean alpha 42, 15% opaque —
    thin fingers on pink). `isnet` keeps it (mean alpha 130,
    50% opaque). Composited from isnet in box (0,0,130,320),
    taken where isnet alpha > 120 and u2net alpha < 80
    (14,751 pixels) — same composite method as Terico's shoe.
  - Flame cleanup, measured: blue guardian wisps left of the
    figure and red guardian wisps right of it, cleared by color
    rule only (blue: B−R > 25; red: R−B > 30) in edge boxes that
    do not touch the figure, plus the "DREAM GIRL" title fragment
    at top right zeroed. The figure's own pink eye-print cracks
    are nowhere near those boxes.
  - Pad 20 px transparent margin all round.

## Numbers (final v2, 570x1300)

- opaque 48.6%, semi-transparent 9.3%, transparent 41.6%
- alpha bbox (0, 0, 530, 1260) before padding — the raised finger
  touches the top edge of the crop, the boots touch the bottom;
  the 20 px pad gives them room
- Checked on dark (#111111) and light pink (#FFD6E8) backgrounds
  in `designs/work/rembg-pilot/quezada-v2-final-check-*.png`.

## Known defects (honest, not hidden)

- The spectral guardians (blue calm / red rage) are NOT in the
  cutout — they are separate figures on the sheet, and this is
  the human Quezada only. Guardian versions are separate cutouts
  if Jay wants them.
- The raised hand is a composite (isnet over u2net) — it reads
  clean on both backgrounds, but it is the one part of the
  figure that did not come from a single model pass.

## Reproduce

- venv: `~/workspace/dream-girl-work-venv` (rembg 2.0.87, onnxruntime)
- script: `rebuild_quezada_v2.py` in this folder (same steps, same
  crop, same models, same boxes — rerun it and you get the same file).
