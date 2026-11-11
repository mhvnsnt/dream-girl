# Boochie cutout v2 — rebuild notes (2026-11-10)

Old file `designs/cutout-boochie.png` was the worst of the six cutouts:
970x1101, opaque 14.4%, semi-transparent fringe 35.5% (378,668 px),
pink sheet and cut-off text still in frame. It is NOT replaced yet —
v2 sits next to it as `designs/cutout-boochie-v2.png` until Jay picks it.

## Method (industry-standard tools, no flood fill)

- Source: `designs/media-generation-boochie-character-sheet-v1-*.webp`
  (1920x1280), MAIN panel only, crop (30, 10, 680, 710) — the
  standing / scheme pose, waist-up.
- Tool: rembg 2.0.87 (open source), CPU, 1 thread.
  - Model: `isnet-general-use` alone. It keeps the grey patterned
    jacket solid (mean alpha 250, 99% opaque in the jacket box).
  - `u2net` was tried first and REJECTED for this figure: jacket
    only 28% opaque, hand 39% — the grey fill reads as background
    to u2net, so the jacket goes ghosty on light backgrounds.
    (Terico was the opposite: u2net won, isnet kept the sheet ghost.
    Pick the model per figure, measured, never by habit.)
  - Pad 20 px transparent margin all round. No trim — the figure
    fills the panel crop on all four sides (waist cut at the bottom
    is the pose itself, not a crop error).

## Numbers (final v2, 690x740)

- opaque 42.7%, semi-transparent 7.3%, transparent 49.4%
- alpha bbox (20, 20, 670, 720) — the 20 px pad, no edge strays
- Old cutout for comparison: 970x1101, opaque 14.4%, semi 35.5%,
  bbox = full canvas, sheet + text visible.
- Checked on dark (#111111) and light pink (#FFD6E8) backgrounds
  in `designs/work/rembg-pilot/boochie-v2-final-check-*.png`.

## Known defects (honest, not hidden)

- The raised hand (pointing finger, top right) is dark in the
  source art, so on a dark background it reads as a dark silhouette.
  On light backgrounds it is fully visible. Not a cutout error —
  the pixels are there, the art is dark.
- MAIN pose is waist-up by design. The full-body samurai-flash
  pose (right side of the same sheet) is a separate cutout if Jay
  wants a full-body Boochie.

## Reproduce

- venv: `~/workspace/dream-girl-work-venv` (rembg 2.0.87, onnxruntime)
- script: `rebuild_boochie_v2.py` in this folder (same steps, same
  crop, same model — rerun it and you get the same file).
