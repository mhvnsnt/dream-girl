# Janae cutout v2 — rebuild notes (2026-11-10)

Old file `designs/cutout-janae.png`: 970x1101-class sheet crop, semi
fringe 0.045–0.119 range, pink sheet and label text in frame. It is
NOT replaced yet — v2 sits next to it as `designs/cutout-janae-v2.png`
until Jay picks it.

## Method (industry-standard tools, no flood fill)

- Source: `designs/media-generation-janae-character-sheet-v2-*.webp`
  (1920x1280), MAIN LOOK FULLBODY panel only, crop (70, 160, 630, 770).
- Tool: rembg 2.0.87 (open source), CPU, 1 thread.
  - Model: `u2net` wins (opaque 65.0%, semi 2.4%, face 95% opaque,
    torso and legs 100%). `isnet-general-use` close second
    (opaque 61.7%, semi 4.6%, same regions) — kept as the second
    opinion, not used.
  - Hole fix, measured: u2net filled two enclosed arm/body gaps
    with opaque pink sheet pixels. Cleared 1,031 pink pixels
    (color rule R>200, G 140–235, B>170) in exactly two boxes
    — bottom-left arm/hip gap (15,540,80,620) and right elbow gap
    (550,360,585,470) — after the dark-background check showed
    them. No figure pixels touched (figure there is black/brown).
  - Trim to alpha bbox in y, pad 20 px transparent margin.

## Numbers (final v2, 600x635)

- opaque 58.0%, semi-transparent 2.2%, transparent 39.7%
- alpha bbox (20, 20, 580, 615) — the 20 px pad, no edge strays
- Checked on dark (#111111) and light pink (#FFD6E8) backgrounds
  in `designs/work/rembg-pilot/janae-v2-final-check-*.png`.

## Known defects (honest, not hidden)

- MAIN pose is cut at mid-thigh by the sheet's own caption box —
  the drawing itself ends there, so the cutout ends there too.
  Feet are not in this pose; the performer/artist looks on the
  same sheet show her from the waist up as well.

## Reproduce

- venv: `~/workspace/dream-girl-work-venv` (rembg 2.0.87, onnxruntime)
- script: `rebuild_janae_v2.py` in this folder (same steps, same
  crop, same model, same hole-fix boxes — rerun it and you get
  the same file).
