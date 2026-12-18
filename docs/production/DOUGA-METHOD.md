# DOUGA METHOD — how the repo draws the in-between drawings (no hired animator, no hand drawing)

Owner order, Dec 18 2026 (verbatim in `docs/WORK-LOG.md`): "we're not gonna hire an animator ... and I'm not gonna
hand draw them. We're gonna do it in the repo how ... you can use Blender, you can use Grease Pencil, you can use AI
generation, you can use a mix and match of all the industry standard stuff and experimental stuff and AI stuff ...
and log all this in the repo and document it as the standard in the gate".

## What the audit of the repo and its git history found (Dec 18 2026)

| route already in the repo | what it is | can it make CUT 001R's drawings here? |
|---|---|---|
| CUT 101 v4 genga + douga | made with a built-in image-generation tool in an earlier environment, conditioned on the official sheets, eye-gated | no: that tool is not in this environment |
| `tools/free-image-gen` | CPU Stable Diffusion 1.5 img2img | no: 40 to 60+ minutes per image, and AI on Tammy's face is banned (LIKENESS LAW) |
| `episodes/ep01/cut001-tammy-weight-shift` (72 frames) | one painted figure bent as a single piece | no: owner rejected it as a warp |
| pieces-v2 kit (`DG_TAMMY_FRONT_*` mouths and eyes) | cut-out pieces | no: a different art style from 001R |
| blink v4 redraw (`tools/blink/render.py`) | lids drawn by code onto the locked art, measured from her own lashes | yes, and the owner approved it (Dec 14) |
| Blender puppet `cut001r_v2_blinkfix.blend` | six fixed drawings moving on twos | it is the base; moving its pieces is not a drawing (REAL DRAWINGS LAW) |

One-line conflict, flagged: the owner allows AI generation, but the LIKENESS LAW bans AI on Tammy's face and the
tweening law bans AI inbetweeners, and no image model runs here anyway. So the repo route is the one the blink
proved: **trace the locked art into clean shapes and draw each frame fresh by code, on a tween curve.**

## The method: DOUGA REDRAW (`tools/douga/douga_redraw.py`)

Per cut, a `douga.json` names the source layer, the output folder and the motion. Per frame:

1. Trace: her hair is found on the locked puppet frame (its blue and pink strands, its light strands, its dark
   line art) and traced into vector shapes: the silhouette, 8 fixed colour levels (k-means once on frame 1, in
   Lab, so the palette never drifts) and the line layer.
2. Pose: every shape point is moved on a follow-through and breath tween curve. Sway grows toward the tips
   (`s^1.6`), lags the root by phase (0.9·s), has two periods (38 frames and 0.53 of that) so it never loops
   visibly, and is pinned to zero where the hair touches her body. Breath lifts the tips on a 48-frame cycle.
3. Draw: the shapes are filled fresh at 4x and brought down (flat cel colour, the line on top), and placed
   behind her body. The old hair pixels are removed from the base first, so nothing of the old drawing is
   slid or stretched.
4. The face, eyes, skin and body are never touched (LIKENESS LAW). The blink stays the blink v4 redraw.

Every frame is a different drawing of the hair, drawn on ones: 96 drawings, 95 new beyond frame 1.

## The gate (`tools/douga/douga_gate.py`)

For every frame a cut claims as a new drawing, the drawn layer is lined up to the frame before with an affine
fit (which takes out any slide, turn or zoom of the whole piece). The share still different must be at least
0.4% of the region at >30/255, or the frame FAILS as a moved or held picture. Claimed frames must match the
"exposures" frame map that the drawing-rate count reads. The tool file is scanned for banned interpolators.
Self-test: pointed at the old puppet layers (`--against layers/character`) it must FAIL. It writes
`DIFF-REPORT.md` and `contact-sheet-douga.jpg` beside the cut.

## Honest labels

- Established: the counter reads 96 drawing changes in 96 frames (24 a second) for CUT 001R; the gate passes
  with a smallest frame-to-frame change of about 0.5%; the self-test fails as it should.
- Testable, needs the owner's eye: whether this hair redraw reads as drawn animation at full speed. It is a
  re-inked re-pose of her traced hair, not a strand-by-strand hand pose. If it reads as a bend, it goes back.
- Still owed in 001R: the gaze travel f49 to f61 (the iris is about 30 px, so a redraw risks likeness), the body
  and shoulder breath redraw, and the mouth.

## To use it on another cut

Write `douga.json` (source, out, pattern, frames, palette frame, shoulder line, amplitude, period), run
`python3 tools/douga/douga_redraw.py <cut>/douga.json`, point the cut's `exposures` at the new drawing ids and
add a `douga` block to `drawings.json` (see CUT 001R), then run the gate. Raise the cut's floor in
`docs/production/standards-floor.json` and lock it with `python3 tools/standards/ratchet.py --lock`.
