# HOW-TO FOR THE PRODUCTION LANES — start using Tahoma2D now

Tahoma2D 1.6.3 is installed and proven on this VM. The install, the docs,
the test project, and the gated proof render are on branch `tools/tahoma2d`
(`tools/tahoma2d/`). **From this cut on, 2D beats are built in Tahoma2D —
not grids + ffmpeg alone.** That is the owner's order (5th time, 22:10 CT
Nov 12): "get Tahoma2D wired up fully and to start using it fully, 100%
wired up into the repo."

## What you get
- A real 2D animation app: Xsheet, onion skin, pegs, camera, headless render.
- The Dream Girl project is already set up:
  `~/workspace/tools/tahoma2d/Tahoma2D/tahomastuff/projects/dreamgirl/`
- A working example: `tools/tahoma2d/dreamgirl-project/` — Ozzie test scene,
  12 drawings on twos, 24 frames, gated own-eyes, pixel-faithful.
- Rhubarb Lip Sync 1.13.0 bundled (lip sync tool — voices still need the
  owner's decision).

## The three commands you need

```bash
# 1. Install (only once per VM; reproduces the binary from the official release)
bash tools/tahoma2d/install-tahoma2d.sh

# 2. Render a scene headless (ABSOLUTE paths — relative paths hang tcomposer forever)
bash tools/tahoma2d/render-scene.sh \
  ~/workspace/tools/tahoma2d/Tahoma2D/tahomastuff/projects/dreamgirl/scenes/<cut>.tnz \
  ~/workspace/tools/tahoma2d/Tahoma2D/tahomastuff/projects/dreamgirl/outputs/<cut>.png 1 <LAST>

# 3. Assemble the clip
ffmpeg -y -framerate 24 -i <cut>.%04d.png -c:v libx264 -pix_fmt yuv420p -movflags +faststart <cut>.mp4
```

Full detail: `tools/tahoma2d/README.md`. Step-by-step workflow:
`tools/tahoma2d/WORKFLOW.md`. Scene builder: `tools/tahoma2d/build_scene.py`.

## Per-lane notes

### Ozzie v2 (FULL 2D REBUILD — no Blender in the intro)
You are the first lane on Tahoma2D. The test scene IS your starting point:
`ozzie-test.tnz` already renders Ozzie's 12 grid-a drawings on twos.
Build your v2 beats as new scenes in the same dreamgirl project — new
`.tnz` per beat, levels in `drawings/`, renders to `outputs/`. Keep the
grid method for generating drawings (conditioned on the approved sheet),
but time and frame them in Tahoma2D. **Body check every frame against the
approved sheet — never slimmed.** The back-view gap (no back-view grid)
stays a logged gap; don't fake it in Tahoma2D either.

### Montray v3 (smoothness rebuild)
Your smoothness bar (V4/V5) is exactly what the Xsheet is for: put the
skate drawings on twos, use peg easing + squash/stretch + overshoot on the
board and body, onion skin on for every inbetween. Measure drawings per
second from the rendered files — never below 12. Render headless with
`render-scene.sh` and gate the frames own-eyes before any clip.

### 000B v2 (blue-flame + zombie-overlay fix)
Build the fixed beat as a Tahoma2D scene so the flame and zombie overlays
are real levels on real columns (not composited by hand in ffmpeg). One
column per layer, camera locked to the cut's resolution so the framing
can't jump between versions. Render, gate, then clip.

### Future 2D lanes
Same pattern: grid → level sequence (transparent backgrounds) → scene →
Xsheet on twos → headless render → own-eyes gate → clip → land the scene +
frames + clip in the repo on the cut's branch. Copy the Ozzie test project
layout. If a step can't be done in Tahoma2D, say so plainly with the exact
blocker — don't hand-tool around it.

## The rules that still bind (nothing about Tahoma2D changes them)
- **No Blender in the intro.** 2D douga only. Mirror/guardian is the
  exception by design.
- **Tweening, not interpolation.** No RIFE, no AI frame blending.
- **12 drawings per second minimum**, measured from the files.
- **No slimming, ever.** Physique is identity; check every frame against
  the approved sheet.
- **Safety check before showing or staging** (flash / WCAG + Japan).
- **Own-eyes gate every frame** before a clip is claimed done.
- **Everything lands in the repo** — scene, level, frames, clip.
