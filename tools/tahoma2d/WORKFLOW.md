# Grid method → Tahoma2D workflow

The old way (grids + ffmpeg alone) is why likeness drifts and framing jumps:
a grid is one image, the cells get cropped by hand, and ffmpeg just stitches
them. Tahoma2D replaces the hand-cropping and the stitching with a real
animation app — same drawings, same grid method, but timed on an Xsheet,
framed by a camera, and rendered by a real compositor.

## The workflow (one beat = one scene)

### 1. Make the grid (unchanged)
Generate the beat's grid the usual way — one image of 12 drawings,
conditioned on the official sheet / approved portrait. Same as before.
**Body check first:** the grid must match the approved sheet exactly —
never slimmed (NO-SLIMMING LAW). A slimmed grid is rejected before it
ever reaches Tahoma2D.

### 2. Cut the grid into a level (replaces hand-cropping)
Crop the 12 cells into a numbered sequence. Name it like a Tahoma2D level:

```
<character>_<beat>.0001.png … <character>_<beat>.0012.png
```

Two dots before the extension (`..png` in the scene path) = an image
sequence in Tahoma2D. Keep the cells **RGBA with a transparent background**
wherever possible — that is what lets the scene's diary-pink background
show through. An opaque cell hides the scene background (the test scene's
grey-pink border is the source cell's own background, not a render error).

Put the sequence in the project's `drawings/` folder:

```
tahomastuff/projects/dreamgirl/drawings/ozzie_a.0001.png …
```

### 3. Build the scene (GUI or script)
**GUI:** open Tahoma2D, open the Dream Girl project, create a scene in
`scenes/`, add the level as a column, place the cells on the Xsheet
(2 frames per drawing = on twos @ 24fps), set the camera to the cut's
resolution, set the scene background to diary pink `#FFDCE9`
(255, 220, 233).

**Script:** `build_scene.py` in this folder builds a valid `.tnz` from a
level sequence (TOStream 71.1 — no `<?xml?>` header, root
`<tnz framecount="N" version="71.1">`, level `<info dpix dpiy/>`, cell
`<cell> row count <level id/> fid inc </cell>`, and a `<fxnodes><terminal>`
for every column or the render comes out blank). Copy and adapt it; the
Ozzie test scene (`dreamgirl-project/scenes/ozzie-test.tnz`) is the working
example.

### 4. Time it on the Xsheet (the part ffmpeg could never do)
- **On twos:** each drawing held 2 frames (12 drawings = 24 frames @ 24fps).
  That is the show standard — **never below 12 drawings per second**.
- **Tweening, not interpolation:** move the peg (position / rotation /
  scale) between keys with easing, squash & stretch, overshoot, anticipation.
  **Banned:** RIFE, AI frame interpolation, pixel blending. Every inbetween
  is a clean solid drawing.
- **Onion skin** on while drawing inbetweens, so the next drawing stays
  on-model. That is the likeness guard the grid method was missing.

### 5. Render headless (the lane path)
```bash
bash tools/tahoma2d/render-scene.sh \
  <ABSOLUTE path to scenes/<cut>.tnz> \
  <ABSOLUTE path to outputs/<cut>.png> 1 <LAST_FRAME>
```
**Absolute paths only** — relative paths hang tcomposer forever (see
README.md). The wrapper retries up to 3 times (quota-wall write flicker).
Output is `…png.0001 …png.NNNN`.

### 6. Gate the frames (own-eyes, before any clip)
- Open the rendered frames. Check **likeness** (face, body, skin tone vs
  the approved sheet/portrait), **framing** (character placed, nothing cut),
  **movement** (each drawing a different pose — not a held frame).
- Measure **drawings per second from the files** (unique drawings ÷ seconds).
  Never below 12. Never guess the number.
- Run the safety check (`check_flash.py`, WCAG + Japan) before showing or
  staging anything.

### 7. Assemble the clip
```bash
ffmpeg -y -framerate 24 -i outputs/<cut>.%04d.png \
  -c:v libx264 -pix_fmt yuv420p -movflags +faststart <cut>.mp4
```
Probe the audio stream before calling a clip silent — generated video can
bake in an audio track unasked.

### 8. Land it in the repo
Stage the scene (`.tnz`), the level, the rendered frames, and the clip on
the cut's branch. The test project in `dreamgirl-project/` is the template
for what a landed scene looks like.

## Cameras, backgrounds, and the pink rule
- **Camera:** one camera per scene, set to the cut's resolution
  (1280×1280 for the intro tests). The camera is the framing — if a shot
  jumps, fix the camera, don't re-crop the drawings.
- **Background:** the scene background colour is diary pink `#FFDCE9`.
  It only shows where the level is transparent, so keep cells transparent
  or add a solid pink image level on the bottom column.
- **Intro language:** B&W manga + pastel pink anchors, always returns to
  pink + B&W, ends on the title card. No Blender in the intro (2D douga
  only) — the mirror/guardian Blender scene is the exception by design.

## Lip sync (Rhubarb, bundled — the G2 gap-closer)
Tahoma2D ships Rhubarb Lip Sync 1.13.0 (`…/Tahoma2D/usr/bin/rhubarb`).
Feed it the dialogue audio + a mouth-shape set and it outputs the phoneme
timing; Tahoma2D applies it to a mouth level on the Xsheet. Voices still
need the owner's decision (donor clips) — Rhubarb is the tool, not the voice.

## When to use Tahoma2D vs the old way
- **Use Tahoma2D** for every 2D beat from now on: Ozzie v2, Montray v3,
  000B v2, and all future 2D lanes. The Xsheet + camera + onion skin is
  the likeness and framing control the show was missing.
- **ffmpeg alone** is still fine for stitching already-rendered frames into
  a clip, and for the final encode. It is not a compositor and not a timer.
- **Blender** stays for the 3D work (mirror/guardian, rigs) and is still
  banned from the intro.
