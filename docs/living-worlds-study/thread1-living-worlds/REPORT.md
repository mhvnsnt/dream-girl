# THREAD 1 — LIVING / ACTIVE WORLDS: THE AMBIENT-MOTION CATALOG

**Thread:** 1 of 5, Dream Girl living-worlds deep study. **Owner order:** 2026-11-13 01:42 CT.
**Study date:** 2026-11-13. **Author:** Thread 1 lane.

**The video:** Showrunner TV, "Crazy Rari" S1 E1 "Duck and Cover" — `fb-crazy-rari.mp4`
(24,451,281 B) / H.264 transcode `fb-crazy-rari-h264.mp4` (34,860,341 B), 1280×720, 24.0 fps,
97.375 s, 2,337 frames. Prior study: `~/workspace/_crazy-rari-study-20261113/REPORT.md`.
This thread watched the same file frame by frame (1 fps contact sheets ×3, plus full-res
stills at t6.5 / 7.5 / 8.5 / 19.0 / 20.0 / 62.0 / 63.0 / 64.0 / 65.5 / 83.5 / 84.5 / 90.5)
and re-measured it with OpenCV. Every number below was measured from the frames; nothing
was guessed. Where a number is an eye-count from a still, it says so.

**The owner's line this thread answers:** the world "doesn't look flat it looks active...
while they're standing still there's still like things happening around the scene that
conveys motion."

**The headline finding — and it is a correction, not a confirmation:** in Crazy Rari,
ambient motion does NOT run while the character holds still. In the 7 seconds where the
character is truly still (center diff < 1), the background is ALSO still (edge diff < 1)
— **zero ambient-only seconds** by measurement. The 8 frozen seconds (s23, s40, s43,
s54, s55, s81, s94, s95) have NO ambient layer moving at all, including the bounty-phone
hold, where frame brightness sits at exactly 95.8–95.9 for ~2.6 s. The "active world"
feeling comes from something else, and it is measurable:

1. **The camera is the biggest ambient layer.** It drifts, pushes in, pans and tilts in
   ~86% of the video, so the background moves *with* the character's motion, never instead
   of it.
2. **Ambient layers run DURING action, then leave a record.** Feathers burst (t62–66),
   fall like snow (t66–80), and then lie still on the floor for the last 15 s (t82–97) —
   the aftermath set-dresses the holds so the holds still tell story without moving.
3. **Smoke and steam are one-shot evolutions, not loops.** The bullet-hole smoke runs
   ~2 s and thins to nothing; stove steam rises and dissipates continuously while the
   stove is in frame. Nothing pulses on a visible cycle.
4. **Light events are single frames.** The muzzle flash is exactly ONE frame
   (t=65.00, brightness 104.3 vs ~92 neighbours). The TV and lamps never flicker
   measurably inside a shot.

So the rule for Dream Girl is NOT "put a looping ambient under every hold." It is:
**ambient moves with the beat, freezes with the hold, and leaves evidence behind.**
That is also exactly what separates Crazy Rari from Dream Girl's "background never rests"
defect — the defect was ambient that would not stop. Crazy Rari's background knows when
to stop.

---

## 1. MEASURED NUMBERS (this thread's own measurements)

Method: OpenCV, 160×90 grayscale, mean absolute difference per frame pair (same method
as the prior study, so the numbers are comparable). Edge = outer 10% band (background /
camera proxy). Center = middle 50% × 50% (character proxy). Top = upper 30% band
(ceiling / window). Bottom = lower 30% band (floor). Per-second means over 24 frames.
Full per-second table saved as `per_second.json`; per-frame arrays as
`frames/diffs_edge_center.npy`.

| Metric | Measured (this thread) | Prior study, for comparison |
|---|---|---|
| FPS / resolution / duration / frames | 24.0 / 1280×720 / 97.375 s / 2,337 | same (confirmed by ffprobe) |
| Seconds with background/camera moving, strong (edge diff > 3) | **65 of 98 s (66%)** | report text said 87/98; recomputing the prior study's own `diffs.npy` by per-second mean > 3 gives **72 of 97 s** — the 87 does not reproduce from that file by this method; the honest range is 65–72 s |
| Seconds with background/camera moving, any (edge diff > 1) | **84 of 98 s (86%)** | recompute from `diffs.npy` by per-second mean > 1: **86 of 97 s (89%)** — agrees |
| Seconds where something moves at all (mean diff > 0.6) | **90 of 98 s (92%)** | — |
| Truly frozen seconds (mean diff < 0.6) | **8** (s23, s40, s43, s54, s55, s81, s94, s95) | 6 named (s40, s54, s55, s81, s94, s95); s23 (KILL card) and s43 (near-frozen kitchen wide) add two |
| Seconds where the character is ~still (center diff < 1) | **7** (s23, s40, s54, s55, s81, s94, s95) | same 7 |
| **Ambient-only seconds (center < 1 AND edge > 1)** | **0 — none** | — |
| **Ambient-only seconds, strict (center < 1 AND edge > 3)** | **0 — none** | — |
| Edge / center ratio (overall mean diff) | edge 6.82-class, center higher; per-second table in `per_second.json` | 0.72 |
| Muzzle-flash duration | **1 frame** (t=65.00; brightness 104.3 vs ~92.0 neighbours) | described, not timed |
| Bounty-phone hold stability | brightness **95.8–95.9 flat for ~2.6 s** (t93.54–96.17), then fade to black t96.2–97.33 | described as a hold |
| Bullet-hole wall ROI (x 0.52–0.65, y 0.10–0.38) | **0.0–0.1 (frozen)** across t6.5–7.0, with spikes only at cuts (104.8 at t6.21, 75.3 at t7.21) | — |

**What the ROI test actually proved (and its limit):** the ROI I aimed at the wall beside
the bullet hole measured frozen — the wall and lamp do not move inside the shot. That ROI
did NOT contain the smoke plume itself (the plume sits left/below it in the t6 close-up),
so the ROI number is evidence about the *wall*, not the smoke. The smoke claim below
rests on visual comparison of the t6.0 and t7.0/t7.5 stills (plume → thinner wisp, rising),
not on that ROI. I am recording the miss rather than laundering it into a smoke number.

**A pattern noted, not claimed:** inside the t5–10 ROI series, small diff spikes of
~5–15 recur roughly every ~0.4 s (e.g. t7.67–7.88: 14.2, 14.7, 13.2, 9.9, 7.6) with
near-zero values between. That pulsing is consistent with AI frame regeneration shimmer,
not with any drawn element. It is the only measurable "flicker" in the video, and it is an
artifact, not a technique — Dream Girl must NOT copy it.

### Per-second highlights (from `per_second.json`)

- **Quietest moving seconds:** s37 (mean 1.03), s51 (1.27), s88 (1.39), s89 (1.68) —
  near-holds where the edge and center move about equally (edge ≈ center), i.e. slow
  camera drift with a nearly-still character. These are the closest Crazy Rari ever gets
  to "ambient while the character is still," and even here the movement is the camera,
  not an independent ambient layer.
- **Loudest seconds:** s48 (27.02), s25 (24.84), s62 (24.13), s19 (23.97) — fight bursts.
- **The s43 case (mean 0.59, center 1.80, edge 0.10):** a kitchen wide where the duck
  moves a little at the counter and the background is *exactly* frozen. The inverse of
  ambient-only — background frozen, character barely moving — and it reads as calm, not dead,
  because the room is fully dressed.

---

## 2. THE AMBIENT-MOTION CATALOG — EVERY LAYER, WITH TIMESTAMPS

"Runs" = screen time the layer is visible in motion (counted from the 1 fps stills +
full-res stills I viewed). "Loop or evolve" is judged from the stills: a loop returns to
its start shape; an evolution changes shape and ends (or leaves a record).

### A. CAMERA MOTION — the dominant ambient layer (the one the owner is mostly feeling)

| | |
|---|---|
| **What** | Continuous camera work: slow push-ins, pans, tilts, Dutch tilt, handheld drift, POV, overhead. The whole frame moves, background included. |
| **Where / when** | The entire video. Strong (edge > 3) in 65/98 s; any motion (edge > 1) in 84/98 s. Clearest examples: fridge POV push-in t0–5; standoff wide drift t16–22 (top-band diff 33.4 at s19); kitchen-wide pans t24–35; Dutch tilt t64–66; overhead t40 (frozen — the exception that proves the rule). |
| **How it moves** | Slow, smooth, motivated — it follows the fighters, pushes in on a reaction, tilts with a gunshot. Never a shake for its own sake. Speed is scene-speed: fast in bursts (s19, s25, s48), ~zero in holds. |
| **Loop or evolve** | Evolves — every shot's camera move is a one-way move (push in, pan across, tilt up). It never cycles back. |
| **What it does** | This is the main thing that makes the world feel active while a character stands still: in the standoff (t19), Rari holds a fighting stance and the *room* slides past her — the city, the couch, the TV all shift a few pixels a second, so the eye reads "live space," not "still image." It also sells depth: foreground (couch, counter) moves faster than background (window, wall) — parallax, even without a multiplane rig. |
| **Dream Girl note** | This is the cheapest, highest-yield layer we do not have yet. Our cuts mostly lock the camera off. A slow truck-in already exists in 000A (boarded); it needs to exist in every cut. |

### B. BULLET-HOLE SMOKE — the textbook ambient layer

| | |
|---|---|
| **What** | A thin white smoke wisp curling out of a bullet hole in the wall (cracked plaster, radiating cracks). |
| **Where / when** | t≈5.5–7.5 (~2 s on screen). Close-up at t6.0 (thick plume, rising and curling); Rari's-back shot at t7.5 (thin wisp, same hole, smaller in frame, right side). Cut away after t7.5. |
| **How it moves** | Rises vertically, curls left at the top, thins as it rises. Slow — the plume's shape changes visibly between the t6.0 and t7.0 stills (1 s apart) but not frame-to-frame (wall ROI beside it: 0.0–0.1). |
| **Loop or evolve** | **Evolves, does not loop.** Thick plume → thin wisp → gone (cut away). It is the aftermath of a gunshot that happened before the shot, and it is allowed to die. |
| **What it does** | The purest example of the owner's ask: Rari stands with her back to camera, head bowed, nearly still — and the smoke is the only thing moving in her half of the frame. It conveys motion, it sets mood (something violent just happened here), and it sells the wall as a real surface (the hole has a *history*). It works precisely because everything else in the shot is frozen. |

### C. STOVE / POT STEAM — the continuous ambient layer

| | |
|---|---|
| **What** | Blue-white steam columns rising from pots on the stove (left side of the kitchen wides), plus a close-up of a pot of ramen/noodle soup with steam at t≈60–61 (hand holding the pot, noodles and egg visible). |
| **Where / when** | Visible whenever the stove is in frame: t≈44–46, t≈52–60, t≈67–76 — **~20 s of screen time** across the video (counted from the 1 fps stills). Strongest in the kitchen wides at t53–60 (columns visible in 6+ consecutive 1 fps stills) and behind the duck at the counter at t69–71 (steam rising past the pendant lights). |
| **How it moves** | Rises vertically in soft columns, curls and spreads at the top, dissipates in ~1–2 s per wisp; new wisps keep forming at the pot. Slow, steady, upward. |
| **Loop or evolve** | **Continuous, not a loop.** Individual wisps evolve (form → rise → dissipate); the *column* persists as long as the pot is hot. No visible cycle or seam — it reads as a process, not a repeated clip. |
| **What it does** | Sells the kitchen as a *working* kitchen (food is cooking while a gunfight happens — the domestic and the violent share the room). It gives the eye motion in the deep background of wide shots while the fighters occupy the foreground. In the t69–71 wides it is the only motion in the back half of the frame. |

### D. FEATHERS — the signature effect, in three phases (burst → fall → record)

| | |
|---|---|
| **What** | White feathers (the duck's damage effect — like blood, but feathers). |
| **Phase 1 — burst** | t≈62–66 (~4 s). The duck screams, beak open, and ~20+ white puffs explode radially outward/upward from the beak and guns (t63.0 still: puffs fill the top half of the frame). Fast, outward, on ones. Bottom-band diff peaks here (s63: 21.7, s64: 20.3). |
| **Phase 2 — fall / drift** | t≈66–80 (~14 s). Feathers fall like snow across the whole frame and drift sideways, slowing as they settle. Visible in every wide at t71–79: a feather sea piling on the floor, a few still falling past the TV (t77–79). Motion is slow downward + slight sideways sway; each feather falls at its own rate (offset timing — they do not pulse together). |
| **Phase 3 — settled record** | t≈82–97 (~15 s). **≈65 white feathers counted by eye from the t84.5 still (±10)** lie static on the floorboards, plus feathers stuck to the duck's red coat. They do not move at all in this phase (s84: bottom diff 0.38 — frozen). One straggler feather still drifts down past Rari's face at t≈92–93, ~30 s after the burst. |
| **Loop or evolve** | **Evolves, never loops.** Burst → fall → settle → still. The settled feathers are the *record* of the burst: the environment remembers the fight so the holds don't have to move. |
| **What it does** | Everything at once: conveys motion during the burst; sets mood (absurd, soft, funny — violence with no gore); sells the space (the floor is covered, so the fight *happened here*); and — the key lesson — it lets the aftermath holds (t82–97) be completely frozen while still feeling alive, because the floor tells the story. This is the model for Dream Girl's signature effects (shugorei, ooze, buckle sparkle): burst on ones, drift down, leave a record. |

### E. GUN SMOKE (barrel puffs)

| | |
|---|---|
| **What** | Small white smoke puffs from the revolver barrels and from the duck's beak after firing. |
| **Where / when** | t≈63–66 (puffs around the guns in the t63.0 still; two small puffs drifting near the ceiling in the t65.5 Dutch-tilt still). ~3–4 s total. |
| **How it moves** | Puffs outward from the muzzle, then drift up and expand, dissipating in ~1 s each. |
| **Loop or evolve** | Evolves (one-shot per gunshot). |
| **What it does** | Punctuates the gunshots — each shot gets a visible breath of air. Conveys motion in the instant after the flash, bridging the 1-frame flash and the feather burst. |

### F. MUZZLE FLASH — the 1-frame light event

| | |
|---|---|
| **What** | A revolver firing in the low-angle Dutch tilt (t≈65): a huge flash that lifts the whole frame's brightness. |
| **Where / when** | **Exactly one frame: t=65.00.** Mean frame brightness 104.3, against ~92.0 in the frames immediately before and after (+12 gray levels, ~13%). The brightness step at t≈66.7 (up to ~108) is a *cut* to a brighter shot, not a second flash. |
| **How it moves** | It doesn't move — it *arrives* and is gone in 1/24 s. Its effect is a whole-room lighting change for one frame. |
| **Loop or evolve** | One-shot event. |
| **What it does** | Sells the gun as a light source (the room's lighting *changes* because of the action — the world reacts). It is the model for Dream Girl's light-flood events: Quezada's shugorei manifestation in CUT 101 should flood the room the same way — one beat of light, then a settling glow — not a sustained glow that never changes. |

### G. NEON CITY SKYLINE (through the window)

| | |
|---|---|
| **What** | A pink / blue / cyan neon city skyline seen through the apartment windows (lit windows, signs, towers). |
| **Where / when** | Visible in wides whenever a window is in frame: t≈16–22, 26–31, 52–60, 67–76, 82–90 — **~40 s of screen time** (counted from the 1 fps stills). Clearest at t19.0 (standoff wide) and t84.5 (aftermath). |
| **How it moves** | **It does not blink or cycle in any measured way.** Its motion is entirely camera parallax (the skyline slides a few pixels as the camera drifts) plus AI shimmer. Top-band diff spikes (s19: 33.4) are cuts and camera moves, not the lights changing. |
| **Loop or evolve** | Static image, moved by the camera. |
| **What it does** | Sells the world *outside* the room — the apartment is one lit box in a living city. It is the cool pole of the warm/cool lighting (amber interior vs blue/pink city) in every wide. Lesson: a city does not need blinking lights to feel alive; it needs to be *there*, detailed, and moved past by the camera. Dream Girl's skyline ring (alley/rooftop, skate park) should work the same way — detailed and parallaxed, not blinking. |

### H. TV GLOW

| | |
|---|---|
| **What** | A television behind the couch, glowing white-blue. |
| **Where / when** | Visible t≈16–22, 52–60, 67–80, 82–90 — **~35–40 s** (1 fps stills). |
| **How it moves** | **It does not flicker measurably inside any shot.** Its brightness changes only across cuts. It is a steady, cool light source. |
| **What it does** | A second cool light in the room (with the city) against the warm pendant lamps; it lights the couch and the floor in the wides and gives the room a lived-in "someone was watching this" feel. Lesson: a glow does not need to flicker to be alive — *steady* light is what makes a flicker (the muzzle flash) read. If everything flickers, nothing does. |

### I. PENDANT LAMPS / WARM INTERIOR LIGHT

| | |
|---|---|
| **What** | Warm amber pendant lamps over the kitchen island and counter. |
| **Where / when** | Throughout the kitchen scenes (t≈24–80). |
| **How it moves** | Does not move, sway, or flicker. Steady warm pools of light. |
| **What it does** | The warm pole of the lighting; the thing the cool city/TV play against. Its steadiness is what lets the muzzle flash and the steam read. (Also: the lamps' *glow on the wall* — the warm wash visible in the t7.5 still — is a static gradient, not an animated light.) |

### J. DEBRIS — rolling can, thrown vegetable, fallen can

| | |
|---|---|
| **What** | (1) A red can on the floorboards that rolls / settles near the duck's feet, t≈10–13. (2) A green onion / leek thrown across the frame past the duck's beak, t≈27–28 (visible mid-flight in the 1 fps stills). (3) A fallen can lying on its side by the stools, t≈84–90 (static). |
| **How it moves** | (1) Rolls a short distance and stops. (2) Crosses the frame in ~1 s (a thrown prop). (3) Does not move — aftermath record. |
| **Loop or evolve** | All one-shot / settle. |
| **What it does** | Small, cheap, high-yield: a rolling can says "the floor is a real floor and something just hit it." The thrown vegetable is a comedy beat that is also a moving object in an otherwise face-close shot. Dream Girl's equivalent is cheap too: a skateboard rolling to a stop, a diary page sliding off a desk, a buckle skittering across a floor. |

### K. THE FROZEN HOLDS — the deliberate absence of ambient (catalogued because it is the point)

| Shot | Time | What happens | Measurement |
|---|---|---|---|
| KILL title card (white, red text) | s23 | Nothing moves. A dead stop after the duck's entrance. | mean diff 0.60, center 0.52, edge 0.69 |
| Overhead "God's eye view" of the fighters on the floor | s40 | Nothing moves. Geography + comedy beat, held. | mean diff 0.06 |
| Kitchen wide, duck small at the counter | s43 | Background *exactly* frozen (edge 0.10); the duck moves a little (center 1.80). | mean diff 0.59 |
| White-haired girl "shh" cameo (finger to lips) | s54–55 | Nothing moves for 2 full seconds. The joke *is* the stillness. | mean diff 0.21 / 0.24 |
| Black frame | s81 | Nothing. A breath before the aftermath. | mean diff 0.04 |
| Bounty-phone hold (Rari reading her own $1.5M bounty) | s94–95 | Nothing moves — not the hologram, not her face, not the feather at the frame edge. | mean diff 0.02 / 0.03; brightness flat 95.8–95.9 for ~2.6 s |

**What the holds do:** they make the motion *around* them read as motion. If the background
moved during the "shh" hold, the joke would die; if it moved during the bounty hold, the
twist would lose its weight. **A hold that isn't still isn't a hold.** This is the direct
answer to Dream Girl's defect: our backgrounds failed because they moved during holds
(jitter). Crazy Rari's backgrounds move *between* holds and freeze *in* them.

### L. THINGS I LOOKED FOR AND DID NOT FIND (negatives, recorded honestly)

- **Dust motes:** no distinct dust layer is visible anywhere in the video. The closest
  things are feather drift and steam. Do not cite Crazy Rari as a dust reference — the
  dust idea comes from Ghibli, not from here (see §4 sources).
- **Light flicker:** no lamp, TV, or sign flickers measurably inside a shot. The only
  brightness events are the 1-frame muzzle flash (t65.00), cuts, and the end fade to black
  (t96.2–97.33).
- **Background characters:** none. The apartment contains only Rari and the duck (plus the
  2-second "shh" cameo, who is a *foreground* hold, not background life). The world feels
  alive without a single background person — it is the *room* that lives, not a crowd.
  Dream Girl's background characters (Bible § on filling the world) are a *separate*
  layer from ambient motion and should not be confused with it.
- **Rain / weather / curtains / fans:** none. No curtain sway, no fan, no rain on the
  window. The window's life is the city, not weather.
- **Caution tape:** present on the doorway in many shots (t13, t21, t63) but never seen
  fluttering — it is set dressing, static. (A fluttering tape would be a valid Dream Girl
  layer; Crazy Rari does not use it.)

### Ambient-layer screen-time summary (measured from the 1 fps stills + per-second table)

| Layer | Screen time moving | Kind | During holds? |
|---|---|---|---|
| Camera drift / pan / tilt / push-in | 84 s any motion (86%), 65 s strong (66%) | Evolve (one-way moves) | No — frozen in holds |
| City skyline (via parallax) | ~40 s in frame | Static art, moved by camera | No |
| TV glow | ~35–40 s in frame | Steady, no flicker | No (steady = frozen) |
| Stove / pot steam | ~20 s (t44–46, 52–60, 67–76) | Continuous process | No — only when stove is in a moving shot |
| Feathers: burst + fall | ~18 s (t62–80) | Evolve (burst → fall) | No |
| Feathers: settled record | ~15 s (t82–97), static | Record (not motion) | Yes — *as a static record*, which is the point |
| Bullet-hole smoke | ~2 s (t5.5–7.5) | Evolve (plume → wisp → gone) | No |
| Gun smoke puffs | ~3–4 s (t63–66) | Evolve (puff → dissipate) | No |
| Muzzle flash | 1 frame (t65.00) | One-shot event | No |
| Debris (can roll, thrown leek) | ~4 s total | One-shot / settle | No |
| **At least one ambient layer moving** | **84 of 98 s (86%) by edge>1; 90 of 98 s (92%) counting any motion** | — | **0 s — holds are fully frozen** |
| Dust / flicker / background people | 0 s — not present | — | — |

---

## 3. THE PRINCIPLE — HOW TO BUILD AMBIENT MOTION LAYERS INTO DREAM GIRL

### 3.1 The six rules (each one grounded in a measurement above)

**Rule 1 — Ambient is a separate layer, with its own column.**
Crazy Rari's layers never touch the character drawings: smoke, steam, feathers, city,
and camera each move on their own. Dream Girl's exposure sheets already have the
instrument for this — the XSHEET for the intro carries an **AMB column** (e.g. 000A
f257–288: "AMB — wash holds"). Use it in every cut: every beat lists its BG, CHAR, CAM
and AMB rows, and a beat with no AMB row is a *decision*, not an omission. An ambient
layer is drawn once (a loop cycle or an event) and composited under/over the character
— it is never re-drawn per character pose.

**Rule 2 — Two kinds only: LOOPS and EVENTS. Never a third kind.**
- **LOOPS** (steam, mobiles, stars, sparkles, clouds, trees): seamless — first frame =
  last frame — period 8–30 s, drawn on **threes** (8 drawings/s), low contrast, slow.
  A loop that is too short or too fast reads as pulsing (the ~0.4 s shimmer pulse in
  Crazy Rari is what a bad loop looks like — do not copy it). Offset the phase of each
  loop so two layers never pulse together.
- **EVENTS** (flash, burst, drip, flood, throw): play once, on **ones/twos**, evolve,
  and **leave a record** — feathers on the floor, ooze pooled, a scuff on the wood.
  The record is what lets the following hold be still and still feel alive.
- Anything that is neither a clean loop nor a one-shot event is probably jitter. Cut it.

**Rule 3 — Ambient moves WITH the beat and FREEZES with the hold.**
Measured: zero ambient-only seconds in Crazy Rari; the 8 frozen seconds freeze
everything, including the hologram. Dream Girl's gate, per cut: in a hold beat, the
per-second mean diff must read **< 0.6** (the Crazy Rari frozen-hold band) — background,
character, *and* ambient. In a moving beat, the edge diff must read **> 1** (something
in the background is alive). A cut that fails either way fails the living-worlds gate.
This is the exact fix for the "background never rests" defect: the defect was never
"the background moves" — it was "the background moves *during holds*."

**Rule 4 — One layer at a time, two at most; never compete with the face.**
Crazy Rari never runs more than two ambient layers in one shot (camera + one of
steam/feathers/city). The face is always the highest-contrast, sharpest thing in frame.
A Dream Girl ambient layer must be lower contrast than the character, slower than the
character, and smaller than the character. If a viewer's eye goes to the steam instead
of Tammy's eyes, the layer is too strong — halve its contrast or its speed.

**Rule 5 — The camera is ambient layer #0.**
Before drawing any steam or sparkle, give the cut a camera move: the slow truck-in
already boarded in 000A, a pan, a drift, a tilt. Parallax does the rest — foreground
moves fastest, midground moderate, background slowest (the multiplane rule: separate
the art into FG / MG / BG planes and move them at different rates; the room camera-map
lane already built the geometry for Tammy's room — use it). Most of Crazy Rari's
"background moving" (86% of seconds) is just this. A locked-off camera with a steam
loop on top still reads flat; a drifting camera over a static room already reads alive.

**Rule 6 — Aftermath is a layer too.**
The settled feathers (t82–97) do more work than the falling ones: they let 15 s of
frozen holds feel like a *place where something happened*. Every Dream Girl action beat
should end with a record left in the room: ooze pooled under Ozzie, skate scuffs on the
bowl, diary pages scattered, buckle sparkles fading on the floor. Dress the hold; don't
animate it.

### 3.2 The technique, per layer type (what the sources say — full list in §5)

- **Smoke / steam:** draw the shape as a chain of circles that rise, grow, merge and
  dissipate; animate straight-ahead (no keys), first frame = last frame for a loop, at
  ~8 fps for the layer (threes at 24 fps). The Skillshare smoke class (Martinelli)
  builds steam from a mug the same way at 8 fps with a copied first frame as the loop
  guide; the After Effects particle-loop guide does the same with time-remap +
  pre-compose for a seamless particle loop. For Dream Girl's douga method: a steam
  column is a 24-drawing cycle on threes (3 s), reused across every kitchen/stove shot.
- **Particles (feathers, sparkles, dust):** an emitter with a small set of drawings per
  particle, each particle on its own timing offset so the fall never pulses in unison.
  The ParticleFX dust-cloud reference stacks 8 emitters, each with one job (haze, floor
  roll, dome), looping seamlessly every 1.9 s — the Dream Girl equivalent is one emitter
  per layer (sparkle rise, feather fall, dust drift), each on threes, each phase-offset.
- **Light flicker / glow:** do NOT flicker steadily. Steady light is the default (TV,
  lamps, city — all steady in Crazy Rari). A flicker is an *event*: one frame of flash
  (muzzle), or a slow breathing (a glow that swells and settles over 2–3 s, on threes).
  The 2.5D parallax guides keyframe a light's intensity for a welding-spark flicker —
  that is the technique, but it belongs to sparks and shugorei, not to room lamps.
- **Parallax / multiplane:** split the background into FG / MG / BG planes (the
  multiplane camera: stacked glass, 1937; today: layers at different Z under a 3D camera
  in Blender/After Effects, or the room camera-map). FG fastest, BG slowest. The Binus
  "Backgrounds that Breathe" piece states it plainly: parallax + atmospheric perspective
  (far = lighter, less detailed, less saturated) is what makes a flat painting read as a
  deep room. Dream Girl's B&W manga + pink backgrounds already use atmospheric
  perspective (pink wash = far, ink = near); parallax is the missing half.
- **Background characters:** simple repeating cycles (walk, idle breath, talk gesture),
  low detail / muted palette / grey silhouette, each loop phase-offset so the crowd
  never marches in step (CG Wire). They are a *separate* layer from ambient motion and
  are built as their scenes come up per the Bible — not as ambient filler.
- **Ghibli's version of the same principle:** "even when characters stand still, the
  camera drifts slightly... leaves tremble, dust floats, and sunlight dapples" — but
  note the *scale*: micro-movements (eyelid flicker, grass sway, a petal), never a
  shaking room. Three simultaneous texture systems at most (light + outside-window
  motion + one material system), each with its own physics. That is the ceiling for how
  much ambient a Dream Girl shot should carry.

### 3.3 What NOT to do (each one is a named defect, not a taste)

1. **No ambient under holds.** If the exposure sheet says HOLD, the AMB row says HOLD too.
2. **No jitter.** A background that shimmers, wobbles, or pulses every ~0.4 s is the
   Crazy Rari AI artifact and the Dream Girl defect — same signature. If a layer's
   per-second edge diff in a hold beat reads above 0.6, it is jitter until proven otherwise.
3. **No blinking city / flickering lamps.** Steady light is the default; a flicker must
   be a motivated event (a sign buzzing, a shugorei surge), not a texture.
4. **No loop with a visible seam.** First frame must equal last frame (the Remotion loop
   math: value(N) = value(0), whole sine cycles per loop, velocity matched at the seam).
   A seam that jumps every 3 s is worse than no loop.
5. **No ambient that competes with the face.** Lower contrast, slower, smaller — always.

---

## 4. DREAM GIRL SCENE-BY-SCENE AMBIENT LAYER PLAN

Locations and cut numbers are from the show's own documents: `docs/BIBLE.md`,
`production/backgrounds/LOCATION_BIBLE.md` (sets: `tammy_room`, `quezada_room`,
`quickie_mart`, `skate_park`, `alley_rooftop`, `town_street`, `record_shop`,
`diary_space`), `episodes/ep01/timing/XSHEET-EP01-INTRO.md` (000A–000B),
`episodes/ep01/storyboard-e-konte-v1.md` (000A–000F, 90 s intro). Universe language
throughout: diary/pink Sailor Moon × Hello Kitty, B&W manga intro over pink → colour,
selective colour (character in canon colour vs B&W manga + pink), Junji Ito detail,
sketch transitions (anime → sketch → anime, sparkles + Japanese title, owner 2026-11-12).

**"Club" — a gap, stated plainly:** there is NO club set in the v1 Location Bible.
The show's actual nightlife venues are the **record shop evening stage** (103/110,
string lights + small stage) and the **Quickie Mart night showcase lot** (Sc.7–8,
string lights + lot/stage lights). The "club" plan below is written for those two
venues, and a standalone club set would need to be ordered and built before any club
scene is cut. Do not pretend a club exists.

### 4.1 The intro cuts (000A–000F, 0:00–1:30, 90 s)

| Cut | What it is | Ambient layers (each: kind, timing, what it does) |
|---|---|---|
| **000A "The diary opens"** (12 s, 288f; P-001/P-002) | Pink diary plate; Tammy's hands lift the cover; handwritten page revealed; slow truck-in already boarded; pink wash out f257–288 | **(1) Pink paper drift — LOOP, threes, whole cut.** The diary-paper texture (ruled, margin line, hearts) pans almost imperceptibly under the truck-in — the "moving pink background" the Bible orders. **(2) Sparkle motes — LOOP, threes, f1–256.** Tiny pink/white sparkles rise slowly off the paper, 3 s cycle, phase-offset, low contrast — the Hello Kitty pole. **(3) Ink draw-on — EVENT.** The sketch lines draw themselves on (the sketch-transition language) as each panel introduces. In the f257–288 wash hold, AMB = HOLD: the wash is the beat, nothing else moves. |
| **000B "The cast, as manga"** (15 s, 360f; P-003 Quezada / P-004 Ozzie / P-005 Montray) | B&W manga panels; each cast member sketched in | **Quezada (P-003): shugorei shimmer — LOOP, threes** (already in the xsheets as "Stand shimmer threes"): blue Nigi + red Ara light breathing around him, slow swell/settle, never pulsing in unison. **Ozzie (P-004): ooze drip — EVENT:** one black bead forms, drips, pools; the pool stays as the record. **Montray (P-005): speed-line dust — EVENT:** a short dust puff at the landing, settles. **Camera:** slow push-in per panel (layer #0). Sketch-out between panels (transition language). |
| **000C "The schemer and the host"** (15 s; P-006 Boochie / P-007 Terico) | Boochie + Terico introduced | **Boochie: dust puffs — EVENT, ones:** small puffs as he shifts (comedic-villain business, like the rolling can). **Terico: stage-light breathing — LOOP, threes:** a warm glow that swells and settles behind him (his show-host energy). One layer per panel; sketch transitions between. |
| **000D "Her room, her world"** (18 s, 432f; P-008/P-009; NO lead character) | **The ambient showcase cut.** Tammy's room, empty, camera orbiting (the owner-ordered orbit; camera-map lane is the tool). Xsheets already note "stars/mobile twos–threes" | **(1) Galaxy-projector stars — LOOP, threes, whole cut:** ceiling stars rotate very slowly (one revolution per ~30 s — slower than the cut, so no seam is ever seen). **(2) Plush mobiles — LOOP, threes:** the two plush mobiles turn at different rates (phase-offset — never in step). **(3) String lights — STEADY glow** (no flicker; they are the warm pole, like the pendant lamps). **(4) Curtain sway — LOOP, threes:** the left-window curtain breathes once per ~6 s. **(5) Dust motes in the window light — LOOP, threes:** a few motes drifting in the sunbeam (morning) — the Ghibli layer, kept tiny and low-contrast. **Camera:** the orbit IS layer #0 — parallax across poster wall / plush shelf / bed / desk sells the room as a real place. In any hold inside this cut, ALL FIVE layers freeze (Rule 3). |
| **000E "Colour bleeds in"** (18 s; P-010 eye / P-011) | Eye close-ups; colour blooms into the B&W manga | **(1) Colour bloom — EVENT, threes:** the bloom spreads across the panel like a wash (not a blink). **(2) Eye-light breathing — LOOP, threes:** the catchlight in the eye swells and settles with the breath beat ("eye blink + back-view breath, twos" in the konte). **(3) Pink wash drift — LOOP** (carried from 000A). The eye is the highest-contrast thing in frame; nothing ambient competes with it. |
| **000F "Title card"** (12 s; P-012, full-page logo) | DREAM GIRL + ドリームガール, locked logo | **(1) Sparkle drift — LOOP, threes:** sparkles rise past the logo, slow, low-contrast. **(2) Pink wash breathing — LOOP, threes:** the pink behind the logo swells and settles over ~6 s. **Logo itself: HOLD.** The title card is a hold with ambient around it, not on it — the Crazy Rari KILL-card rule in reverse (that card froze everything; this one lets the *frame* breathe while the *logo* stays locked). |

### 4.2 The locations (EP01, from the Location Bible)

**Tammy's room** (`tammy_room` — Sc.1 morning, Sc.10 night; cuts 000D, 000E, 001R, 212, 307).
Morning: **(1)** sunbeam + dust motes in the window light (LOOP, threes, tiny); **(2)**
curtain sway (LOOP, threes, ~6 s); **(3)** plush mobiles turning (LOOP, threes,
phase-offset); **(4)** camera drift/parallax (layer #0 — the camera-map). Night:
**(1)** galaxy-projector stars rotating (LOOP, threes, ~30 s/rev); **(2)** string lights,
steady warm glow; **(3)** phone/diary screen glow, steady (the flip phone is a light
source, not a flicker — like the TV); **(4)** wig stands still. What moves is *air and
light*, never the furniture. The room must breathe while Tammy holds a diary beat —
and freeze, all of it, when she holds a reaction.

**Quezada's room / CUT 101 — the mirror point** (`quezada_room` — cut 101, morning;
gothic dark violet, full-length mirror, chains, boombox). **(1) Shugorei flood —
EVENT, ones:** the CUT 101 manifestation floods the room with blue Nigi + red Ara
light exactly the way the muzzle flash floods Crazy Rari's kitchen — a 1–2 s light
event, then a settling breathing glow (LOOP, threes). This is the show's muzzle-flash
analog and should be timed like one. **(2)** Mirror-glass shimmer (LOOP, threes, faint).
**(3)** Chains sway (LOOP, threes, ~6 s, tiny). **(4)** Boombox light pulse, slow
breathing (LOOP, threes) — the only "flicker" in the room, and it breathes rather than
blinks.

**Quickie Mart + lot** (`quickie_mart` — Sc.2 morning; Sc.7–8 night showcase).
Morning: **(1)** clouds drift (LOOP, threes, very slow); **(2)** trees sway (LOOP,
threes); **(3)** power lines, still; **(4)** camera parallax across the lot (layer #0).
Night showcase: **(1)** string lights over the lot, swaying gently (LOOP, threes) +
steady warm glow; **(2)** lot/stage lights with haze — dust/haze motes drifting in the
beams (LOOP, threes); **(3)** stars, steady; **(4)** a passing car headlight sweep
across the lot — **EVENT, once per showcase beat** (the moving-light event, like the
muzzle flash: brief, motivated, then gone).

**Skate park / bowl — Montray v3** (`skate_park` — Sc.3; cuts 102, 108).
**(1) Parallax street — layer #0, the whole point:** the street/ground moves past
Montray (foreground curb fastest, skyline slowest) — the street must move past him,
not him past a flat backdrop. **(2) Landing dust — EVENT, ones:** a dust puff at each
landing (burst → settle, like the feathers: the scuff/dust stays on the concrete as
the record). **(3)** Leaves/skate debris drifting across the bowl (LOOP, threes, a few
leaves, phase-offset). **(4)** Trees sway + skyline haze (LOOP, threes). Tricks burst
on ones; landings hold — and in the landing hold, the dust settles and everything
freezes except the record.

**Alley / rooftop** (`alley_rooftop` — Sc.4 afternoon dark pole; Sc.9 rooftop after;
cut 107 rooftop golden). Golden hour: **(1)** light drift (LOOP, threes — the sun
angle breathing, very slow); **(2)** antenna + wire sway (LOOP, threes, tiny);
**(3)** AC-unit heat vent — a thin steam column (LOOP, threes, 3 s cycle — the direct
Crazy Rari stove-steam transplant); **(4)** city haze + skyline ring parallax (layer
#0). Dark pole: the same layers, colder, slower, with lit windows in the brick blocks
(steady, not blinking). One background bird crossing the sky per rooftop beat —
**EVENT** (a living thing at distance, like the thrown leek: cheap, one-shot).

**Town street — Ozzie's doorway** (`town_street` — Sc.5a, Sc.6; cuts 104, 105, 109,
111, 112). **(1)** Background characters — grey-silhouette walk cycles (LOOP, offset
timing, low detail, muted palette — the CG Wire method), built as their scenes come
up per the Bible, never as ambient filler. **(2)** One poster corner lifting in the
wind (LOOP, threes — the #BEAUWAY poster wall). **(3)** Trees + clouds (LOOP, threes).
**(4)** Street lamps, steady warm pools (no flicker). **(5)** Camera parallax down the
street (layer #0). Ozzie's ooze: **EVENT** — drip, pool, record (see Ozzie v3 below).

**Record shop / evening stage — the "club"** (`record_shop` — cuts 103, 110; the
show's actual nightlife venue). **(1)** Turntable vinyl spinning (LOOP — the one
always-moving object in the shop, like the TV glow: steady, circular, ignorable).
**(2)** Dust motes in the stage-light beams (LOOP, threes). **(3)** String lights,
steady + gentle sway (LOOP, threes). **(4)** Light beams sweeping the stage —
**LOOP, threes, slow** (one sweep per ~8 s — a *slow* sweep, not a strobe; a strobe
would be a flicker defect). **(5)** Crowd silhouettes at the back, offset idle cycles
(LOOP — same background-character rule as the street). This is the closest Dream Girl
has to a club; if the owner orders a real club, it needs its own set, and its ambient
is this list plus haze.

**Diary / sketchbook space** (`diary_space` — 2D; cuts 000A–000C, 000F, 106;
transitions). **(1)** Pink paper drift (LOOP, threes — the moving pink background).
**(2)** Sparkle motes rising (LOOP, threes). **(3)** Sketch draw-on / sketch-out
(EVENT — the transition language: anime → sketch → anime, with a full-colour
item/prop popping onto white, little stars/symbols, or the show name in Japanese with
the logo, per owner 2026-11-12). **(4)** Hearts/symbols with sparkle swirl (EVENT, at
transition beats only). The diary is the one place where ambient is allowed to be
*visible* — it is the show's packaging, not a room — but even here it freezes in holds.

### 4.3 The character beats (approved pieces — ambient is the frame, not the face)

| Beat | Ambient plan |
|---|---|
| **Poster finale v3** (the wide) | Sky/clouds drift (LOOP, threes, slow); sparkles (LOOP, threes); hair/clothes micro-sway with the breath beat (threes); light bloom breathing (LOOP, threes). The poster is a *wide* — parallax across the cast (layer #0) does most of the work. |
| **Ozzie v3** (version of record; Z1/Z2/Z3 transformation) | Transformation bursts on ones, then HOLD on the finished zombie. **Ooze — EVENT:** drip, spread, pool; the pool stays as the record (the feather model). Caution-tape corner flutter (LOOP, threes) at the doorway. Streetlamp steady. |
| **Montray skate v1** | See skate park above: parallax street (layer #0) + landing dust (EVENT) + drifting leaves (LOOP). |
| **Janae beat** (buckle) | **Buckle sparkle — EVENT, ones:** the sparkle bursts like the feathers (burst → drift down → fade), and a few sparkle motes settle/fade on the floor as the record. Background: shop-window light, steady; street passing outside (parallax). The buckle is the impact, not decoration. |
| **Valerie 007 r2** (fangs) | Cool moonlight drift (LOOP, threes, very slow); hair strands swaying (threes); background bokeh lights, steady (not blinking). The fang/mouth is the highest-contrast thing in frame — ambient stays low, cool, and slow. |
| **Tammy beat** (diary / pinup) | Diary-space layers (§4.2): pink drift + sparkles; in-room beats use Tammy's-room layers. Her eyes are the close-up the show ends beats on (the Crazy Rari eyes-close-up rule) — in an eyes close-up, ambient is *zero*: the hold is the face. |
| **CUT 101** (mirror point; after Opening + 001R) | Shugorei flood (EVENT, ones — the muzzle-flash analog) → breathing glow (LOOP, threes). Camera moves. The room keeps the flood's record: blue/red light pooled on the walls for the rest of the scene. |

### 4.4 The gate (how the coordinator / a lane checks a cut)

1. List the cut's AMB rows from its exposure sheet. Every moving beat has ≥ 1 AMB row;
   every hold beat has AMB = HOLD.
2. Measure the cut the way this thread measured Crazy Rari (160×90 grayscale mean-abs-diff,
   edge vs center, per second). Pass = edge > 1 in moving beats AND mean < 0.6 in hold
   beats. Fail either way = fail.
3. Own-eyes check on the 1 fps contact sheet: can you name the ambient layer in each
   moving beat, and is the hold beat actually still? If you cannot name it, it is not a
   layer — it is noise.
4. Loop check: first frame = last frame (value(N) = value(0)); no seam jump. Event check:
   the record is visible in the frame after the event.

---

## 5. SOURCES — every video / source studied (title + URL)

**The video itself + the prior study (primary sources):**
- Crazy Rari, S1 E1 "Duck and Cover" (Showrunner TV / Abok) — Facebook reel:
  https://www.facebook.com/share/v/1AEKi6QE6Y/
- Crazy Rari show page (Showrunner Studio):
  https://www.showrunnerstudio.com/app/show/41f8e085-bc41-4adf-8491-42562b928348
- Prior study (measured numbers carried in, §1): `~/workspace/_crazy-rari-study-20261113/REPORT.md`
- Dream Girl show Bible (universe language, locations, intro structure):
  `~/workspace/dream-girl/docs/BIBLE.md`
- Dream Girl Location Bible (sets, dressing, cameras):
  `~/workspace/dream-girl/production/backgrounds/LOCATION_BIBLE.md`
- Dream Girl intro exposure sheet (000A–000B, AMB column, dps floor):
  `~/workspace/dream-girl/episodes/ep01/timing/XSHEET-EP01-INTRO.md`
- Dream Girl EP01 storyboard / e-konte (000A–000F, 90 s intro):
  `~/workspace/dream-girl/episodes/ep01/storyboard-e-konte-v1.md`

**Ambient / looping-background technique:**
- "Motion Background" (ambient, living backgrounds; seamless-loop rules; subtle, 8–30 s periods):
  https://www.claudepluginhub.com/skills/iart-ai-motion-design-skills/motion-background
- "Why Background Characters Matter More Than You Think (2026)" (grey silhouettes, looping
  cycles, timing variation / phase offset, layering for depth):
  https://blog.cg-wire.com/background-characters-animation/
- "Seamless Looping Backgrounds in Remotion: The Loop Math" (value(N) = value(0), whole sine
  cycles, velocity matched at the seam; a 10 s perfect loop replaces a 10-minute render):
  https://rendercomp.com/blog/seamless-looping-background-animation-remotion/
- "Looping Background" — Synfig Animation Studio (seamless tile + translate + time-loop layer):
  https://wiki.synfig.org:443/index.php?title=Doc:Looping_Background&diff=prev&oldid=17072

**Smoke / steam / particles (frame-by-frame):**
- "Animate a Smoke Effect: Frame-By-Frame 2D Magic with Procreate Dreams" — Giulia Martinelli,
  Skillshare (steam from a mug as chained circles, straight-ahead, first frame = last frame,
  8 fps, ~3 s loop): https://www.skillshare.com/en/classes/animate-a-smoke-effect-frame-by-frame-2d-magic-with-procreate-dreams/2027359959
- "How to Loop Particles in After Effects with James Curran" — Motion Design School (Particle
  World, time-remap + pre-compose seamless particle loop):
  https://motiondesign.school/blog/james-curran-looping-particles-with-no-plugins/
- "Dust Cloud: Free Earth and Wind Effect, GIF and Spritesheet" — ParticleFX Studio (8 stacked
  emitters, 1.9 s seamless loop, burst + grow + drag):
  https://particlefx.studio/effects/dust-cloud
- "Thunder and lightning → Natural phenomenon animation combat technology" — Alibaba Cloud topic
  (traditional Chinese animation FX: wind streamlines, fire 16-frame irregular loops, water,
  three-layer rain at different speeds):
  https://topic.alibabacloud.com/a/thunder-and-lightning-rarr-natural-phenomenon-animation-combat-technology_8_8_10038584.html
- "Smoky Shape Tweens — How to fake Great Animation" (shape-tween smoke, first = last frame,
  slow the loop down, fade in/out so it is not too constant):
  https://1library.net/article/smoky-shape-tweens-fake-great-animation.y88k282y
- "1 Million+ Views Wali Fire Animation Kaise Banaye? 🔥 | 2D Animation Tutorial" — Toony Tales,
  YouTube (frame-by-frame fire/flame movement):
  https://www.youtube.com/watch?v=NZL9jTUWI80
- Micah Buzan Animation — stylized smoke tutorial (Facebook reel; S-curve motion path, funnel
  guide, looping pink smoke): https://www.facebook.com/reel/986797721145211/
- VFX Therapy (@vfx_therapy) — Arcane-style blue smoke breakdown (Instagram reel; circles →
  depth → frame-by-frame smoke, blur/glow layers, rain):
  https://www.instagram.com/reel/DfOy5edMaG0/
- Rachel Tyler (@ty_tyler_art_work) — rising steam from a coffee cup in Procreate (Instagram
  reel; guide lines + circles, 9 fps, Loop mode):
  https://www.instagram.com/reel/DS2yIY4jKk7/

**Parallax / multiplane / depth:**
- "Backgrounds that Breathe: Creating Depth in Flat Worlds" — Binus University (parallax,
  multiplane camera, atmospheric perspective):
  https://binus.ac.id/bandung/dkv/2025/11/04/backgrounds-that-breathe-creating-depth-in-flat-worlds/
- "What Is the Parallax Effect? A Guide to 2D and 3D Animation" — Fox Renderfarm (layer-based
  vs camera-based parallax; FG fastest, BG slowest):
  https://www.foxrenderfarm.com/share/what-is-parallax-effect/
- "The 2.5D Effect: How to Animate Photos and Create a Parallax Shift" — Analog HQ (cut into
  planes, Z-space camera, keyframed light flicker for sparks):
  https://analoghq.ai/blog/en/the-2-5d-effect-how-to-animate-photos-and-create-a-parallax-shift/
- "Parallax scrolling" — Wikipedia (layer / sprite / repeating-pattern / raster methods;
  multiplane origin, Moon Patrol 1982):
  https://en.wikipedia.org/wiki/Parallax_scrolling
- "The Multiplane Camera: Multiplanar Technique in Animation Production" — ResearchGate
  (Disney 1937, Snow White; separating scenery by distance, controlling each plane's speed):
  https://www.researchgate.net/publication/342381311_The_Multiplane_Camera_Multiplanar_Technique_in_Animation_Production

**Ghibli / living-world reference (the "world breathes" bar):**
- "Why Does Studio Ghibli Animation Feel So Different — Techniques Revealed" (wind as visible
  force, camera drifts while characters stand still, leaves tremble, dust floats, micro-animation):
  https://www.alibaba.com/product-insights/why-does-studio-ghibli-animation-feel-so-different-techniques-revealed.html
- "Studio Ghibli Visual Style Guide: Miyazaki, Takahata, and the Ghibli Aesthetic" — VideoCue
  (multiplane movement, water/fluid inbetweens, cloth physics, background detail density):
  https://videocue.io/looks/studio-ghibli
- "Seedance Studio Ghibli-Style Prompts — 5 Slice-of-Life Anime Techniques" — Shoty (three
  simultaneous animated texture systems: light + outside-window motion + material physics;
  camera-as-companion, never a static establishing shot):
  https://www.shoty.ai/community/blog/seedance-ghibli-style-prompts-5
- "Studio Ghibli Specialist" skill — hermes-media-skill-pack (environmental animation: kaze /
  komorebi / satoyama; backgrounds as living paintings that breathe; breathing life in static
  scenes): https://github.com/0xzgbot/hermes-media-skill-pack/blob/HEAD/style-specialists/studio_ghibli_specialist/SKILL.md

---

## 6. FILES

- This report: `~/workspace/_living-worlds-study-20261113/thread1-living-worlds/REPORT.md`
- Checkpoint: `~/workspace/_living-worlds-study-20261113/thread1-living-worlds/CHECKPOINT.md`
- Measurements: `per_second.json` (98 per-second rows: mean/edge/center/top/bottom/pct),
  `frames/diffs_edge_center.npy` (2,336 per-frame rows), `measure_out.txt`,
  `measure2_out.txt` (muzzle-flash brightness series t63–67.5, holo-hold brightness series
  t93–97.4, bullet-hole ROI series t5–10), `measure.py`, `measure2.py`
- Frames viewed: `frames/contact-1fps-1.png` (t0–31), `frames/contact-1fps-2.png` (t32–63),
  `frames/contact-1fps-3.png` (t64–97), `frames/contact-1fps-4.png` (t96–97),
  `frames/amb-t6.5.png`, `amb-t7.5.png`, `amb-t8.5.png`, `amb-t19.0.png`, `amb-t20.0.png`,
  `amb-t62.0.png`, `amb-t63.0.png`, `amb-t64.0.png`, `amb-t65.5.png`, `amb-t83.5.png`,
  `amb-t84.5.png`, `amb-t90.5.png`
- Prior study (read, not modified): `~/workspace/_crazy-rari-study-20261113/REPORT.md`,
  `frames/diffs.npy`, `frames/contact-2s.png`, `frames/thumbs/`, `frames/key/`

## 7. LIMITS / WHAT THIS THREAD DID NOT DO

- No live-browser work (subagent cannot operate the browser); all web sources are text
  search results + fetched result pages, recorded with title + verbatim URL.
- The bullet-hole ROI test was mis-aimed (it measured the wall, not the plume) — recorded
  in §1 rather than used as a smoke number. The smoke finding rests on the t6.0/t7.0/t7.5
  stills.
- The prior study's "87 of 98 s" background-moving figure does not reproduce from its own
  `diffs.npy` by per-second mean > 3 (recompute: 72/97). This thread reports its own
  65/98 (edge > 3) and 84/98 (edge > 1) with the method stated, and the range 65–72 s
  for the strong figure.
- Feather count on the floor (≈65, ±10) and steam/city/TV screen times (≈20 s / ≈40 s /
  ≈35–40 s) are eye-counts from the 1 fps stills, flagged as such — not frame-exact.
- The other four threads' work was not done. The coordinator synthesizes; this thread did
  not stage anything to git.
