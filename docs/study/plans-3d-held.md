# 3D Plans — HELD for the Owner Lifting the 3D Pause

STATUS: **ALL HELD** by owner order 2026-11-14 ~19:19 CT — NO 3D Blender work, NO rigs right now. These are WRITTEN PLANS ONLY. Nothing below has been executed on any Blender file. Each plan lists its trigger, its inputs, its first step, and its done-when. When the owner lifts the pause, the lane for that plan starts at Step 0 — never from the top of the study, never by re-deriving finished work.

## Plan A — 2AM RE method on Tammy's face

Full plan: study `docs/study/shorts-study-20261114.md` §9 (Application). This entry is the trigger card, not a duplicate.

- **Trigger:** owner lifts the 3D pause.
- **Inputs:** v3 copy `work/tammy_face_re.blend` (sha256-verified against the v3 base, sits unused in `~/workspace/_shorts-study-20261114/work/`); measurement script `work/scripts/measure_face.py` (written, NEVER RUN); target art = Tammy's V4 sheet + settei, side by side, never overlay-traced.
- **First step:** run `measure_face.py` on the v3 copy (nose tip/width, eye-line deepest points + eye gap, mouth center/width, lid line, brow ridge, chin, profile silhouette, left/right x-extents at five z-bands).
- **Then:** microscopic investigation of the approved 2D art → diamond mouth loop + circular lip loops, eye loop + supporting eye loop + brow ridge as geometry, thin nose flow, profile rule, lip-width rule (lips slightly narrower than the eye gap), pout corners down. NO rebuild from a plane — the face already exists (owner NO-RESTART rule).
- **Done-when:** before/after renders (front + 3/4 + profile, base-fix camera recipe) pass the owner's eyes — the face reads as Tammy from all three angles, with the §9 defects fixed.

## Plan B — Flattice-equivalent lattice (clean-room, built-in Blender only)

Source: Professor Goo §5. Flattice itself is $2 — NEVER bought, per the owner's paid-tool law. The concept is rebuilt from built-in tools.

- **Trigger:** owner lifts the 3D pause.
- **Inputs:** v3 copy (same as Plan A). Blender Lattice object + shape key + vertex group + driver (all built-in).
- **Build:** Lattice with few subdivisions + a shape key flattening it to a 2D plane, parented to the head bone; vertex group weight-painted from the 3D cursor at chin height (everything above the chin fully affected, smooth falloff below into hair/neck); a custom-property slider on the head bone driving the shape key. It disconnects the face's focal length from the camera's — a fake orthographic face inside a perspective shot.
- **First step:** add the Lattice object + shape key on the v3 copy.
- **Done-when:** before/after renders show the face reading clean at angles (the face-reads-wrong-at-angles problem is a perspective problem, not a modeling problem — sculpting cannot fix it).

## Plan C — UQ Paint normal-map recipe (Tammy's dress + Quezada's tee)

Source: 2AM fabric §8. UQ Paint is a FREE Blender add-on, needs Blender 5+ (ours is 5.2.4).

- **Trigger:** owner lifts the 3D pause.
- **Inputs:** Tammy's dress mesh + Quezada's tee mesh; UQ Paint (free, install when the plan starts — not before).
- **Recipe:** new material → UQ Paint tab → Quick UQ Paint Node setup. Base fabric layer first: generated "wave" layer, channel Normal, 2K — scale until the ribbed-knit stripe reads (fix UVs if the stripes don't run the same way on both sides). Then a Normal-channel layer for creases: Paint Hard Pressure brush, hold Ctrl before drawing to flip direction; Erase Soft to diamond-shape, Blur, Smirr for branching strands. Crease stamp: soft circle on black, squished, Anchored stroke, Ctrl to push outward. Creases where fabric gathers — under the bust, midsection stretch, collar — asymmetric on purpose (straight one side, curved the other). Bake the normal channel (2K), plug into a Normal Map node (color space non-color).
- **Warning:** the displacement check auto-creates a Subsurf modifier that REMAINS even when unchecked — remove it manually.
- **First step:** install UQ Paint (free) + Quick UQ Paint Node setup on the dress.
- **Done-when:** the fabric reads (ribs, quilt, creases) in renders with zero added geometry — painted normals, not sculpted geometry, not a sim.

## Plan D — Powercreep checklist as 3D geometry

Source: 2AM powercreep §7 (Leia / PGR breakdown). Runs inside Step 3 face work, after Plan A.

- **Trigger:** owner lifts the 3D pause (Step 3 face work).
- **Inputs:** the RE-method face from Plan A.
- **Checklist:** layered eyes (front layer, middle pupil with emission shining through, back layer, sparkle effects); star/gradient iris with painterly strokes; full-array needle lashes (upper dark, lower lighter); glitter speckles on lashes/iris/blush/eyeshadow; strand-built hair (big/medium/small/teeny-tiny); flat front-view face plane with the nose moved up and squished (not sharp/protruding — PGR prioritizes the front view).
- **First step:** layered eye structure on the Plan A face.
- **Done-when:** the eyes read as Tammy's with the layered structure, and the face holds the flat front-view plane.

## Plan F — Short-hair topology: cap from a plane + locks from boxes

Source: Kensyouen_Y "3D Model Topology 1 | Short Hair" (QjwhdX6AHnU, 57s). Full note: `docs/study/shorts-study-topology-short-hair.md`.

- **Trigger:** owner lifts the 3D pause.
- **Inputs:** a test head (any character head copy — never the live base); the video's frames as the side-by-side reference (contact sheet in the lane workdir `~/workspace/_shorts-study-topology-20261116/work/frames/`).
- **Method:** (1) Cap first: subdivided plane (4×7 quads) bent over the head into a dome — even square quads, rings around the head, loops from the crown down, following the fall. The cap closes the head so no scalp shows. (2) Bangs cut INTO the cap as vertical slits — strands stay connected at the top, taper to points. (3) Locks from boxes: each lock starts as a subdivided box (6 loops along the length), shaped into a leaf, folded down the middle (V cross-section, center ridge), tapered to a point with a flick at the tip. Side locks start as thin 1-column ribbons curving into J-hooks. (4) Layer the locks like shingles over the cap, tips at different lengths, curling different ways — the bottom edge stays ragged, never a straight cut.
- **First step:** build the cap + ONE lock from a box on the test head, and gate it own-eyes against the video's frames (cap grid even, lock has a center ridge and real thickness, no flat card) — before touching any character.
- **Then:** Terico's short fade first (the cast's short-hair character — cap + cut-in strands, no long locks). NOTHING ELSE is applied without the owner's call: NOT the afro (different character, different art style — separate work, untouched by this study); NOT Tammy now (her hair is approved as-is; only if a V2 of her hair is built with this method, his call); dreads UNKNOWN (owner has not ruled whether this construction works for dreads); Valerie and Megami's bun not decided.
- **Done-when:** the hair reads as separate layered locks with clean loop flow following the fall, no helmet mass, silhouette bigger than the skull, ragged lock-tip bottom edge — gated own-eyes against the video's final frames (grey wireframe back + side).

## Plan E — Face-base method from a plane (S3ZGQ) — DO NOT USE FOR TAMMY

Source: related video 2AM "How to Make 3D Anime Faces Like a Pro" (S3ZGQwTwn6Q). Plane → kite-shield → sculpt → crease → knife → eye holes → lashes/brow/iris/crease → mouth box → ear → back-of-head puzzle → polish. Triangles break the quads-only dogma.

- **Trigger:** ONLY if a NEW face is ever built from scratch, on owner order only.
- **Why it is here:** so no lane re-derives it. Tammy's face already exists — the work is the RE optimization pass (Plan A), not a from-plane rebuild (owner NO-RESTART rule).
