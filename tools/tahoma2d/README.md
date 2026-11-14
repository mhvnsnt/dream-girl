# Tahoma2D — the show's 2D animation app (wired in 2026-11-12)

Tahoma2D **1.6.3** — free, open source, OpenToonz / Studio Ghibli lineage.
It is the gap-closer for the show's missing 2D animation app (show-bible audit
G1): grids + ffmpeg alone is why likeness drifts and framing jumps. Tahoma2D
gives the lanes a real Xsheet, onion skin, pegs, cameras, and a headless
renderer — the same tool family Ghibli's pipeline comes from.

**No account. No licence key. No secrets.** Tahoma2D is free software.

## Install

```bash
bash tools/tahoma2d/install-tahoma2d.sh
```

That downloads the official 1.6.3 release from GitHub
(`tahoma2d/tahoma2d`, tag v1.6.3), verifies its sha256
(`6ca47492…f1561`), extracts the wrapped AppImage with
`--appimage-extract` (**no FUSE needed** — OpenToonz was blocked on this VM
for lack of `/dev/fuse`; the extract route works), and installs to:

- **Install:** `~/workspace/tools/tahoma2d/Tahoma2D/`
- **GUI:** `…/Tahoma2D/usr/bin/tahoma2d`
- **Headless renderer:** `…/Tahoma2D/usr/bin/tcomposer`
- **Lip sync (bundled):** `…/Tahoma2D/usr/bin/rhubarb` — Rhubarb Lip Sync
  1.13.0, the G2 gap-closer, already inside Tahoma2D.
- **Bundled ffmpeg/ffprobe:** `…/Tahoma2D/usr/bin/ffmpeg` (also usable for clips)
- **Studio root:** `…/Tahoma2D/tahomastuff/` (`TAHOMA2DROOT`)
- **Dream Girl project:** `…/tahomastuff/projects/dreamgirl/`

The script also fixes the one system gap on this VM: `tcomposer` needs
`libOpenGL.so.0` (the system only has `libGL.so.1`). It reuses the studio
stack's syslibs copy, or pulls the file from the Ubuntu `libgl1-mesa` .deb,
into `…/Tahoma2D/lib/`. The render wrapper adds that dir to
`LD_LIBRARY_PATH` automatically.

The binary itself is **not** committed to git (500MB+). This script
reproduces it from the official release any time. The repo holds the script,
the docs, the test project, and the proof render.

## Open it

**GUI (draw / animate / time the Xsheet):**

```bash
xvfb-run -a ~/workspace/tools/tahoma2d/Tahoma2D/usr/bin/tahoma2d
# or on a real display: ~/workspace/tools/tahoma2d/Tahoma2D/usr/bin/tahoma2d
```

Open the Dream Girl project (`tahomastuff/projects/dreamgirl/`), then a scene
in `scenes/`. Draw on raster levels (the grid cells go in as a level
sequence), time them on the Xsheet, set the camera, render.

**Headless render (the lane path — no GUI needed):**

```bash
bash tools/tahoma2d/render-scene.sh \
  ~/workspace/tools/tahoma2d/Tahoma2D/tahomastuff/projects/dreamgirl/scenes/ozzie-test.tnz \
  ~/workspace/tools/tahoma2d/Tahoma2D/tahomastuff/projects/dreamgirl/outputs/out.png 1 24
```

That renders frames 1–24 to `out.0001.png … out.0024.png`. Then assemble a
clip with ffmpeg (see WORKFLOW.md).

## THE ABSOLUTE-PATH RULE (read this before you render)

**tcomposer hangs forever if the scene is given as a relative path.**
Its project-resolution walk-up loop spins and never returns (main thread
burns CPU, 0 frames, no error). Passing the **absolute** scene path fixes it
instantly (0.10s for a blank scene, ~2.4s render + ~13s save for 24 frames
at 1280×1280). `render-scene.sh` absolutises both paths for you — use it,
don't call `tcomposer` bare with a relative path.

Two more gotchas, both handled by the wrapper:

- **tcomposer needs an X display even headless** — run under `xvfb-run -a`
  (same as Blender headless). There is no `offscreen` Qt plugin in this build.
- **Large PNG writes can hit the disk-quota wall** (`libpng error: Write
  Error`, exit 134) even with 29G free. The wrapper retries up to 3 times;
  a re-run completes the render.

## Proof (own-eyes gated 2026-11-12)

Test project: `tools/tahoma2d/dreamgirl-project/` — the Dream Girl project
with the Ozzie test scene:

- **Scene:** `scenes/ozzie-test.tnz` — 24 frames @ 24fps, 1280×1280,
  12 Ozzie grid-a drawings on twos, diary-pink scene background.
- **Level:** `drawings/ozzie_a.0001.png … ozzie_a.0012.png` (the real grid-a cells).
- **Scene builder:** `build_scene.py` — builds a valid `.tnz` (TOStream 71.1)
  from the `konkomaji/opentoonz-mcp` reference format; reuse it for new scenes.
- **Rendered frames:** `outputs/out.0001.png … out.0024.png` — **24/24 valid**.
- **Clips:** `outputs/ozzie-test-24fps.mp4` (1s @ 24fps) and
  `outputs/ozzie-test-loop3.mp4` (3s looped). Both ffprobe-verified.

**Gate result: PASS.** Frame 1 vs frame 13 are different poses (real
movement through the 12 drawings); frame pairs are identical (correct
on-twos); **8/8 sampled pixels identical** between the source level and the
render — pixel-faithful, no drift, no scale/framing error. Ozzie's likeness
(B&W manga, durag, chains, physique) holds.

**One production note:** the scene background colour (diary pink #FFDCE9) is
set in the scene but hidden when the level is fully opaque — the test level's
own grey-pink background shows instead. For production, use levels with
**transparent backgrounds** so the scene pink shows through, or put a solid
pink image level on the bottom column. See WORKFLOW.md.

## How the lanes use it

See **WORKFLOW.md** (grid method → Tahoma2D, step by step) and
**HOW-TO-FOR-LANES.md** (the short brief for the Ozzie v2, Montray v3,
000B v2, and future 2D lanes).

## Reference

- Tahoma2D: https://tahoma2d.org / https://github.com/tahoma2d/tahoma2d
- `.tnz` format reference used by `build_scene.py`:
  `konkomaji/opentoonz-mcp` (`otmcp/tnz.py`, MIT) + OpenToonz v1.8.0 sources.
- Rhubarb Lip Sync (bundled): https://github.com/DanielSWolf/rhubarb-lip-sync
