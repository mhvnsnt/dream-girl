# STUDY — From Storyboards to Real Anime: Full-Frame 16:9, Consistent Anatomy, Real Movement

**Date:** 2026-11-15. **Scope:** STUDY ONLY — no cut built or redone, nothing merged.
**Subject:** EP01 CUTs 102–112 (Montray bowl → phone screen), delivered as SFX mp4s in
`~/workspace/_panels-fill-20261114/repo/episodes/ep01/`.
**Owner verdict being answered:** the cuts work AS STORYBOARDS (story and staging land)
but are NOT finished animation. Three defects: (1) aspect ratio — little cropped pictures
inside a cropped picture; (2) AI-slop inconsistencies — wrong anatomy, frame-to-frame
drift; (3) flipbook, not animation.

**Bottom line up front: the owner is right on all three, and all three are structural,
not polish.** The pillarboxing is baked into the assembly code itself. The anatomy drift
is baked into the generation method (every drawing is an independent re-roll). The
flipbook feel is baked into the pipeline's definition of a "drawing" (exposures counted
as drawings, no shared layout, no motion path between drawings). No amount of re-gating
the same method will fix any of the three. The method has to change — and the change is
specific, small, and testable on ONE short beat before any cut is rebuilt.

**What I did own-eyes:** watched all 11 delivered mp4s (1920×1080, 24 fps, 18–22 s each,
432–528 frames) as 1 fps contact sheets (226 frames) plus 9 full-resolution frames;
read every `assemble*.py` / `build108-full.py`; read the lane gate reports and frame
maps; read `skills/dream-girl-scene-builder/SKILL.md`, `docs/BIBLE.md`, `docs/CAST.md`
(anchors), `docs/production/ANIME-FPS-AND-CONSISTENCY.md`, `PIPELINE-V1-PUPPET.md`,
`PIPELINE-V2-DRAWN.md`, `REAL-DRAWINGS-AND-LIKENESS-LAW.md`, `DELIVERY-SPEC.md`;
read the reference-branch `production/reference/STUDY-NOTES.md`, the shorts study
(`study/shorts-20261114` STUDY.md — the two smooth moments), and the satsuei gaps in
`tools/real-studios-deepdive` (STUDIO-DEEP-DIVE.md §7, G2); read the AMV v4.1 gate
reports for the Method 3 evidence. Measured sharp-picture width per cut (edge-energy
on the 1 fps frames, cross-checked against the assembly code) and per-second picture
change. All frame numbers below are 1-based @ 24 fps, the lanes' own convention.

**Environment note:** the disk quota wall is up — the first write of this doc to the
workdir failed with Errno 122 (disk quota exceeded) at ~15:20 EST. The doc is being
written to /tmp/study-doc/ first and will be staged to
`~/workspace/_episode-animation-study-20261115/` + branch `study/episode-animation-20261115`
when the wall opens. Nothing computed has been lost.

---

## 1. DEFECT CATALOG — own-eyes, with frame numbers

### 1.0 The shared facts (all 11 cuts)

| Cut | File (as delivered) | Dur / frames | Lane-claimed unique drawings | Sharp picture width (code-grounded) |
|---|---|---|---|---|
| 102 Montray bowl | cut102.mp4 | 20.0 s / 480 f | 264 → 13.2/s | **1228 px = 64%** of 1920 (assemble.py: cell 464×408 → 1228×1080 over blurred fill) |
| 103 Terico shop | …cut103_v4.mp4 | 18.0 s / 432 f | 211 → 11.7/s, 5 holds | keys full-frame (3:2 center-crop); douga cells fit-in-1080 → **square ≤56%, portrait ~33%** |
| 104 Boochie scheme | …cut104_v1.mp4 | 22.0 s / 528 f | ~271 → 12.3/s | same fit-in-1080 route; **portrait cells ~33–56%** |
| 105 Ozzie daylight | …cut105_v1.mp4 | 20.0 s / 480 f | 238 → 11.9/s, 1 hold | same; landscape cells ~56–79% energy span, portrait ~56% |
| 106 Diary page | …cut106_v1.mp4 | 18.0 s / 432 f | ~240 → 12.0/s | same; diary cell **~58%** |
| 107 Quezada red one | …cut107_v1_sfx.mp4 | 22.0 s / 528 f | ~216 → 12.0/s exposures | same; **portrait strips ~33%, landscape ~59–78%** — framing breathes inside the cut |
| 108 Montray kids draw her | …cut108_v1.mp4 | 20.0 s / 480 f | 240 → 12.0/s (build108-full.py) | **1080×1080 square = 56%** (composite resizes every cell to 1080×1080) |
| 109 Boochie dark pole | …cut109_v1_sfx.mp4 | 18.0 s / 432 f | 216 → 12.0/s | keys 16:9 full-frame; cells fit-in-1080; **small cells float in BLACK** (see below) |
| 110 Terico song | …cut110_v1_sfx.mp4 | 22.0 s / 528 f | ~264 → 12.0/s | keys full-frame; cells fit-in-1080, **~59%** |
| 111 Ozzie poster | …cut111_v1.mp4 | 20.0 s / 480 f | ~250 → 12.5/s, 2 holds | **portrait cells ~33% on PURE BLACK** (own gate report admits it) |
| 112 Phone screen | …cut112_v1.mp4 | 20.0 s / 480 f | ~240 → 12.0/s | **phone ~33–39% on PURE BLACK** — the worst in the set |

Measured (1 fps samples, edge-energy span — this OVER-estimates sharp width because the
blurred fill is a smeared copy of the same high-contrast art and carries energy of its
own; the code-grounded widths above are the true numbers): median energy span 102: 66%,
103: 63%, 104: 79%, 105: 78%, 106: 58%, 107: 59%, 108: 59%, 109: 78%, 110: 66%, 111: 59%,
112: 34%. The visual sheets are the real evidence and they agree with the code: in every
cut the sharp picture is a column or strip with smeared (or black) sides.

**The dps point, stated once and plainly:** lane-claimed UNIQUE drawings run 11.7–13.2/s
across the set — every cut clears the 12/s floor ON PAPER. The flipbook feel is therefore
NOT a count problem. It is a continuity problem (§1.3). Any plan that answers the owner
with "more drawings" has missed the defect.

### 1.1 DEFECT 1 — Aspect ratio: a picture inside a picture, in every cut

**Mechanism (read in the code, not inferred).** The cells are sliced from 12-cell grids.
A grid image is near-square; a sliced cell is ~410–464 × ~380–440 px (about 1.1:1).
The assembly scripts then do the same thing in all 11 cuts, with local variations:

```python
# cut102 assemble.py — composite()
bg = cell scaled to COVER 1920x1080, GaussianBlur(20), darkened 0.7x   # the "fill"
fg = cell resized to 1228x1080, pasted centered                          # the sharp picture
# cuts 103-107, 109-110 assemble*.py — same idea, fit-within-1080:
bg = cell resized to 1920x1080, GaussianBlur(8)
fg = cell scaled to FIT within 1080x1080, pasted centered
# cut108 build108-full.py — composite resizes EVERY cell to 1080x1080 square
```

So the "frame" the owner sees is: a sharp near-square picture (at most 1228 px wide, usually
1080 px, sometimes ~640 px for portrait cells) floating in a blurred, darkened, stretched
copy of itself. The blurred copy is not a background — it is the same drawing smeared. On a
phone it reads exactly as he said: a little cropped picture inside a cropped picture.
Two cuts are worse than blurred — they are BLACK:

- **CUT 111 (worst pillarbox in the set):** the portrait walk cells sit on PURE BLACK, not
  blurred fill. Measured sharp span 33.1–33.8% consistently (f024–f480). Its own gate
  report admits it: "Portrait cells are pillarboxed on black (fit-within-1080,
  panels-fill method, same as CUTs 102–110)" and "15 grid-boundary reframes". The lane
  KNEW and shipped it.
- **CUT 112 (worst in the set, full stop):** the phone is a portrait object ~33–39% of
  frame width floating in black for ~f001–f336 (0–14 s); then Ozzie's face close-up, also
  a portrait strip on black, f337–f480. Its own gate report: "FRAMING VARIES grid to grid:
  phone size/angle and pillarboxing shift". The like-count ticking up (1,004 → 1,144) is
  the only thing that "moves" for most of the cut.
- **CUT 109:** most cells are fit-in-1080 over blurred fill, but at least one cell
  (f289–f312 region, the wide street shot) renders as a SMALL landscape box floating in
  black — a picture inside black inside the frame.
- **CUT 103 (the flicker case):** the KEYS are full-frame 16:9 (3:2 keys center-cropped to
  1920×1080 — this works, see §4.1) but the DOUGA cells are narrow portrait strips
  (~33% wide, f121–f312). So the cut strobes between FULL 16:9 and a narrow strip every
  time it changes from a key to a douga cell. That alternation is more jarring than a
  steady pillarbox: the "picture" visibly inflates and collapses several times a second.
  Same pattern in 107 (portrait strip f001 → landscape f049 → near-full f265 → portrait
  strip f385) and 110.
- **CUT 102 (the "best" case, still failing):** sharp 1228×1080 = 64% of width, blurred
  smear 36%. The smear is a stretched copy of Montray himself — at f001 the blurred
  sides show a giant smeared dreadlock and a smeared kid. It never reads as a background.

**Where it appears, cut by cut (frame ranges):** 102: all 480 f, 36% smear. 103: douga
f121–f432 portrait strips ~33%; keys full-frame. 104: all 528 f, cells 33–79% with visible
manga panel borders inside the frame (f001–f528 — the cell's own border is a second frame
inside the frame). 105: all 480 f. 106: all 432 f, diary cell ~58%. 107: all 528 f,
width breathing 33%↔78%. 108: all 480 f, square 56%. 109: all 432 f, incl. small-box-on-
black ~f289–f312. 110: all 528 f. 111: all 480 f, black bars. 112: all 480 f, black bars.

**Why the lanes did it (the honest cause, not an excuse):** the grid method can only
produce near-square cells (12 cells sliced from one near-square grid image), and the
assembly scripts were written to "not squash, not crop" — fit-within-1080 preserves the
cell, so the frame is whatever is left over. The DELIVERY-SPEC (1920×1080, 24 fps) was
met at the CONTAINER level and missed at the PICTURE level. The gate reports measured
drawings/sec and likeness per cell; none of them gated "does the sharp picture fill the
frame". That is a gate hole, not a lane accident.

### 1.2 DEFECT 2 — AI-slop inconsistencies: anatomy the generator invents

Each drawing is generated independently (one prompt + one sheet reference per grid of 12),
so NOTHING carries from one drawing to the next except the prompt text. There is no
skeleton, no layout, no shared background plate, no locked color model. The generator
re-invents the body, the face, the costume, the props, and the room every 2 frames. The
own-eyes gate then passes most of it because each cell is judged ALONE ("does this cell
look like Montray?") instead of IN SEQUENCE ("does this cell follow from the last one?").
Specific breaks, with frame numbers (all verified on the delivered mp4s):

**Anatomy — body parts that should not be there / cannot bend that way:**
- **CUT 105, f048 (t=2 s) — the disembodied shoe. Full-res verified.** Ozzie sits leaning
  on a wall, both arms visible holding his phone — and a black boot rises vertically
  beside his left elbow, sole to camera, WITH NO LEG ATTACHED. His legs are nowhere in
  the frame; the shoe belongs to a leg the generator forgot to draw. This is the exact
  defect the owner named ("a body part showing that should not be visible at that angle").
  Same cut, f192–f240: a black shoe floats at the right frame edge, disconnected from any
  leg; f336–f384: his raised leg bends with the foot flat against the door at head height
  while he is seated — the knee angle has no joint that works that way.
- **CUT 102, f313–f384 (Beat D, the air):** airborne over the bowl, both feet on a board
  that is tilted near-vertical; in f337–f360 the board is edge-on while both feet stay
  flat on it — feet and board disagree about which way is down.
- **CUT 108, f264 (t=11 s) — the hands. Full-res verified.** Two adult hands hold the
  sketchbook from above — GREY, stone-colored, where Montray's skin is dark brown in
  every other frame of the cut. The right kid's crayon is gripped with the tip pointing
  away from the line it is supposedly drawing. The hands are fine as a drawing and wrong
  as a continuation.
- **CUT 104, f481–f528 (final ~2 s):** Boochie's laugh close-up, full-res verified at
  f504 and f526 — the SAME beat, ~1 s apart: skin pops warm tan (f504) → pale grey wash
  (f526); hair volume roughly doubles (compact afro → tall cloud afro); earrings change
  (one hoop → multiple rings + cross); glasses change shape (round → rectangular). Four
  anchors change inside one laugh.
- **CUT 107, f001–f240:** Quezada's dreads change state between grids — hanging (f001),
  spiky/flying (f265), hanging again (f385) — with no wind or motion in between. The
  Stands change FORM, not just pose: red swirl/ribbon (f097–f144), hooded figure
  (f145–f240), full humanoids (f241–f312), flames (f385–f432). The Stand is supposed to
  be two light-bodies with a fixed design; here it is four different effects.
- **CUT 110, f241–f336 (the vinyl-label beat):** the record label carries a girl's face
  that ROTATES with the record — upside-down (f289), sideways and stretched (f313). A
  face printed on a spinning label does not read as a face; it reads as a smear. Real
  anime would hold the label art upright or make the label abstract.
- **CUT 103, f121–f168:** Terico's face distorts mid-conversation (wide-eyed, mouth
  stretched, f144 full-res) — the "talk" beat has no mouth cycle, just a new face every
  2 frames. The customer (back of head, grey hoodie) appears and disappears between
  adjacent drawings (f097 present, f121 absent, f145 present).
- **CUT 111, f289–f384:** Ozzie's expression pops neutral → shocked (eyes bulging,
  mouth open, f313) → wide grin (f361) with no transition drawings. The POSTER on the
  wall behind him changes person between frames: rainbow-wig Ghostface (f001–f240) →
  grey face + hat (f265–f312) → blonde woman with cowboy hat (f337–f480). The background
  re-invents itself.
- **CUT 112, f241–f336:** the phone SHRINKS to a tiny glowing rectangle held in a dark
  hand — the phone that filled the strip at f001 is suddenly a distant object, then
  full-size again at f337. No camera move is boarded; the scale just jumps.

**Likeness / anchor drift (the slop that is "hard to explain"):**
- **Skin tone pops grid-to-grid.** 104 f504→f526 (above). 105: Ozzie's skin is grey wash
  throughout (B&W manga treatment) but the grey VALUE jumps between grids. 108: Montray's
  hands grey vs his face brown (f264). 103: Terico's skin warms/cools per grid.
- **Costume pops.** 102: white patched jumpsuit + white pants (f001–f240, P-018) → open
  jacket, BARE CHEST, black cargo (f241–f480, P-019) — scripted as two panels, but the
  change lands as a hard pop mid-cut with no transition. 110: leather jacket + bow tie
  (f001–f240) → grey hoodie under the jacket (f049 in one grid) → jacket again. 103:
  Terico's plaid shirt gains/loses its collar and the REFINED pendant appears/disappears.
- **Props re-invent themselves.** 102: the pink wave/star board is pink (f001–f240),
  then pink/blue (f313+); the kids at the bowl lip change number, clothes, and pose
  (2 kids → 2 kids with arms up → different kids). 108: the kids SWAP SIDES across the
  table (boy left/girl right f001–f120 → girl left/boy right f121–f240) — they teleport.
  The crayon drawing in the book gains/loses the bead necklace and the "+" cheek mark
  between frames. 103: the vinyl label reads REFINED / UNFORTUNATELY HUMAN / blank in
  successive drawings. 105: the rainbow-wig posters change art and position every grid.
- **Color treatment pops.** 104 flips between full color and untoned B&W line art between
  grids (f001 B&W-ish → f049 color → f505+ grey wash). 102: background changes from bowl
  concrete (f001–f384) to green TREES (f433–f480) with no cut boarded. 107: the whole
  scene flips orange/fire for one grid (f385–f432) then back to dusk pink.

**What the gate reports missed:** every gate I read judges cells one at a time (likeness
per cell, "clean panel", "no text"). The 111 gate even records "15 pairs >20%, all
grid-boundary reframes" as a PASS with a note. A per-cell gate cannot catch a
sequence defect. The owner's eye caught in one viewing what eleven per-cell gates passed.

### 1.3 DEFECT 3 — Flipbook, not animation

**Measured.** Mean absolute pixel difference between consecutive 1 fps samples
(0–255 scale, 480×270): 102: 40.4, 103: 54.2, 104: 60.4, 105: 65.8, 106: 42.7,
107: 45.5, 108: 60.6, 109: 59.0, 110: 63.2, 111: 39.2, 112: 33.3. Near-still seconds
(diff < 1.5): ZERO in all 11 cuts. Translation: every second, the ENTIRE picture
changes by a large amount — and yet nothing reads as moving. That is the flipbook
signature in numbers: maximum churn, minimum motion. Real anime on twos also changes
every 1/12 s, but the change is SMALL and DIRECTIONAL — a limb travels a few pixels
along a path, the rest of the drawing holds. Here the change is total and directionless:
new pose, new framing, new background, new costume state, every 2 frames.

**Why it feels like a flipbook (the mechanism, all four parts):**
1. **No motion path.** A drawing is not a step between two keys; it is a fresh roll.
   There is no pose A → pose B with inbetweens spaced along the arc. The thumb-stroke
   lesson from CUT 000A applies here at cut scale: spacing is the point — each drawing
   must sit a READABLE distance along a path from the last. In 102–112 the drawings sit
   NOWHERE relative to each other; they are 12 different pictures of "roughly the same
   idea", shuffled.
2. **No holds, only churn.** Real anime is mostly HOLDS with small moving parts (a blink,
   a breath, hair follow-through, an effect — the shorts-study grammar, §2.3). These cuts
   have no labelled holds at all (0–5 holds per cut, all beat-end settles to cover
   shortfalls, not acted holds). Every 2 frames something NEW appears, so the eye never
   rests on a pose long enough to read it — the opposite of animation, which is poses
   held long enough to read, with motion between them.
3. **Framing pops at every grid boundary.** Each 12-cell grid is generated as one image
   with its own framing; the next grid re-frames. 111's gate measured it: 15 pairs >20%
   change, all at grid boundaries. 112's gate: "phone size/angle and pillarboxing shift".
   A camera that jumps position 20+ times in 20 seconds is not a camera — it is a slide
   projector being bumped.
4. **The background is not a layer.** In real anime the background is ONE painted plate
   the character moves against; here the background is re-drawn inside every cell, so
   the room, the street, the bowl, and the posters all jitter and morph. When the world
   itself won't sit still, the character can't move within it — everything slides at once
   and the eye reads it as pages flipping.

**Worst offenders, by moment:**
- **106 (the purest flipbook):** f001–f240 (~10 s) is essentially ONE diary image held —
  the same page, the same hands, the same face — with the picture re-generated per grid
  so the hands shift, the page curls slightly, the ink wobbles, but NOTHING moves. Ten
  seconds of churn with zero readable motion, then a page-turn (f241–f384, the only real
  movement in the cut — a hand peeling a page) and blank pages (f385–f432). The cut is
  a still photograph of a diary, re-rolled 10 times, then a turn. (Also note: the diary
  "drawing" is a PHOTO of a physical book held by real hands — photo texture inside an
  anime cut.)
- **111 walk (f001–f240):** the walk cycle is the giveaway. A walk is the most
  mechanical motion in animation (12 drawings per 24-frame cycle on twos — Richard
  Williams: "walk on twelve"), and this one has no cycle: the legs never complete a
  step in order, the stride length changes per grid, both feet land flat in a wide
  stance in some frames (f145–f192) and mid-stride in others, and the wall shadows
  jump position. It reads as 10 stills of a man standing in walking-ish poses.
- **112 phone (f001–f336):** 14 seconds of a phone with a number ticking up. The "motion"
  is a like-count. The phone's size and angle jump per grid. This is a slideshow with a
  counter.
- **109 (f001–f240):** a face talking with no mouth cycle — expressions pop (grin →
  shock → laugh → smirk) with no inbetweens. A face that changes expression in zero
  frames is a face being swapped, not a face acting.
- **102 Beat E (f385–f432, on ONES):** 48 unique drawings in 2 seconds — the fastest
  part of the set — and it still reads as a flipbook, because 48 fresh rolls of "air
  trick" with no shared skeleton is just a faster flipbook. Speed does not fix
  discontinuity; it makes it flicker.

**What the cuts get RIGHT (so the plan keeps it):** the story and staging DO land — the
owner's own words. Montray teaching kids to draw her (108) is a lovely beat; the diary
page (106) is the show's language in one image; Ozzie noticing the poster (111) is a
real acting beat; Terico holding the vinyl (103/110) is his character. The boards are
good. The fix is to ANIMATE the boards, not to re-board them.

---

## 2. HOW REAL ANIME DOES IT — from the reference material already pulled

Sources: `production/reference/STUDY-NOTES.md` (17 shows, sakugabooru cuts, settei,
artbooks, OP1 clips), `docs/production/ANIME-FPS-AND-CONSISTENCY.md` (v1.1, grounded
+ measured timing), the shorts study (STUDY.md — the two smooth moments),
`tools/real-studios-deepdive` STUDIO-DEEP-DIVE.md (Orange / Trigger / Bones / Uzumaki
satsuei practice), and the show's own BIBLE + scene-builder skill. Nothing here is
from memory; every claim traces to one of those.

### 2.1 Aspect ratio / framing — the frame is decided BEFORE anyone draws

- **TV anime is drawn for the broadcast frame and the drawing FILLS it.** The layout
  (LO/genzu) fixes the field — the 12-field graticule, title-safe/action-safe, camera
  size — per cut, before keys exist. A character is staged INSIDE the 16:9 field; the
  field never shrinks to fit the drawing. Our cuts do the opposite: the drawing is made
  first (near-square), and the frame is whatever is left over. That inversion IS defect 1.
- **The proof it works our way already exists in our own cuts:** the KEYS that are 3:2
  (1920×1280) are CENTER-CROPPED to 1920×1080 (proportions preserved, never squashed)
  and they fill the frame — 103's keys, 104's K1–K3, 105's K1–K3, 110's K1. The
  full-frame moments in these cuts are all keys. The pillarboxed moments are all douga
  cells. The fix is to make the douga live in the same frame the keys already live in.
- **Camera moves are background-layer moves, not character re-draws.** A slow pan runs
  48–120 f (2–5 s) on the BG plate; a zoom/track is a percentage change in frame size
  over the cut with fairing at the ends; a zoom-punch is ~5 f @ 24 fps (measured: Sailor
  Moon game FMV, moon 9 px → full-frame in 3 f @ 15 fps). The camera is a separate
  column on the timesheet (X-sheet camera column), never an accident of the next grid.
- **Satsuei (compositing) is a STATION, not a script.** Real flow: BG + character layers
  + FG + FX + camera moves by time-remapping + diffusion glow, DOF, grade, flares,
  grain — one stack order, one look. Bones runs After Effects as the composite standard
  across sub-studios. Our repo HAS this as a design: the satsuei station
  (`tools/studio/satsuei/build_satsuei_template.py` — Blender Compositor + VSE stack
  BG → A-CHAR → B → C → FG → FX → camera → glow/grade/grain, proven on the v2 proof)
  and the deep-dive gap table marks it G2 PARTIAL — "stack proven on the corrected v2
  proof (2D key, drawn BG, no 3D); the .blend build is a script, not a rendered .blend".
  But cuts 102–112 did NOT use it. They used per-cut PIL scripts (fit-in-1080 over
  blurred self). The station exists; the cuts bypassed it. The plan (§4) routes assembly
  back through the station.

### 2.2 Keys + inbetweens — how a cut is actually built

The Japanese pipeline, per cut (ANIME-FPS-AND-CONSISTENCY.md §3, STUDY-NOTES.md):

1. **E-konte (storyboard)** — director-drawn, panel by panel. The blueprint. (Ours: the
   P-001–P-057 panels — good, keep them. The boards are the one part the owner already
   approved.)
2. **Settei (model sheets)** — turnarounds, faces, hair, costumes, color codes — BEFORE
   any frame is animated. "A character without a settei drifts." Sailor Moon Stars alone
   has 311 sheets. JoJo settei: "the model sheets are the law. A character that can
   strike 50 poses and stay on-model does it because the settei defines the
   CONSTRUCTION, not the outline."
3. **Layout (LO)** — staging per cut: character positions, camera, background composition.
   "Layout before keys. The layout sheet decides staging, camera, and space. Keys fill
   the layout; they do not invent it." (Black Clover lesson: "the layout decides the cut
   before the key does." Bleach: "the ekonte IS the episode's visual script — cut number,
   camera, dialogue, timing on one sheet.")
4. **Enshutsu (episode director)** reviews every layout and marks corrections ON the
   drawings before anything moves on.
5. **Genga (keys)** — key animators draw the important frames: start, end, major points
   of an action. "Key animators draw ~2–3 frames; inbetweeners fill the remaining 6–10
   between them."
6. **Sakkan (animation director correction)** — reviews ALL key animation and corrects
   it for on-model consistency, on colored paper (yellow = episode director, blue =
   animation director/character designer), with a note explaining the change. **Sousakkan**
   — correction of the correction, the final check before genga passes on. (Sailor Moon
   correction sheets by Ikuko Itoh: "faces, hair flow, the line of the body. Corrections
   are the quality gate — every key passes through a senior eye.")
7. **Douga (inbetweens)** — inbetweeners draw every frame between the keys, interpolating
   position along the path the key animator implied. Largest headcount on a production.
8. **Douga check → shiage (digital ink & paint, to pre-approved color schemes) →
   satsuei (compositing).**
9. **Taimu shīto (timing sheet)** — one row per frame: which drawing on each frame,
   dialogue frame by frame for lip sync, camera instructions. The control document.

**What this means for us:** our pipeline has storyboard panels (keys), generated
inbetweens (douga), an own-eyes gate (sakkan), and frame maps (exposure sheets) — the
ROLES exist. What is missing is the two things that make the roles work: (a) a LAYOUT
per cut that fixes framing, background, and camera BEFORE any drawing is generated
(ours is decided per grid, 12 drawings at a time, by the generator); (b) inbetweens
that are drawn BETWEEN two keys along a path (ours are generated as 12 independent
pictures per grid, with no key at either end of the grid constraining them). The grid
method has douga with no genga and satsuei with no layout.

### 2.3 Anatomy consistency — settei + sakkan, not prompts

- **Settei is the law.** Every show that holds together has complete model sheets.
  Our equivalent exists and is strong: Tammy V4 sheet of record (v1 eyes + v2
  nose/lips + v3 body), the CAST.md face/body specs, the anchor lists (BIBLE.md
  "ANIME DRIFT vs ANCHORS"), the approved portraits. The problem is not that the lock
  doesn't exist — it is that the GENERATION step doesn't answer to it. A prompt that
  says "full neck tattoo" is a wish; a settei + a correction pass is a lock. The
  generator re-invents the neck tattoo every grid because nothing in the pipeline
  checks the drawing against the sheet except a human looking at one cell at a time.
- **Corrections are the gate.** Every key passes a senior eye, and the correction is
  DRAWN ON the drawing with a note. Our own-eyes gate is the right role in the wrong
  shape: it judges cells singly and passes them ("clean panel", "likeness holds") while
  the SEQUENCE drifts. The sakkan correction for us is: compare each drawing against
  the PREVIOUS drawing and the settei, in sequence, and reject on drift — not "does
  this look like Ozzie" but "is this the SAME Ozzie as the last drawing, in the SAME
  room, wearing the SAME clothes, with the SAME poster behind him".
- **Orange's per-shot face correction (deep-dive §2):** "The model that shipped in
  episode four is not quite the model that shipped in episode two — faces are corrected
  per shot and per angle, and the correction is worked back into the geometry for that
  camera angle." The free equivalent named in the deep-dive is shape-key drivers +
  Grease Pencil draw-overs for per-shot correction. The honest gap is also named:
  "nothing free covers the AUTOMATION — Orange computes the warp, Blender's is
  hand-sculpted per angle." For us, while 3D is paused, the equivalent is: the key is
  the corrected drawing for that angle, and the inbetweens are conditioned on THAT key,
  not re-rolled.
- **Effects are their own layer.** "Fire, smoke, beams, liquid, lightning — drawn as
  shapes with their own timing, layered over the character, never baked into the
  character drawing." (STUDY-NOTES.md cross-show pattern #4.) Our Stands are baked
  INTO the grid cells, which is why the Stand changes form every grid — the effect has
  no layer of its own and no timing of its own. Same for the vinyl-label face (baked
  into the spinning record) and the shadow creature in 109 (baked into the background
  cell, appears from nowhere).
- **Smears sell speed.** "One stretched drawing between two clean poses. Never a blend,
  never a warp." (Pattern #5.) And the owner's tweening law (2026-11-11): each inbetween
  is a clean solid drawing at a point on a tween curve — squash/stretch, overshoot,
  anticipation drawn INTO the cell — NOT a blend of two keys, NOT interpolated. The
  grid method's failure is the mirror image: it produces neither clean smears nor clean
  inbetweens, just 12 unrelated clean poses.

### 2.4 Pacing and drawings/sec — what the numbers really are

From ANIME-FPS-AND-CONSISTENCY.md (grounded + measured, not guessed):

| Shooting | Drawings/sec | Where real anime use it |
|---|---|---|
| On ones | 24 | Highlight cuts only — fight climax, transformation, hero shot, sakuga. Spent deliberately. |
| On twos | 12 | **The default for the large majority of a TV episode** — dialogue, walks, ordinary reactions. |
| On threes | 8 | Slower/calmer/lower-priority cuts, mixed with held poses + camera moves on the BG layer. |

- A standard 20-minute TV episode is ~3,000–4,000 drawings (~300 cuts/episode;
  Victory Gundam interview: ~3,500 drawings, told 3,500, took 4,000+; one director
  used ~6,000 and was scolded). Ponyo: ~170,000 drawings for 101 minutes. A good
  inbetweener produces 20–40 clean frames per day.
- **Slow scenes do NOT need more drawings — they need fewer drawings held longer,**
  with life carried by small moving parts (a blink, hair follow-through, a page
  flutter) and camera moves on the background layer. "The mistake is the opposite:
  drawing the same pose over and over and calling it movement. A hold is a hold — it
  must be LABELLED a hold in the timesheet, not dressed up as inbetweens."
- **Framerate modulation INSIDE one cut is the norm:** a thrown weapon snaps on ones,
  an impact holds a single drawing for several frames, a fast foreground effect runs on
  ones while a large slow object runs on twos. "No beat without a stated rate" —
  the timesheet states twos/threes/ones PER BEAT.
- **Grounded action timings (the table our timesheets already carry):** blink quick
  ~4 f / casual 7 f; eye snap-open (dramatic) 1 f — MEASURED, "the eye does not tween
  open — it snaps"; head turn casual 10–16 f, slow ~24 f, front→profile 16 f / 5
  drawings (start + end + 2 inbetweens — "most head turns only get two inbetweens");
  walk step 12 f per step, 24 f cycle = 12 drawings on twos; anticipation 4 f the other
  way; impact 2–4 f; settle 10–20+ f with a hold of at least 12 f after an action,
  inside which a 2 f blink or hair follow-through is allowed.
- **Per-effect timing (owner correction 2026-11-11):** NOT everything gets 3–5 frames.
  Sparkle burst 2–6 f on ones; swirl build→peak→resolve 24–36 f (short accent) vs a
  sustained transformation swirl MEASURED 279 f / 11.64 s (Prism Nana henshin) —
  "do not conflate them"; transformation 12–31 s of screen time, mostly bank shots +
  held cels + effects, NOT unique drawings per frame (Sailor Moon Usagi 40 s, Ami 16 s;
  measured Prism Nana 738 f / 30.78 s, Black Clover 608 f / 25.36 s); fade/dissolve
  24–48 f; logo pop 2–4 f + hold ≥12 f.
- **The two smooth moments (shorts study, owner-ordered 2026-11-13, measured from our
  own clips):** (1) Quezada head-tilt-and-point — slow anticipation (~2.7 s tilt +
  eyes opening IN STAGES), the point lands and HOLDS while the EFFECTS move (wisps,
  flames, breath — secondary motion carries the hold), clean transition device (white
  dip, one beat). (2) Ozzie mouth-open-ooze-close — body holds a big readable pose
  while ONE part moves (mouth + ooze, continuous gravity motion, ~24 f / 1.0 s),
  cause → effect → resolve each given its own frames. **The grammar in one line: one
  moving part at a time, the pose holds, the secondary motion carries the hold.**
  This grammar is PROVEN on our own material (video-ramp v1, Ozzie v3 f204) and is
  the closest thing we have to a house style for movement. The 102–112 cuts use none
  of it: everything tries to move at once, nothing holds, no part is ever the one
  moving part.

### 2.5 What real anime does NOT do (the negative list, from the same material)

- No still-pan as episode content (already our law — ANIME PRODUCTION STANDARD,
  2026-11-10; the NO-STILLS-WITH-PANS-AND-ZOOMS law, 2026-11-14). The 106 diary hold
  and the 112 phone hold are still-pans without even the pan.
- No re-drawing the background every frame (BG is a plate; here it is re-invented
  per cell).
- No counting exposures as drawings (the timesheet distinguishes drawings from holds;
  ours counts a 2 f exposure as a drawing and a hold as a shortfall-cover).
- No generating a new face for a locked character (our likeness law already says this;
  the grid method does it 12 times per grid).
- No composite without a layout (field guide, 4-corner homography, "sits on" gate —
  deep-dive G1, WIRED in `tools/studio/placement/`; the 102–112 assemblies place
  nothing on anything — they center-paste).

---

## 3. METHOD EVALUATION — honestly, against the bar

Bar (the owner's three defects + the standing law): full-frame 16:9 (sharp picture fills
1920×1080, no blurred fill, no black bars), consistent anatomy (anchors hold across the
whole cut, background and props hold), real movement (12+ UNIQUE drawings/sec measured,
each drawing a readable step along a motion path, holds labelled, secondary motion
carrying holds). "Measured" means counted from the delivered file, unique drawings only
— exposures and holds do not count.

### (a) Current grid-drawings method — generate 12-cell grids, slice, assemble

**What it is:** one generation call produces a 3×4 grid of 12 near-square cells
(conditioned on the sheet + neighbouring keys); cells are sliced out, own-eyes gated
singly, and concatenated on twos (ones for action beats) by a PIL assembly script.

**What it fixes:** nothing on the bar — it is the method that PRODUCED all three defects.
It is fast and cheap (12 drawings per call, 4 calls max per turn in the CUT 101 v4 lane),
and it is good at exactly one thing: producing a lot of STORYBOARD panels quickly. The
story and staging land because the method is, functionally, a storyboard generator. The
owner's verdict ("works as storyboards") is the method's accurate self-description.

**WHY it produces each defect (the causal chain, not a vibe):**
- *Pillarboxing:* grids are near-square by construction → cells are ~1.1:1 → the assembly
  must either squash, crop, or pillarbox. The scripts chose pillarbox (fit-in-1080 over
  blurred self). The defect is therefore not a rendering choice made per cut — it is
  entailed by the grid shape. No grid of 12 near-square cells can ever fill 16:9.
- *Flipbook:* each grid is 12 INDEPENDENT generations. There is no key at either end of
  the grid constraining the cells, no skeleton, no layout, no background plate. The
  "inbetweens" are not between anything. Worse, each GRID re-frames (its own camera,
  its own background), so the cut re-frames ~20 times. The method cannot produce
  continuity because continuity is not an input to it.
- *Drift:* the only continuity mechanism is prompt text + a sheet reference image. The
  generator honors anchors when it feels like it and re-invents them when it doesn't
  (105 f048 shoe, 104 f504→f526 skin/hair/earrings, 111 poster changing person). A
  per-cell own-eyes gate cannot fix this because each cell is judged alone and the drift
  is BETWEEN cells.
- *The dps illusion:* the method counts exposures as drawings (12 exposures/s by
  construction, since everything is built on twos). CUT 101 v4 — the method's own
  precedent, owner-approved — shipped at **7.65 unique dps** with cycles + holds (per
  CUT 103's gate report). The 12/s floor has been met on paper while the unique count
  ran below it. The gate measures what the method produces, not what the owner asked for.

**What it cannot fix (even with more rounds):** framing (grid shape), continuity (no
shared structure), drift (no lock stronger than a prompt). More grids = more of the same.
Two rounds max per grid then restructure (the CUT 101 v4 lane's own rule) is an admission
of this: re-rolling a refused grid does not converge.

**Cost:** cheapest per drawing of any method here (Horde/built-in generation, no GPU
training, no rig build). That cheapness is why it became the default — and why it must
stop being the default for OFFICIAL cuts. It stays valid for: storyboards, manga panels,
keys exploration, and the intro/transitions where the manga language IS the point.

**Verdict: RETIRE for official episode cuts. Keep for boards/panels only.**

### (b) Method 3 video generation — the round-2 true-motion clips (Quezada AMV v4.1)

**What it is:** video generation from a still + prompt (the "built-in" media-generation
route). Round 2 produced six 10.000 s clips @ 24 fps (240 f each), 960×960, gated and
owner-approved 2026-11-14 ("Yeah those are the ones"). AMV v4.1 replaced the rejected
zoompan stills with 58.12 s of this footage (38.75% of runtime) + 48 f of held stills.

**Evidence for it (measured, from the round-2 + v4.1 gate reports):**
- REAL MOTION: MAD (mean absolute frame-to-frame difference, t2-vs-t8) 31.81–53.96 across
  the six clips; MAD > 5 = clear motion. Poses, camera, and expressions differ across
  t=1/5/9 in every clip: jump with arms spread and dreads flying, finger-guns, crouch
  and point-up rising, mirror dance side to side. No stills.
- LIKENESS HOLDS across 10 s within a clip: pale skin, bleached dread tips, septum ring,
  full neck tattoo with eye at throat, wisp sides blue LEFT / red RIGHT, strap pants,
  platform boots — present in every frame checked. This is the one method in the set
  where a 10-second span holds a face: a single continuous generation holds its own
  latent continuity, where 12 separate generations cannot.
- STYLE holds: 2D anime, cel-shaded, flat colors, bold outlines — after the round-1
  failure (photorealistic, owner-marked UNUSED) was fixed by explicit style prompts.
- Owner-approved for episodes in principle (the task brief states it; the AMV approval
  is the evidence).

**What it does NOT fix (honest limits):**
- **Aspect ratio: UNPROVEN, currently failing.** The round-2 clips are 960×960 SQUARE;
  the v4.1 deliverable is 1280×1280 SQUARE. Nothing in the Method 3 evidence is 16:9.
  Whether the generator does native 16:9 is UNKNOWN — it has never been tried for this
  show. If it cannot, Method 3 needs the same treatment as anything else: crop (loses
  top/bottom — bad for full-body), or pillarbox (the defect again), or generate-then-
  extend (unproven). The FIRST test in the plan (§4) is one 16:9 clip, before any cut
  is promised on this method.
- **Anatomy: better, not fixed.** Disclosed defects in the v4.1 gate: face marks on BOTH
  cheeks in places (canon is a thin twig under ONE eye); "$" glyph inside the eye-print
  pupil; gothic letter-like flourishes under the eye print; blue wisp crossing the face
  for ~0.5 s (C t5); background poster gibberish text ("RUNTOR ROOM", "MUTOR ROOM");
  finger marks abstract, not letters. The generator still invents — it just invents
  more slowly, inside one continuous clip, where the inventions are transient instead
  of permanent. A bad 10 s clip cannot be fixed frame by frame: the only repair is to
  re-roll the WHOLE clip (new dice) or cut around the bad second (trim, the v4.1
  method — trims A 0:00–0:08, D 0:01–0:10, F 0:02–0:10 cut the worst parts).
- **Control: none per frame.** No keys, no timesheet, no per-beat rate. You get what the
  clip gives: a 10 s performance with its own internal timing. You can trim, cut on the
  onset grid (v4.1 did: hard cuts on the onset grid), and layer effects/sprites over it
  — you cannot direct a specific pose at a specific frame, and you cannot hold a pose
  except by freezing (which is a still, banned as episode content beyond a labelled
  hold). Lip sync is not addressed by this method at all (voices are a separate,
  later stage per the Dream Girl method: visuals first, voices last).
- **Coverage: one character proven.** All six clips are Quezada. Unproven for Terico's
  heavy build, Tammy's locked face, Janae, kids, and multi-character scenes (108 has
  three people + a drawing; 103 has two people + a record). Multi-character video
  generation is where these models drift hardest.
- **Cost/availability:** generation is via the built-in media route (round-2 files are
  `media-generation-v41r2-*`); per-clip cost/limits are not recorded in the gate
  reports. 10 s per clip, ~6 clips per round. A 20 s cut needs 2–3 good clips; the
  round-2 hit rate was 6/6 after the round-1 failure (0/6 usable, photoreal) — the
  method needed a full prompt-fix round to converge. Budget for one failed round per
  new character or setting.

**What it fixes:** real movement (the only method here with measured continuous motion),
within-clip likeness, and the flipbook feel — a 10 s clip IS animation, not pages.
**What it cannot fix:** 16:9 (unproven), per-frame anatomy errors (only trim/re-roll),
directed poses at exact frames, multi-character scenes (unproven), lip sync.

**Verdict: the most promising motion method we have — but it must prove 16:9 FIRST,
on one clip, before it is the episode method. It is the motion ENGINE, not the whole
pipeline: it still needs keys, layout, a locked background plate, and a sakkan gate
around it.**

### (c) img2img from keys / pose-conditioned generation

**What it is:** start from an approved key drawing (or a pose skeleton / line-art /
depth map) and generate variations at low denoise (BIBLE: img2img denoise 0.45–0.6 +
Lineart/Canny ControlNet; adapters PuLID ~0.7 as bootstrap) — each new drawing
descends from the key instead of from a text prompt alone.

**What it fixes:** drift BETWEEN a key and its neighbours (the inbetween starts from the
key's actual lines, so the face, costume, and background start correct and only the
pose changes). This is the only generation method here with a MECHANISM for continuity:
the key is the parent, the inbetween is the child. Used for keys→inbetweens on the BODY
and for background-plate-consistent variations, it directly attacks defect 2's cause.

**What it cannot fix (and the standing bans):**
- **Faces are OFF-LIMITS.** PIPELINE-V2-DRAWN.md (owner verdict 2026-11-11): "AI
  inbetweeners (ToonCrafter, AnimeInbet, EISAI, RIFE-anime) and pose-guided diffusion
  (ControlNet / OpenPose / line-art conditioning) are NOT used on likeness-locked
  faces. That conflicts with the likeness law." So img2img/pose conditioning cannot be
  the face-consistency method. Faces stay on the key + the settei + the human gate.
  Any non-face use needs its own honesty label and approval.
- **The real lock doesn't exist yet.** The BIBLE's adopted lock is Personal LoRA v2
  (Phase 0 curate photos → Phase 1 face spec → Phase 2 bootstrap portraits → Phase 3
  LoRA v2, kohya-ss rank 24–32, LR 1e-4, ~1,200–1,600 steps, trained on 15–25 APPROVED
  anime portraits → Phase 4 settei from the frozen LoRA → Phase 5 per-shot LoRA @0.8
  + control). Status per REAL-DRAWINGS-AND-LIKENESS-LAW.md: **STAGED — not trained.**
  The LoRA has been the plan since 2026-11-10 and has never been built. Until it exists,
  img2img has no identity lock to condition on — it is just a fancier re-roll.
- **It does not generate motion.** img2img makes one drawing from one drawing. The
  MOTION still has to be specified (which pose, at which frame, spaced how far along
  the path) by a human with a timesheet. It is a drawing aid, not an animation method.
- **16:9 is a choice, not a gift.** img2img CAN run at 1920×1080 natively (it takes the
  key's dimensions) — this is its real advantage over the grid method for defect 1:
  a 16:9 key begets 16:9 inbetweens. But only if the keys are 16:9 and the assembly
  stops fitting cells into 1080 squares. One more asset for this: the wire-up stack
  already lists **MiniMax H3 Image (ComfyUI, open weights, 6 steps, reference-image
  editing, NATIVE 16:9)** as the reference-edit tool for settei
  (REAL-DRAWINGS-AND-LIKENESS-LAW.md, wire-up stack) — a native-16:9 image tool is
  already in the stack; whether it is installed/working is a prerequisite check for
  the proof lane, not a new hunt.

**Cost:** needs a GPU for training (Kaggle T4 per the BIBLE — 16 GB workable, 24 GB
comfortable; SDXL inference 8–12 GB VRAM). Training is the one-time cost; inference is
cheap after. The BIBLE already scoped it; the work is unstarted, not unscoped.

**Verdict: the right ANATOMY method for bodies/backgrounds, once the LoRA exists — and
banned for faces. It is a complement to Method 3, not a rival: Method 3 moves, img2img
locks. Neither alone clears the bar.**

### (d) 2D rig / puppet methods (3D PAUSED — 2D only)

**What exists:** the Gumball XFL structure (61 symbols; per-VIEW symbol sets
BACK/FLOPPED/FRONT; HEAD comp = EYES / MOUTH / HEAD BASE / EARS; EYES library of
labelled states incl. blink cycles; MOUTH library of per-emotion lip-sync sets, 444
frames; arms split at the joint with FRONT parts; BODY comp) — measured from the real
file, not a description. Our Blender Grease Pencil puppet template (37 bones, 24
drivers, 10-drawing mouth, 4-state eyes, 18 proof renders) and the cutout PNGs
(`designs/cutout-*.png`, separated head/hair/torso/limbs/eyes/mouths). PIPELINE-V1-
PUPPET.md documents the build (planes parented to empties/bones, keyed on twos/threes,
multiplane BG plates, real camera move).

**What it fixes:** anatomy consistency (the SAME pieces, the SAME face — drift is
structurally impossible for the parts that exist), framing (full-frame by construction
— the puppet is staged in the 16:9 field with a real camera), and cost (pose once,
reuse forever; mouth/eye swaps are a library, not a generation).

**What it cannot fix — and the owner's existing ruling:** PIPELINE-V1-PUPPET.md,
owner verdict 2026-11-11: the cutout-puppet method is FINE for simple scenes, but
"Do not use V1 (or still-style part-transforms of one sheet drawing) for official
episode animation. Official CUT 101 is cut101-v3 and forward, under the real drawings
test." A later pass on CUT 101 v1/v2 (clean sheet ink, parts rotated) still failed:
the owner called it "a still image with edits, 'a Microsoft Word slideshow'." V1 stays
available ONLY for intro, outro, and secondary/tertiary packaging. **The owner has
already ruled the puppet OUT for official episode cuts.** A plan that proposes the
puppet as the episode method is proposing something he already rejected, for the same
reason he rejected the stills: parts sliding on bones read as a still with edits, not
as drawings. The puppet's own honesty rules say it: "Label the cut CUTOUT_PUPPET.
Count cutout-puppet exposures, never claim unique inked genga/douga. Do not call a 3D
transform, blink-swap, or scale pulse 'a new drawing.'"
- **The 3D-pause collision:** the V1 puppet is a **2.5D Blender EEVEE** build (planes
  in 3D space, bones, EEVEE render). The owner paused ALL 3D work. Whether a Grease
  Pencil / Blender puppet counts as "3D work" under that pause is an OWNER CALL, not
  something this study can decide. The non-Blender alternative — a flat 2D cutout
  (Flash/XFL-style symbol puppet, Tahoma2D/OpenToonz, Krita frame source) — avoids the
  pause entirely, but it is the same LOOK the owner already limited to packaging.
- **What the puppet CANNOT do even in its own lane:** new poses (it can only pose the
  pieces that exist — a new head angle needs a new drawn view set), new expressions
  beyond the library, full-body locomotion (walk cycles from cutout pieces read as
  paper dolls — the Gumball file has per-VIEW leg symbols for exactly this reason, and
  building a walk that way is a full view-set build per character), or any drawing that
  isn't a re-pose of approved art.

**Where the puppet DOES belong (honest role, inside the owner's ruling):**
holds and acting micro-motion (blinks, mouth swaps, breath, head turns within a drawn
view), secondary motion layered over Method 3 or drawn keys, intro/outro/packaging,
and the "one moving part" layer of the shorts-study grammar. It is the ACTING layer,
not the MOTION layer.

**Verdict: keep for holds/acting/packaging exactly as the owner already ruled. Do NOT
propose it as the episode-motion method. The 3D-pause question (does a Blender GP
puppet count as paused 3D?) goes to the owner as an open item — the plan does not
assume an answer.**

### 3.5 The method map (one table)

| Method | 16:9 full-frame | Anatomy holds | Real movement | 12+ UNIQUE dps | Owner status |
|---|---|---|---|---|---|
| (a) Grid drawings | NO (cells ~1.1:1, fit-in-1080) | NO (re-roll per cell) | NO (flipbook) | NO on unique (7.65 precedent) | current default — RETIRE for official cuts |
| (b) Method 3 video | UNPROVEN (960²/1280² square so far) | PARTIAL (holds within a clip; transient inventions) | YES (MAD 31–54) | N/A — continuous, not counted in drawings | owner-approved for AMV; episode use needs the 16:9 test |
| (c) img2img / pose | YES if keys are 16:9 | PARTIAL (bodies/BG only; faces BANNED; LoRA STAGED not trained) | NO (drawing aid, not motion) | N/A | BIBLE-adopted pipeline, unbuilt |
| (d) 2D puppet | YES (staged in-field) | YES (same pieces) | NO for episodes (reads as still-with-edits) | NO (exposures, not drawings) | owner-ruled: packaging/intro only, NOT official cuts |
| (e) V2 drawn (3D-rig under-drawing) | YES | YES | YES | YES by construction | method of record — **BLOCKED by the 3D pause** |

Row (e) is the gap the study has to name plainly: the show's own approved drawn
pipeline (PIPELINE-V2-DRAWN.md — pose a 3D toon rig to each key/inbetween, render clean
line art + cel as the under-drawing, lock color to the sheet) is the one method that
clears the whole bar — and it is unavailable while 3D is paused. The plan in §4 does
not pretend otherwise. It builds the episode method from (b) + (c) + the layout/sakkan
discipline of (e), and it names the V2 route as the thing to resume when the owner
lifts the pause — it does not smuggle 3D back in under another name.

---

## 4. CONCRETE PLAN — what changes, in order

### 4.1 STOP (effective immediately, no new work on these)

1. **STOP the grid-drawings method for official episode cuts.** No new 12-cell grids
   for CUTs 102–112 or any official cut. The method is retired to boards/panels/keys
   exploration. Any grid already generated but unassembled is storyboard material, not
   douga.
2. **STOP the fit-in-1080 / blurred-fill assembly.** Delete the pattern from every
   assembly script (the `bg = blurred cover + fg = fit-within-1080` composite in
   assemble.py / assemble104–110.py / assemble107.py / build108-full.py). No new cut
   ships with a blurred-fill or black-bar surround. The blurred fill is not a background
   and never was.
3. **STOP counting exposures as drawings.** The 12/s floor is UNIQUE drawings/sec,
   measured from the delivered file. Holds are holds: labelled in the timesheet, never
   counted toward the floor. CUT 101 v4's 7.65 unique dps precedent is retired as a
   precedent — it is the old bar, and the owner just ruled it insufficient.
4. **STOP per-cell-only gating.** A cell that passes alone and fails in sequence fails.
   The 111 gate ("15 pairs >20%, all grid-boundary reframes — PASS") is the last gate
   of that kind.
5. **STOP generating faces by re-roll.** No new face for a locked character comes from a
   fresh generation. Faces come from the key + the settei + the approved portraits.
   (Already the law — PIPELINE-V2-DRAWN.md; now enforced at the gate instead of stated
   in the doc.)
6. **STOP re-drawing the background per cell.** No background is generated inside a
   character cell again. Backgrounds are plates (§4.2).

### 4.2 START — the new cut pipeline (five changes, in build order)

**Change 1 — Layout first, one layout per cut (fixes framing + background drift).**
Before any drawing or clip is generated for a cut, the cut gets a LAYOUT: one 1920×1080
field (12-field graticule, title/action safe), the camera size/angle/movement written
down, the background as ONE plate (drawn/generated once, at 1920×1080, from the approved
location art — the repo already has `production/backgrounds/` and branch
`bg/ep01-locations`; do not start a competing BG tree), and the character's staging
positions marked on it. The layout is the document the keys fill and the clips are cut
against. No layout → no generation. This is the missing step §2.2 names: our pipeline
has keys with no layout. Cost: one layout drawing per cut (human or generated-then-
gated). This one change kills the grid-boundary reframes (there is one camera per cut,
not one per grid) and the morphing backgrounds (there is one plate per cut).

**Change 2 — Generate 16:9 natively, assemble full-frame (fixes defect 1).**
- Keys: 16:9 native (1920×1080) or 3:2 center-cropped to 16:9 (already proven — 103/104/
  105/110 keys do this and they are the only full-frame moments in the set). Never
  squashed, never fit-in-1080.
- Douga/inbetweens: 16:9 native — either img2img from a 16:9 key (§3c) or Method 3 at
  16:9 once proven (§4.4 test 1). If a generation route cannot do 16:9, that route does
  not make douga. Period.
- Assembly: full-frame composite through the SATSUEI STATION
  (`tools/studio/satsuei/` — Blender Compositor + VSE stack BG → character → FG → FX →
  camera → glow/grade/grain), not the PIL fit-in-1080 scripts. The station is PARTIAL
  (script, not a rendered .blend) — finishing it is a prerequisite lane, not a nice-to-
  have. If the station cannot be finished before the first proof, the proof assembles
  with a MINIMAL full-frame compositor (ffmpeg overlay of full-frame layers, no blur
  fill, no center-paste) and the station landing is tracked as a blocker for cut 2.
- Reframe vs extend, decided: REFRAME (center-crop 3:2 → 16:9) is approved for keys —
  it is already proven in the set. EXTEND (outpainting a square cell to 16:9) is NOT
  approved — no evidence it holds likeness or background continuity, and it would put
  generated filler at the frame edges where the eye goes first. Any existing square
  cell that cannot be reframed to 16:9 without cutting the subject is DISCARDED as
  douga, not extended. (Its key can still be re-staged in 16:9.)

**Change 3 — Lock anatomy with the LoRA + key-conditioned inbetweens (fixes defect 2).**
- BUILD the Personal LoRA v2 (BIBLE Phase 0–5, kohya-ss rank 24–32, LR 1e-4,
  1,200–1,600 steps, trained on 15–25 APPROVED anime portraits per character, hair
  captioned per image). It has been STAGED since 2026-11-10 and never built; it is now
  the critical path for anatomy, not a background task. One character first (Quezada —
  most Method 3 evidence, most clips, clearest anchors), then the rest in cast order.
  Compute: Kaggle T4 (16 GB workable) per the BIBLE. If the LoRA cannot be trained,
  say so plainly and the plan falls back to key-conditioned img2img + human correction
  — it does not fall back to re-rolling.
- Inbetweens are CONDITIONED on keys: img2img from the neighbouring keys at denoise
  0.45–0.6 + Lineart/Canny ControlNet, per-shot LoRA @0.8 — for BODY, costume, and
  background-continuation. FACES stay on the key (no pose-guided diffusion on locked
  faces, per PIPELINE-V2-DRAWN.md). Where the generator still drifts a face, the
  drawing is corrected by hand against the settei (Grease Pencil draw-over / shape-key
  style correction loop from the deep-dive) or rejected — never passed with a note.
- One COLOR MODEL per character per cut (shiage): the palette file is the law
  (`tools/studio/shiage/universe-palette.gpl` exists; per-character colour-model sheets
  are owed). Skin tone, hair, and costume colors are numbers, not prompts. A drawing
  whose skin value is off the model fails the gate — this is what stops 104 f504→f526.
- Props and background elements get the same treatment as characters: the board, the
  vinyl, the poster, the phone are LOCKED OBJECTS with one reference each per cut.
  A poster that changes person mid-cut is a failed cut, not a note.

**Change 4 — Motion by path, holds by label (fixes defect 3).**
- Every cut gets a TIMESHEET before generation (the X-sheet: one row per frame, drawing
  per frame, twos/threes/ones PER BEAT, camera column, dialogue column). The timesheet
  template exists (`tools/studio/timesheet/timesheet-template.csv`, 144 rows = 6 s @
  24 fps, A/B/C/FG/FX columns). No beat without a stated rate; no cut without a
  timesheet. The timesheet is the plan the drawings answer to — currently the frame map
  is written AFTER the drawings exist, which is backwards.
- Keys define the motion path: pose A → pose B, with inbetweens SPACED along the arc
  (close together = slow, far apart = fast — the CUT 000A thumb-stroke lesson, applied
  at cut scale). Each inbetween must sit a readable distance from the last drawing on
  the path; a drawing in (nearly) the same place as the previous one is a HOLD, not an
  inbetween, and is labelled as one.
- Holds are the method, not the failure: pose holds with ONE moving part (the
  shorts-study grammar — slow anticipation, staged eye-open, point lands and HOLDS
  while effects/breath/hair move, cause → effect → resolve each given its own frames).
  A 4-second beat is typically: 1 s anticipation (twos, small movement) → 1 s action
  (ones for the snap, or twos with wide spacing) → 2 s hold with secondary motion
  (breath, hair, effect, blink). That is real anime pacing, and it needs FEWER unique
  drawings than the current method burns — the current method spends 12/s on churn and
  gets no motion for it.
- Effects are their own layer with their own timing (swirl 24–36 f accent vs 279 f
  sustained transformation — do not conflate; sparkle 2–6 f on ones; impact 2–4 f).
  Stands, wisps, flames, shadow creatures, and the vinyl-label art are FX layers over
  the character, never baked into the character cell. This is what stops the Stand
  changing form every grid (107) and the shadow creature appearing from nowhere (109).
- Camera moves live on the background layer (pan 48–120 f, zoom as a percentage change
  with fairing) and are written on the timesheet's camera column. No camera move is
  ever an accident of the next grid.

**Change 5 — The gate becomes a sequence gate (fixes the gate hole).**
New gate, per cut, all measured from the DELIVERED mp4 (not from the cells):
1. **Frame-fill gate:** sharp picture covers 100% of 1920×1080 in every sampled frame
   (sample every 24 f + every beat boundary). Any blurred fill or black bar = FAIL.
   No exceptions, no "accepted with note".
2. **Sequence gate:** the cut is watched at 1 fps + at full speed, in order. Any anchor
   break between adjacent drawings (face, skin tone, costume, hair, prop, background,
   poster) = FAIL, named with frame numbers. The gate reads PAIRS, not cells.
3. **Motion gate:** unique drawings/sec measured from the file (count distinct drawings,
   not exposures) ≥ 12, AND a spacing check: each drawing-to-drawing step moves a
   readable distance along its path OR is a labelled hold. A cut that passes the count
   and fails the spacing fails.
4. **Framing gate:** camera position/size changes only where the timesheet boards a
   cut or a camera move. Grid-boundary reframes = FAIL (111's "15 pairs >20%" would
   fail this gate).
5. **Owner gate unchanged:** he confirms each cut, couple-at-a-time for inbetweens
   (the 2026-11-11 movement gate). The sequence gate is what stops the owner having
   to catch in one viewing what eleven gates passed.

### 4.3 What happens to CUTs 102–112 (not a rebuild order — a triage)

This study does NOT order a rebuild. It triages, so the owner can call it:
- **Keep as storyboards (no animation fix needed):** all 11, as they stand — the boards
  are good and the owner already said so. Nothing is thrown away.
- **First rebuild candidate (after the proof, §4.4):** CUT 111 — worst pillarbox, simplest
  readable motion (walk + notice + grin), one character, one background plate, one
  poster as a locked object. It is the cut where the fix is most visible and the work
  is smallest.
- **Second:** CUT 106 (diary page-turn) — the simplest motion in the set and the show's
  core language; but it needs a real page-turn drawn as a motion (not a photo of a book)
  and a decision about whether the diary is a drawing or a photo. Do not rebuild it as
  a held still with a number ticking.
- **Hardest, do last:** 102 (full-body skate trick, airborne physics, two outfits),
  108 (three people + a drawing that itself animates), 112 (the phone-in-black concept
  needs re-boarding — a phone screen is a legitimate composition, but it must be a
  COMPOSITION: the phone large in a real 16:9 frame with Ozzie's hands and the night
  street around it, not a strip on black).
- **Do not touch:** the theme song / song redo lanes (separate work, untouched by this
  study).

### 4.4 FIRST PROOF — one short beat, new method, owner judges before anything else

**Recommendation: CUT 111 Beat A — Ozzie walks past the poster (4 seconds, 96 frames),
rebuilt full-frame 16:9 with the new method. DO NOT BUILD IT YET — this plan goes to
the owner first.**

Why this beat: (a) it is the worst defect in the set (33% portrait strip on black), so
the fix is unmistakable; (b) the motion is the most mechanical and therefore the most
honest test — a walk cycle (12 drawings per 24-frame cycle on twos) either reads as a
walk or it doesn't, no hiding; (c) one character, one background plate (the wall +
poster as a locked object), one locked prop set — the smallest scope that still tests
all three fixes at once; (d) the notice + grin that follows (Beat B/C) is already
boarded, so the proof can extend to 6 seconds (walk 3 s + notice 1 s + grin 2 s with
secondary motion) if the owner wants the acting test too — but the 4-second walk is the
proof, the rest is optional.

**Two tests BEFORE the proof is built (each is one generation call, not a cut):**
- **Test 1 — Method 3 at 16:9:** one 10 s clip, Quezada or Ozzie, 1920×1080 native (or
  the generator's widest 16:9). PASS = the clip arrives 16:9, 2D anime, likeness holds,
  real motion. FAIL = square only, or 16:9 with squashed/cropped anatomy. If Test 1
  FAILS, the proof is built by Change 2/3 (16:9 keys + key-conditioned inbetweens),
  and Method 3 stays an AMV/shorts tool until its 16:9 route is found. Do not promise
  the owner a Method 3 episode cut before Test 1 passes.
- **Test 2 — LoRA v2, one character:** Quezada LoRA trained (BIBLE Phase 3) and tested
  at 0.6/0.8/1.0 on a held-out key. PASS = anchors hold across 5 test generations
  (neck tattoo, septum, branch mark, dread tips, skin tone). FAIL = drift at any weight
  → fall back to key-conditioned img2img + human correction, and say so.

**Proof acceptance criteria (all measured from the proof file, owner judges):**
1. Sharp picture 1920×1080 in every frame — zero blurred fill, zero black bars.
2. Walk reads as a walk: 12 drawings per 24 f cycle on twos, feet contact the ground
   in order, stride length constant, wall/poster/shadows do not move.
3. Anchors hold: durag, chain, skin tone, poster art identical in every frame.
4. Unique drawings ≥ 12/s measured (48 unique in 4 s, holds labelled separately).
5. No frame is a re-roll of the previous frame's idea: every drawing is a step on the
  walk path or a labelled hold.
6. The proof is shown to the owner as a 4-second clip, not a contact sheet.

**What the proof is NOT:** not a rebuild of CUT 111 (the rest of the cut waits for the
proof's verdict), not a new pipeline (it uses the five changes in §4.2 on one beat),
not a promise about the other 10 cuts. If the proof fails any criterion, the method is
revised and the proof is re-run — the cut is not rebuilt on a failed proof.

### 4.5 Open questions for the owner (decisions only he makes)

1. **Method 3 at 16:9** — if Test 1 fails (square only), is the episode method
   key-conditioned drawn inbetweens (slower, more human correction) or do we keep
   hunting for a 16:9 video route? (Do not assume; ask after Test 1.)
2. **The 3D pause and the puppet** — does the pause cover Blender Grease Pencil
   puppets (the V1 2.5D build), or is "2D only" satisfied by GP drawing in Blender?
   This decides whether the acting layer (§3d) can use the existing GP template or
   must be flat-2D (Tahoma2D/OpenToonz/XFL).
3. **The V2 drawn pipeline** — when (if ever) the 3D pause lifts, V2 (3D-rig
   under-drawing → clean line art + cel) is the method of record that clears the whole
   bar. Is the (b)+(c) plan in §4.2 the permanent episode method, or a bridge until V2
   resumes? The answer decides how much to invest in the LoRA vs the rig.
4. **CUT 112's concept** — a phone screen IS a legitimate 16:9 composition (phone
   large, hands + night street around it). Is the re-board "phone as a big object in a
   real frame" or "cut the phone beat entirely"? The current beat cannot be fixed by
   reframing alone.
5. **CUT 106's diary** — is the diary a DRAWING (anime paper, drawn hands) or a PHOTO
   (real book, real hands)? The delivered cut mixes both. The rebuild needs the call
   before the layout.

---

## 5. SOURCES (everything above traces to one of these)

- Delivered cuts + assembly code: `~/workspace/_panels-fill-20261114/repo/episodes/ep01/
  cut{102..112}-*/` — `cut*.mp4` / `dreamgirl_ep01_cut*_v*.mp4` (+ `_sfx`), `assemble.py`,
  `assemble10{4,5,6,9,10}.py`, `assemble107.py`, `build108-full.py`, `GATE-REPORT*.md`,
  `FRAME-MAP.md`, `DIFF-REPORT.md`, `timesheet.csv`.
- Show law: `~/workspace/dream-girl/docs/BIBLE.md`, `docs/CAST.md`,
  `skills/dream-girl-scene-builder/SKILL.md`, `docs/production/ANIME-FPS-AND-CONSISTENCY.md`
  (v1.1), `docs/production/DELIVERY-SPEC.md`, `docs/production/PIPELINE-V1-PUPPET.md`,
  `docs/production/PIPELINE-V2-DRAWN.md`, `docs/production/REAL-DRAWINGS-AND-LIKENESS-LAW.md`,
  `docs/production/MUSE-OPERATING-RULES.md` (cited), `docs/production/TIMING-STANDARD.md` (cited).
- Reference material: branch `reference/show-production-material` —
  `production/reference/STUDY-NOTES.md` (17 shows; sakugabooru, Settei Dreams, archive.org,
  Sakuga Blog, Kanzenshuu); branch `study/shorts-20261114` — STUDY.md (two smooth moments,
  measured from the clips); branch `tools/real-studios-deepdive` — STUDIO-DEEP-DIVE.md §7
  gaps G1–G11 (placement, satsuei station, timesheet, shiage, lip-sync, mocap, sensatsu,
  per-shot correction, polarity, frame-rate rule, detail spike) + REAL-STUDIO-GAP-AUDIT.md.
- Method 3 evidence: `~/workspace/_quezada-reel-230-20261112/` —
  `v4-work/v4.1-work/GATE-REPORT-AMV-V4.1.md`,
  `v4-work/v4.1-work/v4.1-round2/GATE-REPORT-AMV-V4.1-ROUND2-CLIPS.md`,
  `v4-work/v4.1-work/GATE-REPORT-AMV-V4.1-CLIPS.md` (round-2 section).
- Measurements made for this study (2026-11-15, /tmp/study-frames/): ffprobe on all 11
  mp4s (1920×1080, 24 fps, 432–528 f); 1 fps contact sheets (226 frames, viewed
  own-eyes); 9 full-res frames (c102-f312, c103-f144, c104-f504, c104-f526, c105-f048,
  c105-f192, c108-f264, c111-f024, c112-f120); per-second mean-abs-diff (33.3–65.8) and
  sharp-width energy spans (median 34–79%, code-grounded widths in §1.0). The per-frame
  unique-drawing recount (full-decode diff) was started and killed mid-run: the shared
  VM was CPU-starved by concurrent lanes (a cut111-r1 render + song-lane ffmpeg); the
  lane-claimed unique counts in §1.0/§1.3 are used instead, and the flipbook conclusion
  does not depend on them (it rests on the 1 fps diffs + own-eyes sequence viewing).
  Contact sheets + full-res frames are in /tmp/study-frames/ (ephemeral; re-extractable
  from the delivered mp4s with the commands in this study's workdir CHECKPOINT.md).

## 6. WHAT THIS STUDY DID NOT DO (scope honesty)

- Did not build, redo, or re-render any cut. Did not touch the theme song or song redo
  lanes. Did not merge anything (branch `study/episode-animation-20261115` to be created
  when the quota wall opens; this doc staged there).
- Did not verify whether the Method 3 generator offers 16:9 (Test 1 in §4.4 is the
  verification — it needs a generation call, which is build work, not study work).
- Did not train or test any LoRA (Test 2 in §4.4).
- Did not finish the satsuei station (it is a script + a proof, not a rendered .blend;
  finishing it is a prerequisite lane in §4.2 Change 2).
- The "black tail" reading in an early draft of the contact sheets was WRONG: the black
  squares in the last rows of the 106/109/110 sheets are empty slots in the sheet layout
  (18 frames don't fill a 5×4 grid), not black video frames. Corrected before delivery.
  The c104 "skin goes white" reading was also corrected on full-res check: skin pops
  warm tan (f504) → pale grey wash (f526), not white — still an anchor break, stated
  accurately in §1.2.
