# TIMING STANDARD — the bar for how Dream Girl moves

**Status:** CURRENT — Dream Girl production standard.
**Scope:** all Dream Girl animation — intro cuts, episode cuts, cycles,
transformation beats, marketing cuts.
**Adapted from:** `mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start`
`show/production/animation-method/TIMING-STANDARD.md` (Industry Method
v1.1, landed 2026-10-28) + `timing_rules.json` — the FORMAT, the bar,
and the gate discipline. No Mochiichao canon, species, palette, or
text is copied. Every worked example below is Dream Girl's own.
**Companion files:** `TIMING-SYSTEM.md` (the xsheet grammar — the chart
format this standard is the bar for), `timing_rules.json`
(machine-readable rules — the checker input), `XSHEET-TEMPLATE.md`,
`../episodes/ep01/timing/XSHEET-EP01-INTRO.md` (the first filled chart).
**Host:** douga (generated frame-by-frame) + Blender/Grease Pencil
puppet rigs — NOT Tahoma2D. The timing bar ports; the tool wiring does
not.

## 0. The owner's goal, in his terms — read this first

The point of this whole stack is to **skip the manual animation step
and get the show made faster at TV-anime standard**: more movement,
more real-cartoon feel, a higher frame-rate feel on screen. Speed
comes from the tooling and from doing it correctly in one pass —
**never from reduced on-screen motion.**

TV-anime industry standard is the **lowest acceptable bar**, not the
target. We reach it, then go beyond it (§10).

Three things are **below-bar defects**, named here so they can never
be mistaken for the standard:

1. **Uniform low-rate output** — a clip whose drawing rate never
   modulates: the same hold length from first frame to last, no
   accents, no contrast. That is not "efficient TV timing"; TV
   timing modulates by design (§4).
2. **Smooth interpolation** — every frame slightly different, no
   drawn holds at all. It reads as morphing, not as drawn animation,
   no matter how high its frame rate is. Dream Girl's standing ban
   applies: NO RIFE, NO AI frame interpolation, NO video-gen
   in-betweens on character layers. The owner's binding direction
   (22:36 CT) is **TikTok tweening, NOT interpolation**: clean,
   solid, snappy, bouncy, expressive drawings moving along a path
   with easing, squash/stretch, overshoot, and anticipation — each
   in-between a clean solid drawing at a point on the tween curve,
   never a blend of two keys. Interpolation is ghostly (translucent
   doubles, smearing, melting, warping) and is BANNED.
3. **Pacing failure** (§8): a technically complete file that holds
   every beat so long the viewer wants to look away before it hooks.
   **Attention is a production criterion.** A clip that loses the
   viewer in the first seconds is a failed deliverable regardless of
   its other gates.

## 1. Units — the owner's unit, and the headline floors

This production measures timing in **new drawings per second** —
how many *distinct authored drawings* the viewer actually gets each
second. That is the headline unit of this standard, of every chart,
and of the checker (§11). The master timeline runs at 24 frames per
second; what varies is how many genuinely new drawings land inside
each second of it.

**The floors (headline — drawings per second only):**

| Register / moment | Floor |
|---|---|
| Ending-credits / chibi register | **8 new drawings/sec** |
| Scene body, in moving passages | **12 new drawings/sec** |
| Action accents / impacts | **24 new drawings/sec** |
| **FAILED class** | **at or below ~3 new drawings/sec** |

**The house floor is twos = 12 drawings/sec.** Dream Girl's method
already matches: playback is 24 fps ALWAYS; on twos (12 drawings/sec)
is the default for most of a TV episode (dialogue, walks, ordinary
motion); on threes (8/sec) for slower/calmer/lower-priority cuts,
mixed with holds and camera moves on the BG layer; on ones (24/sec)
ONLY for action peaks / sakuga highlights (TIMESHEET-000A, owner order
22:11 CT).

*Vocabulary, defined once and used nowhere else as a headline:* at the
24 fps master, a drawing held for 3 frames yields 8 new drawings/sec
(the industry's term is "on threes"), held for 2 frames yields 12/sec
("on twos"), and a new drawing every frame yields 24/sec ("on ones" —
full animation, the **most** work there is, not the least). The savings
in TV production come from *choosing* where drawings go (holds, banks,
modulation); the on-screen result is *more* deliberate movement, not
less. Any reading of this standard as "lower rate = cheaper =
acceptable" is the exact misreading this section exists to kill.

**Grounded per-beat numbers (Dream Girl's own — TIMESHEET-000A, owner
order 22:11 CT; never guessed):** a standard TV episode is ~3,000–
4,000 drawings (300–400 cuts). A natural walk step is 12 frames
(24-frame cycle, 12 drawings on twos). A head turn is 10–16 frames
(slow: 24). A blink is 4–12 frames. A quick reach is 6–10 frames.
After an action settles, hold at least 12 frames.

**Per-effect timing rule (owner correction 22:25 CT — binding):** NOT
everything gets 3, 4, or 5 frames. Each effect/motion gets the number
of frames IT deserves: a quick sparkle = a few frames; a swirl = many;
a transformation = many; a thumb stroke = what a thumb stroke takes.
Vary the timing per effect/motion; record the per-beat timing on the
chart. Uniform per-effect timing is a defect, not a system.

## 2. Audit — what timing machinery already existed (2026-11-12)

Claims below are scoped to files actually read for this programme.

**Already real in Dream Girl:**

- `docs/production/ANIME-FPS-AND-CONSISTENCY.md` — the FPS doc: 24 fps
  always, twos default, threes calm, ones action peaks, plus the
  grounded per-beat numbers in §1 above. This standard does not
  replace it — the FPS doc states the rate; this standard is the bar
  the rate must hit, per cut, on a chart.
- `docs/production/templates/TIMESHEET-NOTES.md` + the lane timesheets
  (`TIMESHEET-000A.md`, `TIMESHEET-000B.md`) — per-beat timing with
  measured numbers and honest gaps (page turn, thumb stroke, slow
  pan, slow zoom NOT measured — no number claimed). The timesheet is
  the per-cut timing record; the xsheet (§6) is the per-cut exposure
  record. They agree or the map wins.
- The frame maps (`FRAME-MAP-000A.md`, `FRAME-MAP-000B.md`) — the
  single source of truth for play order, kept by the parent per owner
  order 22:02 CT. When a frame is inserted, the map is updated and the
  lane works from it. The xsheet is timed FROM the map, never instead
  of it.
- The movement gate (owner 21:54 CT): every drawing must be a
  different pose/position — real frame-to-frame movement, no 4–5
  second holds. The owner is the judge.
- The likeness standard (owner 22:08 CT, binding): every character
  traces to the APPROVED portraits + APPROVED images + good clip art
  + good sheets. Nothing off-model, nothing from an unapproved
  source. Selective colour changes palette only, never likeness.

**Honest measured state (2026-11-11/12) — both intro cuts are BELOW
the floor today, and this standard exists to close that gap:**

| Cut | Assembly | Unique drawings | Headline dps | Class |
|---|---|---|---|---|
| CUT 000A v5 "The diary opens" | 288f / 12.00s | 83 | **6.92 /sec** | **BELOW BAR** (target 144 = 12 dps; konte 176 = 14.67 dps) |
| CUT 000B assembly "The cast, as manga" | 320f / 13.33s | 70 | **≈5.25 /sec** | **BELOW BAR** (target 220) |

These numbers are reported honestly, not dressed up. v4's own
measurement adds the reason in-betweens alone did not fix it: each
generated drawing is a fresh redraw, and redraw variance (~30–60
mean|diff| for detailed full-colour cells) dominates the motion step,
so in-betweens add steps but cannot shrink them below that floor.
More in-between generation toward 12 dps is "going forward" work
(owner 23:22 CT: finish v5, show it, do better going forward). Do NOT
claim either cut hits 12 dps until a chart + a count proves it.

**Not in the repo:** any per-cut exposure/timing sheet before this
batch (the first is `episodes/ep01/timing/XSHEET-EP01-INTRO.md`); any
beat map for music sync (§7); any timing-profile checker tool (§11);
any audio bed with a gate record. Gaps this standard does NOT close
are listed honestly in §13.

## 3. Registers — which rate leads, where

A **register** is a passage's declared timing character, written on
its chart before production. Registers modulate *within* themselves
(§4); a register is a centre of gravity, not a uniform rate.

### 3.1 Scene register (the show's default)

- Body motion drawn **mostly at 12 new drawings/sec (twos)**.
- **Calm passages** may centre on **8 new drawings/sec (threes)** —
  the draw-on beats are the worked example: each draw-on stage held
  ~12f (D-01–D-04 in CUT 000A; QD/OD/MD-01–04 in CUT 000B, 12f each
  on threes) for a slow, calm scene introduction.
- **Action accents and impacts** run at **24 new drawings/sec
  (ones)**, in short bursts — impact passages at full rate for **at
  most ~4–8 frames**.
- **Mouth shapes change at 12 changes/sec**, in the 3-shape system
  (closed / half / open), fitted *after* the voice recording, per
  the afureko order (voice first, flaps fitted to it). Dream Girl's
  voice takes are VOX-DIARY (owed); mouth swaps land on the puppet's
  CHAR column keyed to the voice, never the reverse.
- Action grammar: an anticipation hold → clean solid tweened action
  (twos, or ones for impacts ≤ 8f) → settle. The hold after the hit
  is part of the move's read — e.g. Montray's impact squash M-11
  held 6f, the Quezada full-point hero Q-08 held 12f, the Ozzie wild
  laugh peak O-06 held 12f, the Montray handplant M-07 held 12f.

### 3.2 Ending-credits / chibi register (the owner's exception)

- Ending-credits and chibi devices are **led by 8 new drawings/sec**
  — walk cycles at 8 drawings/sec with accents at 12 drawings/sec
  where the chart calls for them.
- This is a **credits exception**, not the show's scene default, and
  it must never be quoted as one. Dream Girl has no credits sequence
  built yet; the register is defined now so the first credits build
  charts against it instead of inventing a rate.

### 3.3 What no register permits

- A whole scene or cut at one unmodulated rate with no chart reason
  (§4, §8).
- Whole-sprite transforms (bob/tilt/zoom of a still) presented as
  animation at any rate — the movement gate already forbids this: no
  4–5 second holds of one drawing, every drawing a different
  pose/position.
- Interpolation-generated in-betweens on character cel layers (§0:
  the interpolation ban) — and no interpolation signature anywhere
  (§11).

## 4. Framerate modulation is a chart choice, never an accident

TV timing works because the rate **changes on purpose**: calm passages
at 8 drawings/sec, standard motion at 12 drawings/sec, a burst at 24
drawings/sec for the hit, a composed hold for the read. The *contrast*
is what the eye reads as life and weight. Dream Girl's own proof is
already on the charts: CUT 000A modulates lift (twos) → S-04 hold
(12f) → sparkle FX (ones) → swirl (twos) → draw-on (threes) → hero
hold (24f) → burst (ones) → sketch-out (threes); CUT 000B modulates
draw-on (threes) → arm rise (twos) → hero hold (12f) → shimmer
(threes) → laugh peak (12f hold) → speed-line burst (ones).

Rules:

1. Every cycle and every shot carries a written timing chart (§6)
   that states its rate changes. A rate that never changes because
   nobody chose anything is a defect, not a style.
2. A checker (§11), when it exists, flags both below-bar signatures
   from §0: **interpolation profile** (almost every span is 1 frame
   long and almost no frame pairs are near-identical — continuous
   morph, no drawn holds) and **uniform unmodulated rate**
   (scene-length material whose modal hold length covers ≥95% of
   spans with zero 1-frame accents). Flags are diagnostics for a
   reviewer; grading a clip remains the owner's call.
3. Short cycle loops (under ~4 seconds) are exempt from the
   uniform-rate flag by construction — a walk cycle *is* one rate;
   uniformity is judged at scene/instance scale, where the chart had
   room to modulate.

## 5. Holds — composed, moving, and capped

Holds are grammar, not defects. What separates a hold from dead air
is that the hold is **composed and charted**:

1. A hold is a held *drawing with moving parts*: breath, a blink
   (every 3–5 seconds), weight shift, hair/cloth settle, camera or
   light still travelling. A whole-frame freeze while the scene
   claims life is not a hold; it is §8 dead air. Dream Girl's legal
   holds are already written this way on the timesheets: M-05's air
   hold is "pose hold + hair/board moving — legal hold"; Q-08's point
   hold carries micro-breath; the S-04 no-hands spread is the BG
   plate moment.
2. **Hold cap (house rule):** in scene-register work, any single
   drawing held longer than **24 frames (1 second)** while the shot
   claims action or dialogue must be a **written dramatic choice on
   the chart** (named as a composed dramatic hold, with its moving
   parts listed). Uncharted long holds are defects by default. The
   movement gate (no 4–5 s holds) is the owner's stricter ceiling
   above this cap — the chart must satisfy both.
3. Bank material (reused lavish sequences) is charted as bank
   (`BANK:<id>` notation in the chart format), never smuggled in as
   new drawings and never counted toward a scene's new-drawing
   volume.

## 6. Exposure / timing charts — required, per cycle and per shot

1. No cycle is built and no shot is produced without its timing
   chart, in the house format (`TIMING-SYSTEM.md`: one chart = one
   scene; rows are frames at the 24 fps master; audio column first).
2. A chart states, per cut: frame range, register (§3), the rate
   segments in the units of §1, holds with their moving parts (§5),
   bank references, camera moves, selective-colour type, transition
   choice, and the beat-map reference (§7) where music runs under the
   cut.
3. The one filled example of record is
   `episodes/ep01/timing/XSHEET-EP01-INTRO.md` (CUT 000A + CUT 000B).
   Every other scene of EP01 and every later episode currently has
   **no filled chart** — that is an open obligation (§13), not a
   detail.

## 7. Beat-grid sync — music is measured, not asserted

1. Every scored piece used under animation gets a **beat map** filed
   beside its chart: tempo, beat frame numbers at the 24 fps master,
   and the accent beats the animation must hit.
2. Contact frames and accent frames are **measured against the beat
   map** (frame offsets recorded on the chart), not aligned by ear in
   assembly.
3. **Honest state:** no beat map file exists yet for any Dream Girl
   piece, and no audio bed exists yet at all. The rule is wired; the
   first beat map is still owed (§13). Until beds exist, the AUDIO
   column carries VOX-DIARY caption ranges and SFX cues (e.g. the
   Montray "SKRRRT —" at CUT 000B f217–264), marked OWED where the
   take does not exist yet — never a guessed time.

## 8. Pacing — attention is a production criterion

**The bar (sourced TV-anime reference):** a TV-anime episode runs
**300+ cuts and 4,000–5,000 drawings** for roughly 21 minutes
(1,260 s) of story content. That is a **cut every ~4 seconds** on
average. Dream Girl's own konte accounting is the same shape at intro
scale: CUT 000A §7 needs 176 drawings, CUT 000B §7 needs 220.

Rules:

1. **Cut-rhythm planning happens on the chart** (§6): each episode's
   chart set carries a per-minute cut-density target derived from the
   ~4-seconds-per-cut average, adjusted per scene register in writing.
   Rhythm is designed at board stage, never improvised in assembly.
2. **Hold caps** are §5's: past the cap, a hold is a charted dramatic
   choice or it is a defect.
3. **Change density:** within any rolling few seconds of scene
   footage, something *authored* must change — a drawing, the
   camera, the light, or the cut itself. A window that approaches
   zero changes is dead air, and dead air is a defect.
4. **Hook rule:** the opening seconds of an episode — and of any scene
   that follows a cut to black or a location change — must contain
   movement or onset (a character already in motion, a camera
   travelling, an action beginning), **not a held plate**. The first
   impression is charted like everything else. CUT 000A opens on it:
   fingers already resting on the diary, the cover already lifting.

## 9. The sourced numbers that bind us

| Number | Value | Source / grade |
|---|---|---|
| Master timeline | 24 frames/sec (one timesheet row per frame) | Dream Girl FPS doc + TIMESHEET-000A (owner order 22:11 CT) |
| Scene default | Body mostly at 12 drawings/sec; calm passages at 8/sec; 24/sec reserved for fast action | TV-anime practice; Dream Girl FPS doc |
| Cuts per episode | **300+** | TV-anime production reference (OLM producer, 2019) |
| Drawings per episode | **4,000–5,000** (TV anime); general modern TV anime 3,000–4,000, ~300 backgrounds | Same reference; Dream Girl konte §7: 000A 176 + 000B 220 |
| Mouth system | 3 shapes (closed/half/open), changes at 12/sec, fitted after voice (afureko) | TV-anime practice; `timing_rules.json` |
| Impact bursts | 24 drawings/sec for at most ~4–8 frames | TV-anime practice; `timing_rules.json` |
| Walk | 12 frames per step; 24-frame cycle, 12 drawings on twos | TIMESHEET-000A (owner order 22:11 CT) |
| Head turn | 10–16 frames (slow: 24) | TIMESHEET-000A (owner order 22:11 CT) |
| Blink | 4–12 frames | TIMESHEET-000A (owner order 22:11 CT) |
| Quick reach | 6–10 frames | TIMESHEET-000A (owner order 22:11 CT) |
| ⚠️ Fixed percentage split of ones/twos/threes across an episode | **DO NOT QUOTE** — commonly repeated, poorly sourced; no timesheet census exists | Research flag, carried over |

Volume context, stated plainly: the intro's 83 + 70 usable drawings
against its 176 + 220 konte targets is the gap §2 exists to close.
The drawing counts bind us as *shape*, not as a quota to fake — a
Dream Girl cut earns its density from charted modulation, bank, and
composed holds, the same economy the standard describes. Do NOT claim
a cut hits its target until the chart + the count prove it.

## 10. Beyond the bar — what exceeding looks like for us

Meeting §3–§8 is the floor. Exceeding it, for this production:

1. **Timing contrast designed per scene**, not per template: each
   scene's chart names its contrast (where it breathes at 8
   drawings/sec, where it snaps to 24 drawings/sec), and the
   contrast is a storytelling choice a reviewer can point at — e.g.
   CUT 000A's draw-on threes against its sparkle ones; CUT 000B's
   shimmer threes against its speed-line ones.
2. **Personality in the timing**: per-character timing dials (a
   character's walk tempo, blink rhythm, anticipation length) are
   chart data, so the cast doesn't share one metronome — Quezada's
   slow point, Ozzie's laugh peak, Montray's squash-and-release are
   three different timing personalities on one sheet.
3. **Music-synced accents as set pieces**: hits, bells, and cuts
   landed on measured beat frames (§7) at the moments the episode is
   built around — owed with the first beat map.
4. **Proof before production**: no scene template scales to an
   episode until one gated proof scene passes the owner's eye — the
   standard's numbers never promote a clip by themselves.

## 11. The checker — timing profile + pacing, measured

**Tool:** NONE EXISTS YET for Dream Girl. This section specifies what
the checker must measure when it is built; it does not claim one
exists. The discipline is specified now so the first checker is built
to it, not invented later.

**Headline output, per clip:** the clip's **measured effective new
drawings per second** (distinct authored drawings/sec, derived from
the span structure below — not raw frame-diff noise), with its class
printed plainly:

- **at or below ~3 new drawings/sec → FAILED class**;
- **interpolation signature → FAILED class** (its per-frame changes
  are interpolation noise, not authored drawings, however high the
  raw change count runs);
- **below the declared register's floor → BELOW BAR** (floors:
  scene 12/sec, credits 8/sec, per §1).

**What it must measure** (all consecutive frame pairs, native
resolution, grayscale; a pair counts as a *change* at a fixed
threshold; every rate printed in **new drawings per second**):

- hold-length distribution and span list (a span = one drawing's run
  of frames);
- **effective new drawings per second** (spans ÷ duration) — the
  headline above;
- longest hold, and longest *internal* hold (touching neither edge —
  the mid-action freeze detector);
- accent candidates (isolated 1-frame spans) — meaningful only in
  held material; in continuously changing footage the count saturates
  and says nothing;
- sub-threshold drift pairs (motion under the change threshold);
- **below-bar flags** (§4): interpolation profile, uniform
  unmodulated rate;
- **pacing** (§8): longest near-static run (frames and seconds, and
  where it starts), change events per 10 seconds, and the minimum
  change events in any rolling 10-second window.

**Measured runs (Dream Girl's own, 2026-11-11/12):**

| Clip (register) | Duration | **HEADLINE: new drawings/sec** | Class |
|---|---|---|---|
| CUT 000A v5 (scene) | 12.00 s | **6.92 /sec** (83 unique) | **BELOW BAR — under the 12/sec scene floor** |
| CUT 000B assembly (scene) | 13.33 s | **≈5.25 /sec** (70 usable) | **BELOW BAR — under the 12/sec scene floor** |

**Checker limits (stated, not hidden):** it measures the whole clip,
not per-character or per-layer timing; it does not detect smear/tween
devices or verify the chart format's tween-bracket gate
(TIMING-SYSTEM.md §2.3); accent candidates saturate in unheld
footage; and it never passes or fails a clip — it reports, reviewers
and the owner grade.

## 12. Pull-ins — what was taken, what was not, and why

Adapted from the Diamond programme's pull-in record; Dream Girl's
host differs, so the tool list differs.

**Taken (format, bar, and gate discipline only):**

- The timing bar itself (§1–§8): 24 fps master, dps floors 8/12/24,
  the below-bar defect classes, the hold cap, the beat-map rule, the
  pacing rules.
- The chart discipline (§6): one chart per scene, frame ranges from
  the board/frame map, rate segments, holds with moving parts, BANK
  lines, camera moves, audio column first.
- The measurement discipline (§11): effective dps from span
  structure, longest near-static run, changes per 10 s.

**Not pulled (host differs):**

- **Tahoma2D / OpenToonz** as the puppet home. Dream Girl's host is
  douga + Blender/Grease Pencil puppet rigs. No `.tnz` scene wiring,
  no `tcomposer` render step, no Rhubarb viseme route is copied —
  TIMING-SYSTEM.md §2.4 states Dream Girl's wiring instead.
- Any Mochiichao checker code. The §11 checker is specified, not
  copied; Dream Girl's checker is built to this spec when the lane
  exists.

**Rejected for character cel layers (standing Dream Girl law, matches
the Diamond finding):**

- **RIFE / FILM / any frame interpolation** — natural-video
  interpolators fail on exactly this material (flat, textureless cel
  colour and large non-linear motion) and manufacture the §0
  interpolation signature. BANNED on cel layers. Existing Dream Girl
  interpolation material, if any, stays scoped to non-cel uses.
- **Generative interpolation / ToonCrafter-class tools** — same
  failure class, plus likeness-drift risk this production has already
  burned itself on. Not pulled.

## 13. Honest remainder — specced here, not yet wired

Named plainly:

1. **No beat map exists yet** for any scored piece (§7's rule is
   wired; its first artefact is owed, starting with the EP01 intro
   bed — which itself does not exist yet).
2. **Only one filled timing chart exists** in the repo (EP01 intro,
   CUT 000A + CUT 000B). §6 makes charts mandatory; producing the
   rest is production work this standard specifies but does not do.
3. **No timing checker exists yet** (§11 is a specification, not a
   tool). The measured dps figures in §2/§11 are hand-counted from
   the frame maps and timesheets, not checker output.
4. **Both intro cuts are BELOW BAR** (§2 — 000A 6.92 dps, 000B
   ≈5.25 dps against the 12 dps floor). Fixing the builds is the
   douga lanes' work; this standard does not touch cut files, and
   the owner's eye verdict on each assembly is still the decision
   that unlocks the next cut.
5. The flags and pacing numbers are **diagnostics**. Nothing in this
   standard promotes a clip; the grading law stands — the owner
   decides.

## DRAWING-RATE LAW (owner, Dec 14 2026, 2:02 PM CT) — supersedes every "12 dps floor/bar"

Owner's words (verbatim): "Aren't we supposed to be reaching 24 to 48 drawings per second, not just 12 on most scenes? Some scenes are okay at 12 FPS based on study, but for what we're aiming towards animation wise, Metalocalypse, anime, stuff like Uzumaki and other animes, Yu Yu Hakusho and stuff like that, JoJo's Bizarre Adventure, like they're way more than 12 drawings per second, and only a certain percentage or certain scenes of the show would be hitting 12 drawings per second. Most of them would be hitting higher than that. And document that in a repo in the making of the show, the agents, MD, and everything, because you keep getting lazy."

- **Target: on ones.** Most scenes get a new real drawing on every frame: 24 unique drawings a second at 24 fps playback, 48 at 48 fps playback (the Nov 10 standard in `docs/ANIME-PRODUCTION-STANDARDS.md`).
- **12 a second only where the study supports it** (a hold, a quiet beat, a slow drift) and only for a minority of scenes. Each such cut writes its reason in its `drawings.json` (`target_reason`). 12 is never a default, a bar to aim at, or a reason to call a cut finished.
- **Real drawings only** (REAL DRAWINGS + LIKENESS LAW): crops, slides, zooms, rigid pieces moving alone and interpolation never count.
- **Measured, not claimed.** Every cut gets a `drawings.json`; `tools/drawings/gate.py` counts real drawing changes per second (camera moves and rigid slides removed) and writes `evidence/drawing-rate.txt`. A cut below its target stays "in production" and is never reported as finished or delivered; a cut marked "deliverable" below target fails the gate. Reports give the real count and how many drawings are missing.
- Older text in this repo that names 12 dps as the scene floor or bar (TIMING-STANDARD, timing_rules.json, timing_check.py, PRODUCTION-LINE-V4, QC docs) is superseded by this law; those files keep their history and point here.
