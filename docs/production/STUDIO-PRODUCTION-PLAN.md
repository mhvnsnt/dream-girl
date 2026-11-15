# DREAM GIRL — Real Studio Production Plan (2026-11-15, Jay's call)

The episode art we have so far is generative AI. It looks good one frame
at a time, but it drifts: faces change, proportions change, costumes
change, and it reads as AI slop the moment two shots sit next to each
other. From here on, that art is **storyboard only** — e-konte, the guide
for how a shot should look, how it is staged, and how long it lasts.
It is never a final frame.

The show itself is built the way a real production studio builds it.

## The decision: hand-drawn first, puppets only if they earn it

**Primary path — hand-drawn, in OpenToonz.**
OpenToonz is free, open source, and the Ghibli lineage tool: exposure
sheets, real timing, real multiplane. Keys are drawn from the locked
model sheet (genga), in-betweens fill the timing (douga), then ink and
paint (shiage), then compositing. This is the DBZ / Naruto / Sailor Moon
way, and it is the only path that guarantees the character stays the
same character from shot to shot — because one locked drawing set is
the source of truth, not a new prompt every frame.

**Second path — puppet rigs, only if they pass the Gumball bar.**
Cutout puppet animation is a real TV technique — The Amazing World of
Gumball is built on it, in Toon Boom Harmony — and it is NOT a cheap
shortcut when it is done right. But a bad puppet reads as a puppet:
stiff limbs, sliding feet, dead face. So a rig only counts if it meets
every point of the bar below, measured on a real test, and the bar is
taken from Toon Boom's own rigging docs:

1. Every movable part on its own layer: head, hair, torso, upper arm
   L/R, forearm L/R, hand L/R, thigh L/R, shin L/R, foot L/R, eyes,
   mouth shapes. No single-piece figure, ever.
2. Peg hierarchy with a master peg that moves the whole character,
   and a peg per part so each part rotates around its own joint.
3. Bone/curve deformers in chains — shoulder → elbow → wrist,
   hip → knee → ankle — so a limb bends instead of swinging as a
   stiff board. Deformers are what make a cutout read fluid instead
   of wooden.
4. Head, hands, feet, and facial features on separate layers from
   the body, arms, and legs, so a stretched limb never distorts a
   hand or a face.
5. Drawing substitution for hands, eyes, and mouths — swap in a new
   drawing for a new pose instead of bending one drawing into every
   shape.
6. Pivots set on every part, so rotation happens at the joint, not
   at the middle of the drawing.
7. Proof: a walk cycle and a pose cycle at the full 48 drawings per
   second, watched in motion, on-model, feet planted, no sliding. If
   it does not pass, the rig is not used — hand-drawn takes that shot
   instead.

Harmony itself is paid software and is NOT bought without Jay. The
free routes to the same bar are OpenToonz (plastic tool + pegs) and
Blender Grease Pencil (armature + cutout planes). The pilot rig is
one character — Terico first, his pieces cut from his v2 cutout —
and the walk-cycle test decides whether puppets live in this show
at all. Puppets, if they earn it, are for cycles, crowds, and
mechanical repeats. Hero acting stays hand-drawn.

## Pipeline — every cut goes through these stages, in order

1. **E-konte / storyboard** — manga-style pages, timing in seconds +
   frames. AI art lives here and only here. A board that is AI slop
   (off-model face, wrong costume, impossible anatomy) is redrawn
   or thrown out, never carried forward.
2. **Layout** — 16:9 frame, camera angle, character placement,
   background brief, timesheet. No layout, no animation.
3. **Settei locked** — model sheet per character: turnaround,
   expressions, costumes, color. The v2 cutouts are the start of
   this, not the end of it. Nothing is animated until its settei
   is locked.
4. **Genga (key animation)** — the extremes of the movement, drawn
   from the settei. Playback is 48 fps. **48 drawings per second,
   on ones, is the target** — every frame a new drawing. That is the
   bar for this show. 24 drawings per second (on twos at 48 fps) is
   for normal dialogue and everyday movement. **12 drawings per
   second is the floor, not the rule** — only when a shot calls for
   it: a hold, a slow drift, a quiet beat. Never the default, never
   the standard.
5. **Douga (in-betweens)** — fill the timing between the keys.
6. **Shiage (ink and paint)** — color from the locked color script.
7. **Compositing** — multiplane layers (foreground, mid, background)
   moving at different speeds, camera moves planned in layout.
8. **Retake** — watch the cut in motion at 48 fps. Off-model,
   sliding feet, dead face, or a still held with only a pan = redo.
   A still + pan is the named failure mode and is never shipped.

## What "consistent" actually means here

- One face per character, from the settei, in every shot.
- One body per character, same proportions, same costume, same colors.
- One voice of movement: same timing language (twos, threes, ones)
  across the episode, with a timesheet per cut.
- Backgrounds are multi-layer plates, reused across cuts, so the
  world stays the same world.

## File organization (per episode)

- `episodes/epNN/storyboard/` — e-konte pages (AI art as boards).
- `episodes/epNN/cutNNN-name/layout/` — layout, timesheet.
- `episodes/epNN/cutNNN-name/genga/` — key drawings.
- `episodes/epNN/cutNNN-name/douga/` — in-betweens.
- `episodes/epNN/cutNNN-name/final/` — composited cut.
- `designs/settei/` — locked model sheets (source of truth).
- `designs/rigs/` — puppet rigs, only ones that passed the test.

## Pilot cut

Tammy cut 001 is rebuilt as v2 under this plan: 16:9 layout,
timesheet, keys + in-betweens at 48 drawings per second,
multiplane background.
Draft v1 stays in the repo as a record and is not built on.
