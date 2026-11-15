# Ozzie cutout v2 — rebuild notes (2026-11-15)

Ozzie = Dion Blackhart, on-show name OZZIE BLACKHEART (CAST.md).

Old file `designs/cutout-ozzie.png`: full-body BASE look, semi
fringe 4.53% — the best of the old six by the numbers, but it came
from `dion-body.webp` in `~/workspace/_dreamgirl-showcase-20261110/src/`
(see `designs/work/showcase-20261110/extract_cast.py`), and that
source file no longer exists on this machine — only
`terico-v3.webp` survives in that folder. The old cutout's source
is GONE, so it cannot be rebuilt from it.

## What v2 is

- v2 is Form 1 BASE, waist-up, from the locked Dion sheet —
  durag, bare chest, Cuban chain, black liquid drip, same look as
  the old cutout's head and torso. It is NOT a full body: the
  sheet's BASE form is a bust, and the full-body BASE figure from
  the old source is unrecoverable. If Jay wants a full-body BASE
  Ozzie, it has to be drawn, not recovered.
- The other full-body figure on the sheet is Form 2 WIGGED
  (rainbow wig, cowboy hat, Scream tee, hands on hips) — a
  different look, a separate cutout if Jay wants it. Form 3
  ZOMBIE (DEADBEAU) is the third variant.

## Method (industry-standard tools, no flood fill)

- Source: `designs/media-generation-dion-character-sheet-v1-*.webp`
  (1920x1280). Crop: (50, 220, 710, 790) — Form 1 bust.
- Tool: rembg 2.0.87 (open source), CPU, 1 thread.
  - Model: `u2net` wins (opaque 49.0%, semi 2.75%; face 84%,
    chest 88% opaque). `isnet-general-use` rejected
    (opaque 44.9%, semi 6.5%). No composite, no cleanup boxes
    needed — the labels beside the bust ("Black liquid drip",
    "Silver Cuban chain") dropped out on their own.
  - Pad 20 px transparent margin all round.

## Numbers (final v2, 700x610)

- opaque 43.2%, semi-transparent 2.4%, transparent 54.3%
- Checked on dark (#111111) and light pink (#FFD6E8) backgrounds
  in `designs/work/rembg-pilot/ozzie-v2-final-check-*.png`.

## Known defects (honest, not hidden)

- Waist-up only, by the sheet's own design — no legs, no boots.
  The old full-body cutout stays in the repo until Jay picks.
- His right shoulder touches the left edge of the crop (the bust
  runs wide); the 20 px pad gives it room, but the shoulder is
  cut by the drawing's own frame, not by the tool.

## Reproduce

- venv: `~/workspace/dream-girl-work-venv` (rembg 2.0.87, onnxruntime)
- script: `rebuild_ozzie_v2.py` in this folder (same steps, same
  crop, same model — rerun it and you get the same file).
