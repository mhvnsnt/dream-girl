# FLOW DIAGNOSIS — Why Our Clips Do Not Flow Like Real Anime

**Date:** 2026-11-12. **Lane:** flow-diagnosis. **Workdir:** `~/workspace/_flow-diagnosis-20261112/`
**Owner order (~16:52 CT):** he likes the clips but they do not flow like real anime — jumpy and
fast. Understand EXACTLY what is wrong, measured, so we can start correcting it. His reference
for flow is Sanji Nai Chin's video (JFTe5fbERGg), which he says is so much better than ours.

**Standing rule set in this turn: safety applies at EVERY tier, V2/V3 intro cuts included — a low
tier never excuses a seizure-risky flash rate.** The flash-rate measurement itself belongs to the
photosensitivity lane (`~/workspace/_photosensitivity-safety-20261112/`, doc
`docs/production/PHOTOSENSITIVITY-SAFETY.md`); this doc does not duplicate it. It names the
flow defects that share the same root cause as the safety problem: a frame that never rests.

## What was measured (method, not vibes)

**Clips:** Boochie sword v2-fixed (`proof/boochie-sword-v2-fixed-48fps.mp4`, 462f @48fps, 1280×1280)
and Quezada + shugorei douga v1 (`proof/quezada-shugorei-douga-v1.mp4`, 248f @48fps, 1280×1280).
Frames extracted at 320px and measured with OpenCV (`measure.py`, `measure2.py` in the workdir).

**Control:** *Magical Suite Prism Nana* henshin (sakugabooru sb_320631, 738f @23.976fps), measured
the same way. Its energy numbers are the real-anime baseline. One method limit, stated honestly:
template-match head tracking on the Nana control was INVALID (a transformation changes the
character and cuts inside segments, so the head template from a segment's first frame cannot
match later frames) — the Nana head numbers are NOT used. Only Nana's energy stats are used.

**Sanji reference:** his skill file (`~/workspace/_sanji-nai-chin-20261112/cartoon-scene-builder-SKILL.md`,
read in full) + his video page (JFTe5fbERGg, "AI Animation Pipeline: How I Make Cartoons 100% With
AI"). The skill IS his method — the video is a Higgsfield pipeline (character sheets, location
views, voices, @-tagged references), and the flow comes from the directing chain, not the tool.

**Real-anime timing numbers:** `~/workspace/_anime-timing-measure-20261111/TIMING-MEASUREMENTS.md`
(eye snap-open 1 frame; head turn front→profile 5 drawings, done on 3s; transformation 25–31 s;
swirl 279f; camera locked or cutting, never drifting).

## The headline numbers

| Measure | Sword v2-fixed | Shugorei douga v1 | Prism Nana (real anime) |
|---|---|---|---|
| Change per second (mean gray-level change × fps) | **2175** | 398 | **201** |
| Frames that are true holds (energy < 1) | **5.9%** (divider only) | 76.1% (pixel-frozen) | 35.3% |
| Frames changing by >30 gray levels | 62.9% | 14.6% | 5.2% |
| Background change per frame (corner regions) | 43.18 | 3.77 | 7.77 |
| Head jump per frame, drawn segments (320px scale) | **9–48 px** | 2–11 px | — (method invalid) |

The sword clip changes **~11× faster per second** than a real TV transformation sequence. The
shugorei clip is the opposite failure: three-quarters of its frames are pixel-identical, and the
drawn bursts in between jump the head.

## What Sanji does that we do not (the comparison)

Sanji's chain: **idea → shots → timestamps → camera → actions → dialogue → references → final
prompt.** Every second is claimed by a shot before anything is generated:

- **Shots:** one clear action per shot; a shot runs 3–5 seconds.
- **Timestamps:** they tile the duration exactly — no gaps, no overlaps. Unclaimed seconds get
  improvised by the model.
- **Camera:** size, angle, and movement called per shot. Static and slow push-in are the
  workhorses; movement only when it earns its place. A framing change happens at a `CUT TO:`
  with a reason, or as a `CONTINUOUS` camera move — never inside a shot by accident.
- **Actions:** blocked like a stage director — where each character is, what they do, where they
  look. Eyelines and small physical business sell the acting.
- **≤2 active characters per shot.** Others may be present but passive.
- **Dialogue:** ~2 words per second; some shots stay silent — action in silence reads better
  than wall-to-wall talk.
- **References:** character sheets, location views, props, voices @-tagged at first mention.
  Whatever the prompt leaves undefined, the model invents — so nothing important is left
  undefined. A locked asset cannot drift.
- **Fixes change as little as possible.** One shot wrong → rewrite only that shot. A small
  glitch at the start or end → trim it in the edit, do not regenerate.

Our clips have **none of this above the cell level.** The frame maps list cells, not shots. No
shot list, no timestamps, no camera call, no locked framing. Each generated cell re-rolls
framing, head position, and scale on its own — which is why all seven defects below exist.
The generator is doing the directing, one panel at a time, with no plan. That is the root cause.

## Defect 1 — The head never anchors (sword clip)

**Measured:** template-match the head crop from each run's first frame against every later frame
of the run. Head jumps **mean 9–48 px per frame at 320px scale (36–192 px at 1280)** in EVERY
run — old v2 cells AND new locked-face cells alike. In 58–100% of frames the jump exceeds 3 px;
in 27–89% it exceeds 10 px. The match score falls below 0.5 in up to 90% of frames (A FIERCE new),
meaning the head cannot even be found at the same scale — it is redrawn at a different size and
angle, not moved. Verified own-eyes: f13 → f14, two consecutive new cells inside the A FOCUSED
"locked-face" run — the head moves up-right, the framing rescales, the blade swings across the
frame. Same expression, different head.

**Why it breaks flow:** the head is the anchor the eye tracks. In real anime the head stays put
while the limbs move — a front→profile head turn is 5 drawings done on 3s (Sakuga Wiki), and an
eye snap-open is 1 frame, not a drift. When the head teleports 40+ px every frame, the eye
cannot lock onto anything; it reads as vibration, not motion. Sanji's version cannot do this:
the head is the same locked sheet asset (@-tagged) in every shot.

**Fix:** rebuild with a locked head — one head drawing per run, the body drawn around it (or the
puppet/rig: the head piece mounted once, body pieces moving under it). Gate: template-match
score ≥ 0.9 and head jump ≤ 3 px inside a run. **Lane:** sword rebuild lane (successor to
v2-fixed) — NOT another fix pass on v2 cells; the cells themselves are the defect.

## Defect 2 — No easing anywhere (sword clip)

**Measured:** per-beat motion energy is flat at 56–82 gray levels per frame, first half ≈
second half in all seven character beats (67 vs 72, 71 vs 72, 74 vs 68, 69 vs 75, 81 vs 83,
70 vs 72, 55 vs 57). No ramp-up, no peak, no decay. The top energy spikes (91–109) sit
INSIDE runs (f119, f122, f325–331, f357–365), not at beat boundaries — pops, not accents.

**Why it breaks flow:** a real motion has a shape — anticipation (energy rises), peak, then
follow-through that decays (the Disney 12 principles: slow in / slow out, anticipation,
follow-through, overshoot). Constant maximum speed from the first frame of a beat to the last
is not "fast action," it is a machine running at one speed. The eye expects the rise and the
settle; without them every frame feels equally urgent and none of them lands. Sanji's version
gets easing for free: a 3–5 second shot with one action has a beginning, a middle, and an end
because the timestamps force it.

**Fix:** plan each beat as a curve — anticipation → acceleration → peak → follow-through →
settle — and draw the in-betweens ON that curve (tweening: clean solid drawings at points on
the curve, never blends). Gate: per-beat energy must rise ≥ 30% from beat start to peak and
fall ≥ 30% to beat end. **Lane:** sword rebuild (frame map carries the curve per beat) +
per-effect timing from research (never guessed frame counts).

## Defect 3 — No rest anywhere in the clip (sword clip)

**Measured:** only 5.9% of frames are true holds (energy < 1), and all of them are the 24-frame
logo landing hold inside the divider. The character beats have NO holds at all — 62.9% of
frames change by more than 30 gray levels. Change per second is 2175 vs 201 for a real TV
transformation measured the same way.

**Why it breaks flow:** real anime alternates motion and holds — Nana is 35.3% true holds, and
on twos/threes half to two-thirds of frames are repeats. A hold is where the eye registers the
pose; without it, 47 new drawings a second is a flipbook on fast forward, which is exactly
what the owner said about v2. The divider is the only rest in the clip, and it is 3.5 seconds
of logo, not the character. Sanji's shots always have a rest built in: a shot ends on a pose,
a beat breathes before the next CUT TO.

**Fix:** build holds INTO the beats — the character's pose reads during a 12–24f hold after
each action peak — and stop using dps as the score. Dps counts drawings; it does not measure
flow. Gate: hold fraction per beat + energy-curve shape (Defect 2). **Lane:** sword rebuild
(frame map with holds per beat); quality loop adds hold fraction + energy curve to the tier gate.

## Defect 4 — The background never rests (sword clip)

**Measured:** corner-region change 43.18 per frame — **5.5× a real anime's background**
(Nana 7.77). The speed lines redraw completely every frame, so there is no stable anchor
anywhere in the frame. Corner-vs-center ratio is 0.81 (background changes almost as much as
the character); the shugorei clip's ratio is 0.30 — white void corners barely change while the
subject moves, which is the correct structure.

**Why it breaks flow:** speed lines are being used AS the motion instead of as an accent on
top of body motion. When the background flickers at full strength, the eye cannot track the
subject — there is nothing still to measure movement against. (The flash-rate safety half of
this is the photosensitivity lane's measurement; this is the flow half: no stable background
means no tracking.) Sanji: static and slow push-in are the workhorses, and the background is a
locked location view — it does not move unless the camera move earns it.

**Fix:** speed lines as an accent layer that appears at the action peak and fades — not
full-strength every frame. The background holds still while the body moves. Gate: corner-region
change per beat capped and reported. **Lane:** sword rebuild + satsuei/compositing lane (lines
as a separate layer with their own timing, not baked into the drawings).

## Defect 5 — Framing jumps inside runs (sword clip)

**Measured:** 50+ head-bbox size changes ≥ 24 px (at 320 scale) between consecutive frames
inside runs — f11 (49 px), f107–110 (81–97 px), f119–123 (54–148 px), f327–331 (114–132 px),
f421 (147 px). The documented f10 → f11 close-up → medium pop is one of dozens.

**Why it breaks flow:** in real anime a shot holds one framing until a cut; a push-in is a
deliberate camera move over seconds, not a jump between drawings. When the framing re-rolls
every cell, the viewer's sense of distance resets every 1/48th of a second — that is the
"jumpy" the owner feels, and no amount of face-locking fixes it, because it is not the face
that jumps, it is the camera. Sanji: every shot has a called size/angle/movement before
generation; a framing change only happens at a CUT TO with a reason.

**Fix:** lock one framing per beat — call it in the frame map before drawing (close-up /
medium / wide). A framing change is a new shot with a CUT TO, never inside a run. Gate: head
bbox size change < 10 px inside a run. **Lane:** sword rebuild (frame map carries a camera
call per beat) + the Sanji-method lane (shot plan with timestamps + camera before drawing).

## Defect 6 — Stop-start rhythm (shugorei clip)

**Measured:** 76.1% of frames are pixel-identical holds (energy 0.00, head jump 0.00 px) —
36f, 12f, 30f, 24f, 24f, 48f of frozen picture. The drawn bursts in between jump the head
5–11 px per frame (A point+wisp 5.07 px, C Ara wisp 11.34 px, over 10 px in 60% of frames).
Verified own-eyes: f128 → f129 — the red wisp appears AND Quezada's whole figure re-rolls
(head moves, dreads re-hang, body rescales). The generator redrew HIM while adding the wisp,
instead of holding him still and drawing only the new wisp.

**Why it breaks flow:** the clip alternates dead-frozen holds with bursts of new drawings.
Real holds are never pixel-frozen: a hold still breathes — hair settles, the chest rises, the
effect moves. That is why a 42f hold in real anime reads as alive, not a still. And the
bursts re-draw the subject instead of only what changed, so each burst starts with a visible
pop. Sanji: one action per shot, timestamps tile exactly, no dead seconds — every shot has
something moving, even if small.

**Fix:** holds get secondary motion (wisp drift, hair settle, breathing — drawn as a separate
layer so the head never moves); bursts draw ONLY what changes (the wisp grows, Quezada does
not move). Gate: hold frames must show secondary-motion energy (2–8 per frame in the effects
layer) while the head stays at 0.00 px jump. **Lane:** shugorei v2 / video-ramp lane (already
running — fold this in as its gate; its Act 2 is exactly this ramp).

## Defect 7 — No shot plan, no timestamps, no camera (both clips — the root cause)

**Measured:** neither clip has a shot list, a timestamp plan, or a camera call. The frame maps
list cells, not shots. Every defect above traces to this: framing re-rolls per cell (Defect 5),
no easing curve (Defect 2), no planned holds (Defects 3, 6), no locked head (Defect 1), no
stable background (Defect 4) — because each cell is generated with no plan above the cell.
The generator is doing the directing, one panel at a time.

**Why it breaks flow:** real anime plans on the konte/storyboard + time sheet (dope sheet) —
every drawing sits on a timed exposure sheet with a camera call. Sanji's chain does the same
thing for AI video: shots, timestamps, camera, actions, dialogue, references, then the prompt.
Without the plan, the best cells in the world still assemble into a slideshow, because
nothing decided what happens in each second before the drawing started.

**Fix:** every cut gets a Sanji-style shot plan FIRST — shots, timestamps tiling exactly,
camera size/angle/movement per shot, one action per shot, ≤ 2 active characters — and the
frame map is written FROM the shot plan. No drawing starts before the plan is gated.
**Lane:** a shot-planning lane per cut (start with the sword rebuild + the shugorei v2); the
scene-builder skill (staged in PR #83) becomes the required first step, not an optional doc.

## What Sanji's flow is, in one paragraph

Locked assets + a shot plan + a called camera + one action per shot + timestamps that tile +
silence where the action is the line. The character never drifts because the sheet is tagged;
the camera never jumps because it was called before generation; the rhythm never collapses
because every second belongs to a shot. Our clips have the drawings but not the directing.
The fix is not more drawings per second — it is a plan per second.

## Standing rules this diagnosis adds

- **Safety at every tier.** A V2/V3 intro cut is not exempt from the flash-rate gate. The
  photosensitivity lane's check runs on every clip before it is shown or staged.
- **Dps is not flow.** 47 drawings a second with a jumping head and flat energy is a
  flipbook on fast forward. The flow gate is: head jump ≤ 3 px inside a run, energy curve
  bell-shaped per beat, hold fraction per beat, framing locked per beat.
- **The shot plan comes before the drawing.** No cut starts drawing without a gated shot plan
  (shots, timestamps, camera, one action per shot).

## Sources

- Sanji Nai Chin skill: `~/workspace/_sanji-nai-chin-20261112/cartoon-scene-builder-SKILL.md`;
  video JFTe5fbERGg, "AI Animation Pipeline: How I Make Cartoons 100% With AI"
  (https://www.youtube.com/watch?v=JFTe5fbERGg).
- Boochie sword v2-fixed: `~/workspace/_boochie-sword-scene-20261112/proof/boochie-sword-v2-fixed-48fps.mp4`
  + GATE-REPORT-v2fixed.md + DPS-REPORT-v2fixed.md + FACE-LOCK-REPORT-v2fixed.md +
  FRAME-MAP-BOOCHIE-SWORD-V2-FIXED.md.
- Quezada shugorei douga v1: `~/workspace/_quezada-shugorei-douga-20261112/proof/quezada-shugorei-douga-v1.mp4`
  + GATE-REPORT.md + FRAME-MAP-QUEZADA-SHUGOREI-V1.md.
- Real-anime timing: `~/workspace/_anime-timing-measure-20261111/TIMING-MEASUREMENTS.md`;
  control footage `~/workspace/_anime-timing-measure-20261111/footage/sb_320631.mp4` (Prism Nana).
- Longevity/bank: `~/workspace/_anime-longevity-research-20261112/REPORT.md` §5.
- Measurement scripts + raw numbers: `~/workspace/_flow-diagnosis-20261112/measure.py`,
  `measure2.py`, `measurements.json`, `measurements2.json`; extracted frames
  `frames/sword/`, `frames/shugorei/`, `frames/nana/`.
- Photosensitivity lane (flash-rate measurement — not duplicated here):
  `~/workspace/_photosensitivity-safety-20261112/CHECKPOINT.md`.
