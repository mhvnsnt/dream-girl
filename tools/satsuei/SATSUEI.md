# SATSUEI — Natron compositing for Dream Girl

Satsuei (撮影, the compositing stage) is the show's biggest missing stage — V5/V6
study pull-in #1, proof-ladder rung 8. This lane pulled in Natron, verified it
runs, and proved a real composite on real CUT 000B v1 frames. No compositor was
hand-built; everything below is the real Natron node graph.

## What Natron is

Natron 2.5.0 — open-source, node-based compositing (the free industry-standard
equivalent of Nuke for this job). Node graph: BG plate → character panel → FX
layers → light grade → grain → write. OFX plugins included: Read/Write, Merge,
Transform, Grade, Saturation, Reformat, Crop, Constant, Keyer, ChromaKeyer,
Premult/Unpremult, CImg (blur), SeGrain, Noise, Radial, Switch, TimeOffset,
Glow/LightWrap PyPlugs (PyPlugs do not initialise in background mode — glow is
done as CImgBlur + MergeScreen instead).

## Install

- Tarball (fresh, 140 MB): `https://github.com/NatronGitHub/Natron/releases/download/v2.5.0/Natron-2.5.0-Linux-x86_64-no-installer.tar.xz`
  (from `~/workspace/dream-girl/tools/setup_toolchain.sh`; no sha is recorded
  for Natron in that script). Extracted to `tools/natron/` (590 MB).
- System libs (apt is BROKEN on this VM): only `libGLU.so.1` and
  `libOpenGL.so.0` were missing. Fixed without apt by downloading the Ubuntu
  24.04 .debs from archive.ubuntu.com and extracting with `dpkg-deb -x` into
  `libs/` (748 KB): `libglu1-mesa_9.0.2-1.1build1_amd64.deb`,
  `libopengl0_1.7.0-1build1_amd64.deb`. The .debs are kept in `libs/`; the
  extracted tree is `libs/usr/lib/x86_64-linux-gnu/`.
- Verified: `xvfb-run -a Natron --version` →
  "Natron Version 2.5 ... version 2.5 at commit 53ee17e34438005425230468916ff223cfd8a403
  on branch tags/v2.5.0".
- `natron-python` = Python 3.10.8. OpenToonz is BLOCKED on this VM (no
  /dev/fuse) — do not retry it.

## Start / render commands

All paths relative to the workdir `~/workspace/_anime-studio-stack-20261112/satsuei/`.

```bash
# interactive (needs X; xvfb-run supplies it)
./run-natron.sh graphs/cut000b-satsuei-v1.ntp

# headless render — DO NOT render a range. NatronRenderer applies the Write
# node's fixed 1280x1280 format to the FIRST frame of a range only; frames
# 2+ come out 1920x1080 (project format), with the 1280 comp cropped
# (left-aligned, vertically centered — top/bottom 100 rows lost). Proven on
# a 1-3 range test. Render every frame as its own invocation instead:
./render-all-single.sh

# single test frame (this is the correct way to render any one frame)
./run-renderer.sh graphs/cut000b-satsuei-v1.ntp 6-6

# rebuild the graph from source (build-graph.py regenerates the .ntp)
./run-natron.sh -b -t build-graph.py < /dev/null
```

Wrappers: `run-natron.sh` / `run-renderer.sh` set
`LD_LIBRARY_PATH=satsuei/libs/usr/lib/x86_64-linux-gnu` and
`NATRON_PLUGIN_PATH`, then call `tools/natron/bin/Natron` /
`tools/natron/bin/NatronRenderer`.

## The graph — `graphs/cut000b-satsuei-v1.ntp`

72 frames @ 24 fps, 1280x1280, 3 x 24f hero shots from real CUT 000B v1
(`~/workspace/_cut000b-douga-20261111/`, 320f / 13.33s / 1280x1280):

| Shot | Frames | Character panel | FX layer |
|---|---|---|---|
| 1 | 1–24 | Quezada Q-08 FULL POINT HERO (v1 frame 70) | SH-10 blue+red flame guardians, shimmer, mix peaks 0.4 |
| 2 | 25–48 | Ozzie O-06 WILD LAUGH PEAK (v1 frame 170) | SH-11, mix peaks 0.4 |
| 3 | 49–72 | Montray M-07 EGGPLANT HANDPLANT (v1 frame 265) | SL-01..12 speed lines looped on ones, mix peaks 0.75 |

Layers, per the spec recipe (BG plate → character → FX → light grade → grain):

- **BG:** pinkwash plate (`inputs/plates/pinkwash.png`, 2048x1152) → Transform
  cover 1.25x → Crop 1280x1280 → Saturation 0.45 (B&W-manga pull, pink kept)
  → Grade gamma 1.05.
- **Panel:** white Constant border (scale 0.95) over BG → character key panel
  (Switch between key-01/02/03, push-in scale 0.88→0.92 per shot) over that.
- **FX:** SH/SL stills → **ChromaKeyer** (keyColor 0.98,0.92,0.92 — the pale
  pink bg) → Transform (SH scale 2.5, translate 418,418; SL scale 3.3,
  translate 431,433; SL Read firstFrame 1, lastFrame 12, timeOffset -48,
  before/after Loop; SL Crop bottomLeft 12,12 size 394,390 reformat) →
  Switch per shot → Merge-over with animated mix (SH peaks 0.4, SL peak
  0.75, fade in/out 6f per shot).
- **Glow:** blurred copy of keyed FX (CImgBlur size 25, expandRoD,
  premult True) → MergeScreen mix 0.25.
- **Finish:** final Grade gamma 1.02 with mix animated 1.0 for f1–48 and
  **0.0 for f49–72** (the v1 pink speed-lines panel is the borderline-safety
  window — it is NOT re-graded); SeGrain intensity 0.06 per channel;
  Crop 1280x1280; Write PNG sequence `proof/cut000b-v1-satsuei-%04d.png`
  (fixed 1280 format, firstFrame 1, lastFrame 72).

Proof clip: `proof/cut000b-v1-satsuei.mp4` (24 fps, 1280x1280, assembled from
the 72 frames with ffmpeg). Side-by-side vs the uncomposited source frames:
`proof/side-by-side-000b.png` (key-01/02/03 vs satsuei f6/f30/f54).

## Proof (own-eyes gates — all three pass)

- f6 `proof/cut000b-v1-satsuei-0006.png`: Quezada bold + pointing, blue+red
  shugorei as a translucent aura, face/arm/tattoos legible. Center luma std 60.9.
- f30 `proof/cut000b-v1-satsuei-0030.png`: Ozzie wild laugh bold, blue flame
  over the left half of his face but both eyes, grin and chain fully legible.
  Center luma std 58.8.
- f54 `proof/cut000b-v1-satsuei-0054.png`: Montray handplant panel BOLD,
  speed lines crisp thin diagonals, sparkles visible, no veil. Center luma
  std 84.9 vs f49 (FX mix 0) 85.1 — the wash is gone.

## What was hard — and the real root cause

The lane spent most of its time chasing a phantom "Transform destroys keyed
alpha" bug. The real cause, found by measuring INSIDE the keyed image's bbox
instead of over the whole canvas:

- **The openfx-misc Keyer node is a no-op in this build.** In every mode
  (luminance/color/screen) and every show setting it passes the pale image
  through ~98% opaque inside its bbox. Whole-canvas stats looked "clean"
  only because the image occupies ~7% of the canvas and the rest is empty.
  Do not use `net.sf.openfx.KeyerPlugin` for the pale-bg key.
- **The ChromaKeyer works** (`net.sf.openfx.ChromaKeyerPlugin`, keyColor
  0.98,0.92,0.92, defaults): SL bg 91.6% transparent inside bbox,
  transparent-pixel RGB 0, opaque RGB = the black lines.
- **The Transform is innocent** — it preserves a working key's matte at
  2.5x and 3.3x. The earlier Reformat/OIIOResize "destruction" readings were
  the same broken Keyer. The scale-1.1/1.5 "clean" threshold test was void
  (auto-translate had displaced those images off-canvas).
- Diagnostic files that prove each step: `graphs/diag-key.ntp`,
  `graphs/diag-kmode.ntp`, `graphs/diag-kmode2.ntp` (Keyer fails),
  `proof/diag-km2-chroma.png` (ChromaKeyer works),
  `graphs/diag-ck-t.ntp`, `proof/diag-ck-t-sl.png` /
  `proof/diag-ck-t-sh.png` (Transform preserves the matte).

## Natron API quirks (proven by experiment, all in `build-graph.py`)

- `import NatronEngine`; `app = NatronEngine.natron.getInstance(0)` (NOT
  `import natron`, NOT `getGuiInstance`).
- Natron segfaults on EXIT from `-t` interpreter mode AFTER the script
  finishes (shiboken teardown) — exit=1, but all products are complete
  before the crash. Cosmetic. NatronRenderer does not crash.
- 2D params (Double2D/Int2D) and ColorParam are set PER DIMENSION:
  `setValue(value, dim)`. `setValue(x, y)` silently sets dim y to x.
- ChoiceParam: `.set("option")` (Merge `operation` = `"over"`, Read
  `before`/`after` = `"Loop"`, Write `formatType` = `"fixed"`).
- Animation: `param.setValueAtTime(value, time)` (1-D);
  `setValueAtTime(value, time, dim)` (2-D).
- Merge input order: **input 0 = B (background), input 1 = A (foreground)**.
- Transform "center" defaults to the input RoD center — do NOT set it.
- Transform AUTO-ADDS a centering translate when connected (compensation
  relative to the project center), stacking on top of any translate set
  before connecting. FIX: set translate AFTER all connections (fixup pass
  before save); verified stored values read back exact.
- `app.addFormat()` is a NO-OP in background mode. Project format stays HD
  (1920x1080). FIX: Write node `formatType='fixed'` +
  `NatronParamFormatSize` (1280,1280) per-dim + `NatronParamFormatPar` 1.0
  → exact 1280x1280 output.
- Glow PyPlug (`fr.inria.Glow`) creates NO params in background mode —
  skipped; glow = CImgBlur + MergeScreen.
- OIIOResize resets its `type` when the input is connected (srcClipChanged):
  set `type`/`scale` AFTER connecting.

## What is still blocked / open

- Nothing blocks the satsuei proof: the graph renders, all three own-eyes
  gates pass, the clip assembles. The Keyer-node finding above is recorded
  so no later lane re-trusts it.
- Shot 3 (f49–72) is deliberately NOT re-graded (borderline-safety window);
  do not undo that.
- Character panels get no grade; only the BG plate is desaturated (0.45).
- Known cosmetic: Natron `-t` exit segfault (see quirks). NatronRenderer is
  the render path and does not crash.
- **Range-render format quirk (proven 2026-11-12):** in a multi-frame
  NatronRenderer run the Write node's fixed 1280x1280 format holds for the
  first frame only; frames 2+ render at the 1920x1080 project format with
  the 1280 comp cropped (top/bottom 100 rows lost). Always render with
  `render-all-single.sh` (one invocation per frame). A clip assembled from
  a mixed-size sequence will be distorted — ffmpeg scales later frames into
  the first frame's size.
- The SH aura sits centered over the panel, so on Ozzie's close-up face it
  covers the left half of his face (legible, but strong). If a later lane
  wants it softer on close-ups, offset the FX translate per shot or drop
  the SH mix peak for shot 2 — a composition choice, not a bug.
