# Terico cutout v2 — rebuild notes (2026-11-10)

Old file `designs/cutout-terico.png` was a crop of the character sheet:
pink lined paper, tape, text fragments at the edges, halo slivers, and
face patches from fix1–fix10 hand scripts. It is NOT replaced yet —
v2 sits next to it as `designs/cutout-terico-v2.png` until Jay picks it.

## Method (industry-standard tools, no flood fill)

- Source: `designs/media-generation-terico-character-sheet-v2-*.webp`
  (1040x2352), MAIN panel only, crop (10, 590, 520, 1845).
- Tool: rembg 2.0.87 (open source, U2-Net family), CPU, 1 thread.
  - Base mask: `u2net` (176 MB model), full panel resolution.
  - Left shoe: `isnet-general-use` mask, box x110–250 / y880–1100,
    taken only where isnet alpha > 120 and u2net alpha < 80
    (6,783 pixels). u2net drops the left shoe entirely (mean alpha 1.0);
    isnet keeps it (mean alpha 74.9 in the shoe box).
  - Right shoe: u2net only (mean alpha 83.8 in its box).
  - Trim to alpha bbox, pad 20 px top / 12 px sides so the hair
    does not touch the edge.
- Rejected, measured: `u2netp` (face 11% opaque, shoes gone),
  `u2net_human_seg` (head 76% opaque, both shoes gone),
  `isnet-general-use` alone (whole sheet ghost, bbox = full canvas),
  alpha matting (head fell to 74% opaque), full-sheet rembg at
  1040x2352 with the default 1.02 GB model (OOM-killed on this VM).

## Numbers (final v2, 384x1055)

- opaque 47.2%, semi-transparent 10.7%, transparent 41.9%
- alpha bbox (12, 20, 372, 1043) — trimmed, no edge halo
- Old cutout for comparison: 306x1220, opaque 56.7%, semi 6.8%,
  bbox = full canvas (0, 0, 306, 1220), pink sheet still visible.
- Checked on dark (#111111) and light pink (#FFD6E8) backgrounds
  in `designs/work/rembg-pilot/terico-v2-final-check-*.png`.

## Known defects (honest, not hidden)

- Left ankle: small pink fringe at the top of the left shoe on
  light backgrounds (isnet deck bleed in the ankle strip).
- Right shoe: faint / washed out on light backgrounds, dark blob
  on dark backgrounds (u2net alpha ~84 mean in its box).
- Shoes are the weak point. A SAM point-prompt pass on the two
  shoes is the next step if Jay wants them perfect.

## Reproduce

- venv: `~/workspace/dream-girl-work-venv` (rembg 2.0.87, onnxruntime)
- script: `rebuild_terico_v2.py` in this folder (same steps, same
  crop, same thresholds — rerun it and you get the same file).
