# Montray cutout v2 — rebuild notes (2026-11-15)

Old file `designs/cutout-montray.png`: sheet crop, semi fringe 11.86%.
It is NOT replaced yet — v2 sits next to it as
`designs/cutout-montray-v2.png` until Jay picks it.

## Method (industry-standard tools, no flood fill)

- Source: `designs/media-generation-montray-character-sheet-v1-*.webp`
  (1920x1280). Used the TEACHER LOOK (white patched jumpsuit, arms
  out, full body) — not the MAIN skate action pose. The teacher pose
  is the neutral standing figure a rig and a settei need; the skate
  pose is an action board, not a base cutout.
- Crop: (940, 20, 1860, 890).
- Tool: rembg 2.0.87 (open source), CPU, 1 thread.
  - Model: `isnet-general-use` wins (opaque 34.2%, semi 13.0%).
    `u2net` rejected (opaque 20.1%, semi 34.5% — the white jumpsuit
    on pink reads as background to u2net).
  - Ghost cleanup, measured: the crop also catches the HEAD STUDY
    portrait, the "TEACHER LOOK" label, the "DREAM GIRL" title
    ghost, and the skate-bowl edge. Cleared by box + color rule:
    head-study rectangle (590,330,920,870) zeroed except near-white
    pixels (keeps the jumpsuit leg sliver at x 590–620), label box,
    title ghost, and bowl fragments zeroed. A first pass used boxes
    that were too narrow (head study starts at x 590, not 700) and
    was caught on the light-background check and fixed — the check
    images in this folder are the fixed ones.
  - Pad 20 px transparent margin all round.

## Numbers (final v2, 960x910)

- opaque 25.3%, semi-transparent 5.5%, transparent 69.1%
  (the figure is mostly white jumpsuit on a wide frame — the low
  opaque share is the T-pose arms and the empty corners, not a
  weak mask; face 70% opaque, jumpsuit 75% opaque in their boxes)
- alpha bbox (0, 5, 866, 870) before padding — arms touch the left
  and right edges of the crop, so the figure fills the frame
- Checked on dark (#111111) and light pink (#FFD6E8) backgrounds
  in `designs/work/rembg-pilot/montray-v2-final-check-*.png`.

## Known defects (honest, not hidden)

- His right shoe (viewer left) is NOT in the drawing — the sheet
  itself cuts his right leg off at the ankle. Only the left shoe
  is in the cutout. If Jay wants both shoes, the right foot has to
  be drawn, not recovered — nothing to recover from.
- ~40 near-white pixels survive in the old head-study area
  (final x 700–900, y 600–800) from the keep-white leg rule.
  Invisible on light backgrounds, tiny white specks on dark ones.
- Pink fringe at the right ankle where the leg is cut.

## Reproduce

- venv: `~/workspace/dream-girl-work-venv` (rembg 2.0.87, onnxruntime)
- script: `rebuild_montray_v2.py` in this folder (same steps, same
  crop, same model, same cleanup boxes — rerun it and you get the
  same file).
