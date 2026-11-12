# Tutorial steps — Tammy rig v3 hair/face redo (PR #9)

Step-by-step visible record of following the Shonzo + Kumo Blender tutorials on the
Tammy rig, per the owner's 2026-11-11 20:16 CT order: full transcripts read, steps done
IN ORDER in Blender on the confirmed v3 base, a render after EVERY step, each render
gated by own eyes before the next step. No rebuild from zero — every step is layered
onto the confirmed base (owner no-restart rule, 2026-11-11 21:55 CT).

## Shonzo — "New Anime Style 3D Modeling - BLENDER Guide" (youtu.be/HHCGrbeTWww)

| Step | Render | Verdict |
|---|---|---|
| S01 reference + placeholder shape | step-01-reference-overlay.png | PASS as reference record (V4 deltas logged) |
| S02 mouth early | step-02-mouth.png | PASS as placement record (thin lips -> K05) |
| S03 nose | step-03-nose.png | PASS with minor note (tip blobby, flat in profile) |
| S04 extrude + Subdivide rounder-inside | step-04-vertex-lines.png | Face PASS; hair tubes FAIL flat-strap check -> S05 |
| S05 STOP-BUMPY (23:31) | step-05-stop-bumpy-34.png, step-05-stop-bumpy-back.png | PASS — tubes rounder (seg 8->12 + Subsurf); back curtain layout -> K11 |
| S06 pivot control (25:18) | step-06-pivot-check.png | PASS as verification — taper pivots on the midline, symmetric |
| S07 STOP-HAIR-DEFORMING / HOOK (31:01) | step-07-hook-headturn.png | PASS — Wiggle state was all-zero (sim never ran); build now initialises it, head-turn sim runs clean |
| S08 face shape / flat frontal plane (39:25) | step-08-flat-plane-front.png, step-08-flat-plane-34.png | PASS — frontal plane flat, rounding at the jaw sides |

## Kumo — "How to make Anime girl in Blender - Blender 4.2" (youtu.be/Zypg4G1UKtQ)

| Step | Render | Verdict |
|---|---|---|
| K01 face extrude-following-shape | step-k01-face-shape-profile.png | PASS — smooth convex profile |
| K02 12-vertex eye circle | step-k02-eye-circle.png | PASS — round large glossy eye, iris ~61% of eye width |
| K03 sphere eyeball + face snapping | step-k03-eye-snap-34.png | PASS — decal sits ON the membrane, foreshortens naturally |
| K04 extrude eye + connect middle | step-k04-eye-bridge.png | PASS — bridge clean, eyes symmetric |
| K05 nose + 15-vertex mouth | step-k05-fuller-lips.png | PASS — CLOSED lips redrawn full/plump from V4 (was a thin orange line) |
| K06 jaw connect + fill gap | step-k06-jaw-front.png, step-k06-jaw-34.png | PASS — taper 17%->26% reaching the cheeks; face slim, V4-like |
| K07 eye loop + smooth | step-k07-eye-loop.png | PASS — loop clean, no lumps |
| K08 forehead + Slide Relax | step-k08-forehead.png | PASS — forehead smooth |
| K09 eye socket | step-k09-eye-socket-34.png | PASS — socket reads with depth |
| K10 hair circle-curve volume | step-k10-hair-cap-volume.png | PASS — cap holds rounded volume |
| K11 strands convert/split/extrude + Subdiv | step-k11-back-strands.png, step-k11-back-34.png, step-k11b-back-strands.png | PASS-WITH-NOTE — dead-straight bottom edge gone (staggered feathered ends); mid-drape separation -> K16 |
| K12 base colors | step-k12-base-colors.png | PASS — skin warm brown held, cobalt hair, knit reads (dress boxy note carried) |
| K13 Solidify outline | step-k13-outline.png | PASS-WITH-NOTE — outline continuous, weight light -> K18 |
| K14 paint eyes/lashes | step-k14-eyes-lashes.png, step-k14b-eyes-lashes.png | PASS — eyes/lashes final match V4; blush hatching jittered (was parallel rules) |
| K15 shadows ear/neck | step-k15-neck-shadow.png | PASS — neck shadow under the chin reads with depth |
| K16 hair gradient + highlights | step-k16-hair-sheen-34.png, step-k16-back-strands.png | PASS (band) — zigzag headband gone, soft sheen; mid-drape strand separation OPEN (needs drawn strand lines, recorded) |
| K17 shadows on clothes | step-k17-clothes-shadow.png | PASS — dress cel shading reads, not flat |
| K18 2D finish: shader texture + sketchier outline | step-k18-outline-34.png, step-k18-outline-full.png | PASS — clear cel outline, subtle hand-drawn wobble, no gaps/doubling |

## The rig

- `rig/tammy-3d/tammy_rig_v3.blend` — the promoted v3 blend (all steps applied).
- `rig/tammy-3d/proofs-v3/` — v3 proof set (turnaround, head, hair crops, penetration JSON).
- Build: `tools/rig/build_tammy_rig_v3.py` + `tools/rig/v3/hair_v1shape.py` +
  `tools/rig/v3/draw_face_v3.py` + `rig/tammy-3d/textures-v3/`.
