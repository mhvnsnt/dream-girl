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
   line art) and traced into vector shapes: the silhouette, 12 fixed colour levels (k-means once on frame 1, in
   Lab, so the palette never drifts) and the line layer.
2. Pose: every shape point is moved on a follow-through and breath tween curve. Sway grows toward the tips
   (`s^1.6`), lags the root by phase (0.9·s), has two periods (38 frames and 0.53 of that) so it never loops
   visibly, and is pinned to zero where the hair touches her body. Breath lifts the tips on a 48-frame cycle.
3. Draw: the shapes are filled fresh at 4x and brought down (flat cel colour, the line on top), and placed
   behind her body. The old hair pixels are removed from the base first, so nothing of the old drawing is
   slid or stretched.
4. Her head stays her locked painted art. Above the shoulder line (`keep_above_y`, 330 px in 001R) the
   painted crown and bangs are kept exactly, with a 24 px soft seam (`keep_feather`) into the redraw below.
   The redraw only draws the hair that moves: the lengths over and past her shoulders.
5. The face, eyes, skin and body are never re-filled (LIKENESS LAW). The blink stays the blink v4 redraw.

Owned mistake, Dec 18 2026: v6 re-filled ALL of her hair, crown and bangs included, with 8 flat colours, which
lost the painted strands and left a pale edge where her face meets her hair. Cause: I checked the moving tips
zoomed in and never her whole head at full size. Fix: the head is kept (step 4) and the gate's HEAD GUARD fails
any frame where a visible pixel above the seam differs from her locked head (it reads about 60,000 such pixels
on v6, 0 on v7).

## The gaze redraw (`tools/douga/gaze_redraw.py`)

Her eyes look toward the tablet (screen right) until f48, travel to camera from f49 to f61 on a smoothstep ease,
and land on her approved drawing at f61. All numbers are read off f1's pixels (the `gaze` block of `douga.json`):
the eye boxes, the iris circles. Per frame:

1. Each eye is found by matching f1's eye patch at several sizes (0.85 to 1.30) near where it was; a match
   under 0.6 stops the run.
2. Row by row through the iris circle, the iris run is bounded by her own whites (bright, unsaturated, outside
   the catchlight), the gap it leaves is filled with that row's white, and the iris row is re-drawn the gaze
   distance along with a 1 px soft edge. Nothing is written past the old iris or over her lids and lashes.
3. A 0.6 px soften on the changed pixels only.

It is her own painted iris re-placed row by row, not a generated eye (LIKENESS LAW). The gate checks that
every frame before f48 has her eyes drawn at the side gaze, every frame from f61 is her approved drawing
exactly, and no pixel changed outside her face box.

Every frame is a different drawing of the hair, drawn on ones: 96 drawings, 95 new beyond frame 1.

## The breath redraw (`tools/douga/breath_redraw.py`)

Her shoulders and the top fold of her sweater rise and fall with her breath, on the same 48-frame curve as the
hair redraw (t = frame - 1), up to 2.5 px at the shoulders and 2.2 px at the fold (`breath` block of
`douga.json`). Per frame, on that frame's own pixels:

1. The edges are found, not measured by hand: the shoulder line is where her body (not hair) meets hair or the
   room with her skin just inside; the fold is where the dark sweater (at least 12 of 14 px dark) meets her
   skin. Columns whose edge jumps away from their neighbours' median (a tattoo, the bat pendant, the
   cleavage line) are dropped, twice, so only the true contour is drawn.
2. Column by column, the contour band (her own ink line and the few painted pixels inside it, 7 px at the
   shoulders, 8 px at the fold) is re-placed d px higher with sub-pixel sampling. The painting inside her body
   is held, as a held cel with a redrawn line would be.
3. Each run of columns tapers to zero over 12 px at its ends, so no step shows where a contour meets her hair
   or arm. Nothing above y=330 is touched, so her face and head never change.

Honest label: this is her contour re-placed by a couple of pixels per frame, not a fully redrawn body. It is
there so she breathes; the hair redraw carries the drawing count.

## The mouth redraw (`tools/douga/mouth_redraw.py`)

CUT 001R is silent (script D-03: "the mouth stays in the neutral -> soft-smile set"; Scene 1: "A tiny
smile."). Her approved mouth holds until f61, when her eyes land on camera; then a soft smile eases in by f72
and holds to the end. Her mouth box and her two lip-line corners are read off f1 (`mouth` block of
`douga.json`). Per frame:

1. Her mouth is found by the same multi-scale match of her own f1 patch as the gaze (under 0.6 stops the run).
2. Column by column across her mouth, her own column (lips, lip line, the skin just above and below) is
   re-placed u(x) px higher: 0 at the middle of her mouth, rising as the square of the distance to the full
   lift (3 px) at each corner, falling back to 0 half a mouth-width past the corner. Sampling never reads past
   the bottom of the box, so her jaw line is never pulled in (an early try notched it; fixed and checked).

Honest label: it is her own lips with the corners turned up a few pixels, not a newly drawn mouth shape. It
reads as the tiny smile the script asks for; a bigger expression would need a real new mouth drawing.

## The gate (`tools/douga/douga_gate.py`)

For every frame a cut claims as a new drawing, the drawn layer is lined up to the frame before with an affine
fit (which takes out any slide, turn or zoom of the whole piece). The share still different must be at least
0.4% of the region at >30/255, or the frame FAILS as a moved or held picture. Claimed frames must match the
"exposures" frame map that the drawing-rate count reads. The tool file is scanned for banned interpolators.
HEAD GUARD: above the seam her head must equal the locked art in every frame. GAZE: see above. BREATH: every
frame with breath over 0.3 px must have her contour redrawn, and nothing may change outside her body box.
MOUTH: her approved mouth exactly through the smile start, the smile drawn on every frame from its end, and
nothing changed outside her face box.
Self-test: pointed at the old puppet layers (`--against layers/character`) it must FAIL. It writes
`DIFF-REPORT.md` and `contact-sheet-douga.jpg` beside the cut.

## Honest labels

- Established: the counter reads 96 drawing changes in 96 frames (24 a second) for CUT 001R; the gate passes
  with a smallest frame-to-frame change of about 0.5%; the self-test fails as it should.
- Testable, needs the owner's eye: whether this hair redraw reads as drawn animation at full speed. It is a
  re-inked re-pose of her traced hair, not a strand-by-strand hand pose. If it reads as a bend, it goes back.
- Testable, needs the owner's eye: whether the gaze travel reads as her looking up from the tablet.
- Still owed in 001R: nothing on the douga order; the owner's eye on the whole cut.

## To use it on another cut

Write `douga.json` (source, out, pattern, frames, palette frame, shoulder line, amplitude, period), run
`python3 tools/douga/douga_redraw.py <cut>/douga.json`, point the cut's `exposures` at the new drawing ids and
add a `douga` block to `drawings.json` (see CUT 001R), then run the gate. Raise the cut's floor in
`docs/production/standards-floor.json` and lock it with `python3 tools/standards/ratchet.py --lock`.
