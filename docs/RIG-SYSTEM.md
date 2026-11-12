# Dream Girl Rig System — 2D Cutout Puppets in Blender

How a locked Dream Girl settei becomes an animatable puppet. This system is
**wired from sources, not invented**: the structure is the Gumball production
puppet measured from the owner's own XFL files
([puppet-structure-gumball.md](puppet-structure-gumball.md)), the construction
grammar is the house standard already proven on Mochiichao
(`RIG-AND-SHEET-SPEC.md` §3, implemented there by BlairWitch), and the Blender
mechanisms are the ones the Blender Manual and Blender Studio document for
exactly this job.

Builder: [`rig/build_puppet_template.py`](../rig/build_puppet_template.py)
(deterministic — the template is rebuilt from code, never hand-edited).
Template file: `rig/DG_PUPPET_TEMPLATE.blend` · Test/proof puppet:
`rig/DG_TEST_PUPPET.blend` · Proof renders: `rig-proof/`.

Blender: **5.2.3 LTS** (owner's tools archive version), headless under
`xvfb-run -a env -u PYTHONPATH`.

---

## 1. From settei to puppet — the piece-cut checklist

A character's settei locks FIRST (likeness pipeline). Then the art is cut into
pieces — one Grease Pencil layer per piece, drawn in the piece's own local
space with its joint at the recorded pivot, exactly as the Gumball pieces are:

**Head comp** (nested inside the head bone's control):
- [ ] `head_base` — the head shape. Expression head-shapes (big-cheek, squash)
      are extra drawings of this same piece, swapped like Gumball's 5-frame
      `GB200_GB_HEAD` library.
- [ ] `ear.L` / `ear.R` — separate pieces, pivots at the head side.
- [ ] `nose` — own layer (it is the first thing a ¾ turn breaks).
- [ ] `blush` — own layer, soft fill, no line.
- [ ] `neck_cover` — the `HIDE_NECK` utility piece: a skin patch that covers
      the head/torso seam. Do not skip it; Gumball carries it on every view.
- [ ] Eye set (per eye, the sandwich — see §3): `eye_white`, `pupil`,
      `eye_lines`, `lid`.
- [ ] `brow.L` / `brow.R` — own layers, own bones.
- [ ] Mouth library (see §2) — one piece, 10+ drawings.
- [ ] Hair as a **piece set**, never one blob: `hair_front` (fringe/cap),
      `hair_side.L`, `hair_side.R` (locks), `hair_back` (mass behind the
      head). Back views get their own full-coverage `hair_back` + `head_base`
      drawings (§4).

**Body** (draw order mirrors both the Gumball master stack and the house
root stack `head / arm_front / torso / legs / arm_back`):
- [ ] `torso` (the BODYCOMP) — costume drawn on it is part of the piece;
      swappable costume items become their own layers above it.
- [ ] Front arm: `armF.R1` (upper), `armF.R2` (fore + hand) — drawn **in
      front of** the torso.
- [ ] Back arm: `armB.L1`, `armB.L2` — drawn **behind** the torso.
      (Gumball's front/behind duplicate trick: z-order is a property of the
      layer stack, decided at build time, never re-sorted mid-shot. Which arm
      is front is a per-character design decision recorded on the settei.)
- [ ] Legs: `leg.L1` thigh, `leg.L2` shin+shoe, `leg.R1`, `leg.R2`.
- [ ] `tail` / back anchor piece where the design has one.

**Pivot placement** (measured from the Gumball instances): every piece
pivots at the joint it rotates around — shoulder at the shoulder end of the
arm drawing, hip at the hip end of the leg, mouth at its anchor point on the
face, head at the neck. In Blender terms: the piece's strokes are weighted
1.0 to the bone whose head sits at that joint. If a drawing's pivot is wrong,
fix the drawing, not the rig.

**Naming** (house grammar, Gumball-derived): pieces are named for their
part and side (`armF.R1`, `eye_white.L`); library controls are `CTRL_*`;
view sets are prefixed `FR` / `TQ` / `BK` (the house view codes, with BK for
back). Character files are `DG_<CHARACTER>_PUPPET_v###.blend`.

## 2. The mouth library — one slider, the Flash `firstFrame` mechanism

Gumball's mouth is a 444-frame symbol; the animator keys which frame shows
(`loop="single frame"` + `firstFrame`). The Blender equivalent, per the
Blender Manual's Time Offset Modifier page — *"Fixed Frame mode … can be
handy for displaying drawings that will appear often … Think of switching
between predefined mouth shapes for instance … especially useful for
cut-out animation"*:

- The mouth is its **own Grease Pencil object** (`GP_<VIEW>_MOUTH`) with one
  layer, drawings on frames **1–10 in the Preston Blair order** (the house
  mouth-chart order): 1 REST · 2 B/MBP · 3 P/M · 4 N/S/T/D · 5 F/V · 6 O1 ·
  7 O2 · 8 U/W/Q · 9 L · 10 SMILE. Frames 11+ are the character's expression
  mouths in the fixed order recorded on her settei (Gumball's library runs
  to 133 labeled frames the same way: viseme sections first, then
  BIG_MOUTH / BIG_CHEEK / hold-pose sections).
- A **Time Offset modifier in FIX mode** is driven by the `MOUTH` integer
  custom property on the `CTRL_MOUTH` bone: `offset = MOUTH`. One slider —
  or keyframed values — swaps mouths. This is also the integration point
  for automated lipsync: the Blender Rhubarb LipSync add-on works by
  keyframing exactly this modifier's frame offset, so a Rhubarb pass can
  drive Dream Girl puppets without rig changes.

## 3. The eye system — sandwich + gaze + blink

Per the house spec §3b and Gumball's head comp (lines / white masks / pupils
as separate layers), each eye is four layers in `GP_<VIEW>_EYES`:

`eye_white` → `pupil` → `eye_lines` → `lid` (back to front).

- **Swaps:** states are drawings on frames 1–4 of every eye layer
  (1 OPEN · 2 HALF · 3 CLOSED/BLINK · 4 HAPPY-ARC), selected by the `EYES`
  property on `CTRL_EYES` driving the object's Time Offset modifier
  (`offset = EYES + 1`) — the same mechanism as the mouth. Layers that must
  vanish in a state (pupil and white in CLOSED) carry an **empty drawing**
  on that frame; Grease Pencil otherwise holds the previous drawing.
- **Blink:** a blink is keyframing `EYES` 0 → 2 → 0 across 2–3 frames
  (Gumball ships drawn blink in-betweens in `REF/EXTRAS/TWEEN_FOR_BLINK…`;
  a character whose settei includes a half-lid drawing uses EYES=1 as the
  in-between: 0 → 1 → 2 → 1 → 0).
- **Gaze:** pupils are weighted to `pupil.L` / `pupil.R` bones, which carry
  Copy-Location constraints (offset, world space) on `CTRL_GAZE`. Move one
  control, both pupils track — Gumball's independent `CLEAN_PUPILS` layer,
  as a control instead of hand-keying.

## 4. Views — built, not flipped, not spun

Gumball ships four complete puppets (master ¾, FRONT, FLOPPED, BACK);
turning is a cut between drawn view sets. The template does the same:

- Three art sets — `GP_FR_*`, `GP_TQ_*`, `GP_BK_*` — share **one armature**.
- `CTRL_VIEW`'s `VIEW` property (0 FR · 1 TQ · 2 BK, default 1 = the master
  ¾, as in Gumball where the ¾ puppet is the working puppet) drives
  `hide_render` / `hide_viewport` on the other sets.
- The **spin the owner saw** (grab the character, rotate in 3D, cones and
  all) is real — but the handle is the **`PUPPET` root empty**, not the
  armature: the armature and every GP object are parented to `PUPPET`, and
  rotating `PUPPET` spins the whole assembly in 3D with true parallax
  (pieces sit at small z-offsets: mouth/eyes in front of the face plane,
  back hair behind). Rotating the armature object alone does nothing —
  see gotcha §6.5. A turntable reads: front (cut to FR) → spin of the
  master TQ set (at 90° the flat puppet is edge-on — the honest side of
  a cutout mid-turn) → back (cut to BK, so the back is a drawn back, not
  a mirrored front). Per the house rule: **back views are built,
  not flipped** — `GP_BK_*` has its own head/hair drawings and empty
  face-feature objects.

## 5. Bones and controls

Armature `RIG` mirrors the Gumball tree: `ROOT → hips → spine → chest →
neck → head → head_top`, with `ear/brow/eye/pupil/mouth` under `head`,
`hair_front/hair_back/hair_side.*` under `head_top`, two-bone arms
(`arm_upper/arm_fore/hand`) under `chest`, two-bone legs
(`leg_thigh/leg_shin/foot`) under `hips`, and `tail` under `hips`.

The whole assembly (armature + all GP objects) is parented to the
**`PUPPET` empty** — the placement/spin root for the puppet in a shot:
move or rotate the character = transform `PUPPET`, never the armature
alone (§6.5).

Controls are pose bones with **custom shapes and theme colors** — the
colored cones: `CTRL_MOUTH` (cone, red theme), `CTRL_EYES` (cone),
`CTRL_VIEW` (cone), `CTRL_GAZE` (circle). Bone↔layer binding follows the
documented convention (Blender Studio rigging fundamentals; GP tooling):
**a layer's strokes carry a vertex group named exactly as their bone**,
weight 1.0, deformed by a Grease Pencil Armature modifier.

**Poses:** the `POSES_LIBRARY` action carries marker-labeled poses
(`STD_STAND`, `WAVE`, `AKIMBO`, `HEAD_TILT`) — Gumball's `POSES_LABELS`
timeline system in Blender terms. New poses are added as labeled frame
ranges of this action (or as Pose Library assets from it in the UI).

## 6. GPv3 gotchas (learned building this template — read before scripting GP)

Blender 5.x Grease Pencil v3 differs from every pre-4.3 tutorial:

1. **Fill is geometry, not material.** A curve renders a fill ONLY when its
   curve-domain `fill_id` attribute is != 0 (default 0 = never filled,
   no matter what the material says). The fill colour comes from the
   STROKE's own `fill_color`, not the material's. Give every filled stroke
   a unique `fill_id` (strokes sharing an id merge into one fill group
   with even-odd holes). Fill-only shapes (pupils, blush) also set
   `hide_stroke = True`. (Source: Blender developer release notes for
   5.1, Grease Pencil "New Fill Workflow".)
2. **Layer order is append order, bottom first.** The first layer added to
   a GP object renders at the BOTTOM of the stack. Append pieces
   back-to-front.
3. **Camera views are mirrored, correctly.** A camera at -Z looking at a
   character shows the character's right on screen-left — same as facing
   a person. VIEW codes refer to which drawing set is shown, not to
   screen geometry.
4. Run background Blender with `--factory-startup` (user addons can crash
   headless mode), under `xvfb-run -a env -u PYTHONPATH`.
5. **Rotating the armature object does not spin a GP puppet.** Armature
   deformation is evaluated relative between the GP object and the
   armature object, so a transform applied to the armature alone moves
   bones and reference frame together and renders pixel-identical
   frames (found in this template's first proof run: the 45°/90°
   turntable frames were byte-identical to the base frame). The fix is
   structural, not a setting: parent armature + GP objects to one root
   (here, the `PUPPET` empty) and rotate that.

## 7. Production flow (per character)

1. Settei locks (likeness pipeline) → 2. pieces drawn per §1 checklist in
all three views → 3. pieces loaded into a copy of the template (layers
already named, weighted, driven — art replaces the test drawings frame by
frame) → 4. mouth frames 11+ and expression head-shapes added in settei
order → 5. poses added to the action → 6. spot-check renders
(turntable + mouth strip + blink) before the puppet ships to a shot.

## 8. Sources

- Owner's production files: `GB200_ORIGINAL_PUPPET_GUMBALL_VERSION_008.fla`
  + XFL tree — full extraction in
  [puppet-structure-gumball.md](puppet-structure-gumball.md).
- House standard: `mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start`,
  `show/production/rigs/RIG-AND-SHEET-SPEC.md` (§3 puppet construction,
  §3b eye system, §3c Blair mouth chart, view codes) and
  `CAST-RIG-SPECS.md`; implemented for Mochiichao by BlairWitch
  (`mhvnsnt/BlairWitch`). This template is the Blender/Grease-Pencil
  implementation of the same grammar for Dream Girl.
- Blender Manual — Time Offset Modifier (Fixed Frame mode for mouth
  shapes / cut-out animation):
  https://docs.blender.org/manual/en/dev/grease_pencil/modifiers/edit/time_offset.html
- Blender Studio — Blender Fundamentals, Rigging: Weight Painting
  (bone↔vertex-group naming, Armature modifier):
  https://studio.blender.org/training/blender-fundamentals-45-lts/blender_4-5_lts_rigging_weight-painting/
- Blender Rhubarb LipSync add-on (keys the Time Offset frame offset /
  bone int properties for lipsync):
  https://rentalsbillo.weebly.com/blog/lip-sync-pencil2d
- Gp Select extension (cutout-focused GP rigging; layer-name = bone-name
  weight assignment):
  https://extensions.blender.org/add-ons/gp-select/
- TRIPPEDD-Animation-Studio SSOT: the Gumball kit there is reference-only
  (license unknown) — structure studied, donor art never shipped. The
  proof puppet's art is original test art drawn by the builder script.
