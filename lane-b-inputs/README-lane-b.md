# Lane B smoke-test inputs (2026-11-20)

Owner order 2026-11-20 ~17:49 EST: real tests, bring back actual products.
Lane B: Synfig Studio 1.5.5 (first run), Glaxnimate 0.6.0 (first run),
Enve continuous d919d4d (stale 2021-06-22, low priority),
Tahoma2D 1.6.3 (re-verify).

## Inputs
- `synfig-shapes.sif` — Synfig 1.5 sample: two tweened circles (Dream Girl
  pink + white), 960x540, 24fps, 0f-48f. Renders frame 24 + 2s mp4.
- `synfig-refframe.sif` — Synfig sample using REAL Dream Girl material:
  imports `char_character_0001.png` (cut001r character frame, from branch
  tools/production-line-v4, 1,752,764 B) with a slow push-in Zoom layer.
  The png is copied next to this .sif before rendering.
- `glaxnimate-smoke.json` — Lottie 5.5.7 sample: pink circle tweening
  left->right + growing, white bar spinning, 480x270, 24fps, 48 frames.
- `glaxnimate-render.py` — renders the Lottie above with the Glaxnimate
  engine (PyPI `glaxnimate` package, same library as the app) to GIF +
  PNG stills. Fallback if the AppImage binary exposes no CLI render flag.

## Runner
`.github/workflows/lane-b-smoke-tests.yml` runs all four tools on GitHub
Actions (ubuntu-latest) — the lane VM's exec session has a flickering
EPERM "disk-quota wall" on file writes, so the runner does the
download/extract/render/upload and pushes products straight to Release
`smoke-tests-20261120`. Tahoma2D renders the REAL repo scene
`tools/tahoma2d/dreamgirl-project/scenes/ozzie-test.tnz` (12 drawings on
twos, diary-pink bg) via `tools/tahoma2d/render-scene.sh` + tcomposer.
