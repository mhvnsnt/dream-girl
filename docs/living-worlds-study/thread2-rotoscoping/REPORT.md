# THREAD 2 — ROTOSCOPING-LIKE REALISTIC MOVEMENT

**Thread:** 2 of 5, Dream Girl living-worlds deep study. **Date:** 2026-11-13.
**Owner order:** 2026-11-13 01:42 CT. **Owner's words that set this thread:**
> Crazy Rari "looks almost real... not in like a visual 3D type of way but in a movement animation type in a animation type of way kind of like rotoscoping... it kind of looks like real movement and real camera angles... like that camera fucking mapping plus rotoscoping is how it feels even though it's probably just AI generated."

**Workdir:** `~/workspace/_living-worlds-study-20261113/thread2-rotoscoping/`
**Method:** rotoscoping researched from published sources (title + URL for each, §6); Crazy Rari measured from the actual video file frame by frame (never guessed — every number below names its frame range and method); Dream Girl techniques taken from our own V4/V5 movement research and flow diagnosis, both read in full.

---

## 0. THE ANSWER IN ONE PARAGRAPH

Rotoscoping feels real because the motion curves, weight, and timing are **not invented — they are copied from a real filmed body**. Crazy Rari feels rotoscoped even though it is AI-generated (Blender rough → Seedance/Sora) for the same structural reason: the video model was trained on real footage, so its motion **inherits real performance curves** — and, measured from the frames, it moves in the **same rhythm as anime douga**: sparse big jumps on twos separated by near-frozen frames, bursts on ones, deliberate holds, and hard cuts between ~10 locked camera angles. The camera inside a shot is essentially **locked** (median shift <2px per 0.5s at 320×180) — the "real camera angles" feeling comes from **cutting between angles**, not from a moving camera. Dream Girl cannot copy the source of the feel (no mocap, no video model as the motion source — the show standard is 2D douga), so it must **build by hand what rotoscoping and AI get for free**: anticipation 2–3f, overshoot 1f, settle 4–6f, ease spacing (never linear), smear frames on fast moves only, secondary motion inside holds, a locked head per run, and one locked framing per beat. The missing list (§5) names the exact cuts and frame counts.

---

## 1. ROTOSCOPING — WHAT IT IS, WHY IT FEELS REAL

### 1.1 The technique

**Rotoscoping is tracing live-action footage frame by frame to produce realistic action.** The animator projects filmed footage onto a glass panel and traces the figure onto paper/cel, one frame at a time. The motion curves, weight, and timing in the finished animation are therefore **the real performer's motion curves, weight, and timing** — the animator changes the *look* (the character design, the line, the colour) but keeps the *movement* of the real body. That is the whole trick, and it is why the eye reads it as real even when the drawing is stylised: the brain recognises human biomechanics — the hesitation micro-pause before a step, the weight shift, the follow-through of an arm after the body stops — because those things actually happened in front of a camera.

Three properties fall out of the method, and each one is a thing Dream Girl has to reproduce deliberately:

1. **Motion curves come from physics, not from a drawing.** A real body accelerating, decelerating, and stopping produces ease-in/ease-out spacing automatically — wide gaps in the middle of a move, bunched gaps at the stop. A hand-drawn move with even (linear) spacing reads as a machine because no real body ever moves that way.
2. **Weight is in the timing, not the drawing.** A heavy body takes longer to start (anticipation), overshoots its stop, and takes longer to settle. Rotoscoping captures all three because the filmed body did all three. A drawing that starts instantly and stops dead has no weight no matter how good the pose is.
3. **Imperfection is preserved.** Rotoscoping keeps the performer's hesitations, involuntary weight shifts, and micro-pauses — the things a keyframe animator tends to clean away. That imperfection is a large part of what the eye calls "real."

### 1.2 History

| Year | What happened |
|---|---|
| **1915** | **Max Fleischer invents the rotoscope** (patent filed 1915, granted 1917). He films his brother **Dave Fleischer dressed as a clown**, walking and jumping, projects the film frame by frame onto the back of a glass easel with a repurposed rostrum camera, and traces it — creating **Koko the Clown** in *Out of the Inkwell* (1918–1927). People were amazed at how fluid and lifelike Koko moved. |
| **1924** | Fleischer himself stops depending on the rotoscope for fluid action — he realises traced-too-literally movement can look floaty and uncanny, and that creative animation needs exaggeration the trace does not supply. This is the first recorded warning about the technique: **literal tracing is not enough; the animator must still animate.** |
| **1934** | Fleischer's patent expires. **Disney** adopts rotoscoping: *Snow White and the Seven Dwarfs* (1937) is the first animated feature to use it, then *Pinocchio* (1940), *Cinderella* (1950), through *101 Dalmatians*. Disney films live actors performing scenes as reference and traces over them to make human characters feel grounded — stylised, but with real timing. |
| **1939** | Fleischer's *Gulliver's Travels* — the last time he used rotoscoping for Gulliver, Glory and David. Fleischer also develops the **Stereoptical Process**: a three-dimensional model set placed behind the animation cels, so the background has real depth as the camera passes it. This is the ancestor of "camera mapping" — a real mapped space the camera moves through (see §1.4). |
| **1977–1983** | **Ralph Bakshi** uses rotoscoping extensively: *Wizards* (1977), *The Lord of the Rings* (1978), *American Pop* (1981), *Fire and Ice* (1983), *Cool World* (1992). He turns to it because 20th Century Fox refuses a $50,000 budget increase to finish *Wizards* — he rotoscopes the battle sequences to finish them. In *Wizards* he also traces over purchased documentary/war footage. Bakshi **disliked the technique and called it an uncreative dead end** — he fell back on it for budget reasons and because the veteran animators were retiring and the new college hires could not yet animate on their own. His regret is instructive: rotoscoping buys realism at the price of the animator's invention, and he felt the price. The rotoscoped figures in *Wizards* "move like real people but look impressionistic and bizarre" — the surreality comes from the mismatch between real motion and drawn form. |
| **1997** | **Bob Sabiston** (MIT Media Lab) invents **interpolated rotoscoping** and builds **Rotoshop**: the artist draws keyframes and the software generates the in-betweens by interpolating the traced shapes. First used in his short *Snack and Drink*. |
| **2001 / 2006** | **Richard Linklater** shoots *Waking Life* (2001) and *A Scanner Darkly* (2006) completely as live-action features, then has a team trace over individual frames with Rotoshop. The result is a "semi-real" quality — praised by Roger Ebert for *Waking Life*. Linklater uses rotoscoping as a tool for **memory, subjectivity, and philosophical inquiry** (*Waking Life*: dreams/consciousness) and for **paranoia and identity fracture** (*A Scanner Darkly*: the scramble suit flickering through thousands of faces only works because the image is drawn). Rotoshop also gives him post-filming control over minute details — a face can be manipulated so an emotion is emphasised or played down. |
| **2024** | **Uzumaki** (Adult Swim, dir. Hiroshi Nagahama, Production I.G) — see §1.5. |

### 1.3 Rotoscoping vs. motion capture vs. pure AI generation

| Method | Motion source | What the artist controls | Failure mode |
|---|---|---|---|
| **Rotoscoping** | A real filmed performance, traced 2D frame by frame | The look (design, line, colour); the timing is inherited | Traced too literally → floaty, uncanny; animator's invention suppressed (Bakshi's complaint) |
| **Motion capture (incl. "rotocapture")** | Real performance recorded as 3D marker data, applied to a skeleton | Camera can move anywhere in 3D (roto has only one filmed perspective); keys can be layered on top of the capture | Raw mocap straight out of the box can feel weightless or "dead" without animator layering; same "is it real animation?" criticism as rotoscoping |
| **Pure AI video generation** (text/image→video: Seedance, Sora, Wan) | **Nothing real in the shot.** The model *predicts* the next frames from patterns learned across millions of real videos | The prompt, the start frame, the camera instruction | **Invented motion**: identity drift, morphing/shimmer between frames, anatomy that shifts, physics that is approximately right but not grounded in any one real body. Temporal consistency is the primary benchmark separating production-grade models from novelty ones. Newer models (Kling O1, Dec 2025) claim to reason about physics/object permanence before rendering, but the claim is the vendor's, not a measurement. |

**The key distinction for this thread:** rotoscoping and mocap both start from **one real performance** — a specific body, in a specific space, with specific weight and timing. AI video starts from **a statistical average of many performances** — which is why it can feel "almost real" (the average of real motion looks like real motion) while failing in the details (a hand morphs, a face drifts, a weight shift never quite lands). Crazy Rari sits in the middle: its motion source is a **rough Blender animation** (a real 3D blocking pass with real timing decisions by the creator) fed into a video model that extrapolates it — so the timing skeleton is authored, and the model fills in real-looking motion around it.

### 1.4 "Camera mapping" — the other half of the owner's phrase

The owner said "camera fucking mapping plus rotoscoping." **Camera mapping** in this context is the camera moving through a **mapped, real space** — the shot feels real because the space is real and the camera behaves like a physical camera in it. The lineage:

- **Fleischer's Stereoptical Process (1930s):** a 3D model set behind the cels; the camera moves past a real miniature, so parallax and depth are physically true.
- **ufotable's previs → draw-over (modern):** a rough 3D background + character rig is built in previs, the virtual camera moves through it, and hand-drawn keys are drawn over the CG layout. *Demon Slayer* ep 19's continuous 360° camera spin is impossible by hand alone — the 3D layout is what makes the camera move feel real. (V4/V5 report §1.12.)
- **Dream Girl's own version:** the camera-mapped room lane (Tammy's room built as a mapped 3D space the camera moves through; 000D v1 room pan → orbit the owner ordered). This is thread 4's territory in detail — thread 2's point is only that **the rotoscoped feel needs the mapped-camera feel beside it**: real movement in a real space, shot by a camera that behaves like a camera.

### 1.5 Uzumaki — the rotoscoping pipeline that collapsed (our own research, referenced)

Our prior research covered Uzumaki's production collapse; the published record confirms it. The pipeline for episode 1 was **mocap → 3D models → traced 2D**: actors acted out the scenes, their movements were applied to 3D animated models, and — echoing old rotoscoping — animators drew over each frame in the exact position of the 3D renders. Episode 1 "looked flawless... moved as fluidly as a live-action movie" and "feels as though Ito's illustrations have come to life."

Episodes 2–4 abandoned or degraded the pipeline: a studio mandate and change of animation studios pushed for speed; episode 2 went to a small outsourcing studio (Akatsuki, vs Fugaku on ep 1) which outsourced further, with 24 animation directors across nine studios; director Hiroshi Nagahama was not in the credits for episode 2 at all. The result: "some shots are clearly just the 3D model, while other shots are static drawings where the only thing that moves in a full minute are the characters' mouths," characters shifting off-model scene to scene, blurry/unfinished frames. Executive producer Jason DeMarco said the production was "screwed over" and the choice was to air all four episodes "warts and all."

**The lesson for Dream Girl, stated plainly:** the rotoscoped feel is a **pipeline discipline, not a style filter**. Uzumaki ep 1 proves mocap→3D→traced-2D can deliver it; eps 2–4 prove that the moment the pipeline is rushed or the director leaves, the feel collapses into static drawings with moving mouths — which is exactly the failure our own flow diagnosis measured in our clips (76.1% pixel-frozen holds). A rotoscoped-feel cut needs the full chain held on every shot, not just the hero shot.

---

## 2. HOW CRAZY RARI GETS THE FEEL — MEASURED FROM THE FRAMES

**Source file:** `~/workspace/_crazy-rari-study-20261113/fb-crazy-rari.mp4` (24,451,281 B; 1280×720; **24.0 fps**; 97.387 s; 2,337 frames; AV1 + AAC). Prior study's per-frame mean-abs-diff array (`frames/diffs.npy`, 2,336 values, 160×90 grayscale) reused; this thread's own measurements in `measure_crazy_rari.py` + `measure_output.txt` in this dir. Two frames viewed own-eyes: `frames/key/t48.5.png` (grapple) and `frames/key/t62.5.png` (duck scream).

### 2.1 The motion-curve finding: it moves on twos, like anime douga

The single most important measurement. In the fight windows, the frame-to-frame change does **not** flow continuously — it arrives in **sparse big jumps separated by near-frozen frames**:

- **Grapple, t48–55s (frames 1140–1200):** 74% of frames have mean diff <6 (low change), **57% are near-frozen (<1.0)**, only 15% are high (>20). Frame-by-frame around the grapple (f1143–f1165): `53.5, 49.5, 1.3, 39.6, 35.6, 1.9, 39.5, 1.9, 32.4, 23.4, 3.3, 22.8, 4.6, 34.9, 3.7, 35.7, 6.9, 43.0, 11.3, 38.2, 7.2, 19.8, 4.0` — highs of 20–50 alternating with lows of 1–7 across ~23 frames. That is **effective motion on twos: ~12 distinct poses per second**, with the intervening frame nearly unchanged.
- **Duck scream, t62.5s (frames 1481–1513, the first ~1.3s):** `54.0, 3.9, 25.9, 4.6, 26.7, 9.0, 47.0, 7.7, 43.0, 16.5, 42.7, 7.9, 63.5, 5.2, 38.2, 8.1, 25.1, 5.4, 24.7, 4.5, 33.6, 5.5, 44.9, 4.3, 56.5, 11.6, 34.5, 11.0, 35.4, 2.3, 8.6, 11.1, 1.3` — 15 of 33 frames >20, 17 of 33 <12, and they **strictly alternate high/low for 29 of 33 frames**. Then from f1514 the feather explosion becomes continuous (diff 14–24 every frame) — the burst goes on ones.
- **Whole video:** 66% of frames are low-change (<6), 43% near-frozen (<1.0). The average effective rate the prior study measured (~12.5 changed frames/s) is not a flat rate — it is this alternation.

**Why this matters:** Dream Girl's intro is built on twos (12 drawings/sec). Crazy Rari's AI video, left to itself, **converges on the same rhythm** — 12 distinct poses/sec with holds between. That is a large part of why the owner reads it as "rotoscoping... real movement": the temporal grammar is the anime grammar. It is not 24fps smooth video, and it is not a slideshow — it is bursts + holds, the same shape the V4/V5 report prescribes.

### 2.2 Timing: bursts on ones, holds near-frozen — and NO anticipation

- **Bursts go on ones.** Muzzle flash window, t65s (frames 1536–1571, ~1.5s): diff **10–30 on every single frame, 0 frozen frames** — true 24fps continuous motion during the flash + feather explosion, decaying to a frozen hold at f1572 (diff 0.0). The scream window does the same after its on-twos opening (f1514–f1535 sustained 14–24). **Rule confirmed from the footage: action peaks run on ones, everything else on twos.**
- **Holds are near-frozen — more frozen than real anime.** Lean-over, t90–94s: 85% of frames low-change, **69% near-frozen (<1.0)**; frames 2136–2160 read `0.1, 5.8, 0.2, 0.2, 5.7, 0.1, 0.0, 4.0, 1.4, 0.1, 3.3, 0.1, 1.0, 2.0, 1.4, 0.1, 4.6, 0.1, 0.7, 4.5, 0.5, 3.8, 0.6, 0.5, 3.8` — a slow lean rendered as tiny steps with micro-shimmer. Eyes close-up, t94–97s: **52 of 72 frames frozen**, effective dps 5.7. The "living hold" in Crazy Rari is mostly **AI shimmer** (diff ~2–3 on alternate frames = the model regenerating the frame slightly differently), not real secondary motion — no hair settling, no blink, no breathing. **Real anime holds beat this**: Prism Nana control is 35.3% true holds with secondary motion inside the rest; Crazy Rari's holds are closer to 60–70% frozen. Dream Girl should not copy this part — our secondary-motion rule (hair/dreads 1–4f late, decaying 3→2→1→0px, 2f blink in the hold) is *better* than what Crazy Rari does.
- **There is NO anticipation in Crazy Rari — actions start with cuts, not wind-ups.** Gun-barrel entry, t2s (frames 24–60): steady diff ~5.0–6.7 for **36 consecutive frames** (Rari peering into the fridge, slow continuous small motion), then frame 60: **diff 71.1 = a hard cut** to the profile close-up, gun to her cheek. No counter-move, no crouch, no wind-up before the reveal — the cut *is* the anticipation. Same at the lean-over: frame 2161 diff 38.5 is a cut, not a movement. **This is the honest limit of the AI route**: the model never plans a wind-up; it jumps to the next shot. Dream Girl's hand-built anticipation (2–3f counter-move) is something Crazy Rari does *not* have — it is how we beat it, not how we copy it.

### 2.3 Weight: it reads through contact, lean, and aftermath — not through physics

Own-eyes, t48.5 grapple frame: Rari's hands grip the duck's gun arm at the wrist and forearm; her shoulder drives forward and down into him; his arm is trapped across his own body; the revolver is the centre of the frame. The weight is visible because **two bodies are in contact and leaning on each other** — the clinch, the trapped arm, the shared centre of mass. Own-eyes, t62.5 scream frame: extreme low angle, beak wide open, feathers exploding outward in all directions — the impact reads through the **feather burst as a damage effect** (the show's signature, like blood but feathers).

Measured, the weight claim has limits:

- **No measurable overshoot/settle in the video.** The frame-diff signal cannot show a 1f overshoot past a stop because the video's motion arrives as sparse big jumps — there is no settle curve to measure, only jump → frozen. The "settle" in Crazy Rari is a **frozen hold after the jump**, not a 4–6f decay back to the pose. Our 4–6f settle rule is again something we add, not something we copy.
- **The duck does not feel heavy in the way a real body feels heavy.** It feels *committed* — the poses are full-body, the contact is real, the aftermath is staged (t84: duck flat on the floor, Rari's leg standing over it, floor covered in feathers — the environment tells you the fight happened and the duck lost). Weight here is **staging + aftermath**, not mass in the motion curve. That is reproducible in douga: the landing pose, the floor debris, the standing-over shot.
- **The one place weight is genuinely physical:** the overhead floor fight (t40–48s) and the grapple — bodies tangled on the floor, guns as shared objects. The camera is above them (God's-eye view), which is a **geography shot**: you see where every limb is, so the tangle reads as real bodies, not as two drawings overlapping.

### 2.4 Camera: locked inside the shot — the "real camera" feel is CUTS between angles

Measured by phase correlation on 320×180 grayscale frames, pairs 0.5s apart inside each window (script in this dir). **Median shift per 0.5s:**

| Window | Median shift | Reading |
|---|---|---|
| Opening, fridge POV (t0–4) | **1.57 px** | Locked |
| Overhead floor fight (t40–48) | **0.82 px** | Locked |
| Grapple (t48–55) | **0.70 px** | Locked |
| Aftermath, feathers floor (t84–90) | **0.53 px** | Locked |
| Lean-over (t90–94) | **0.87 px** | Locked |
| Eyes close-up (t94–97) | **0.00 px** | Locked |
| Standoff wide (t19–26) | 38.26 px | **Contaminated by cuts** — several 0.5s pairs cross a hard cut (spurious 100–158 px shifts); not a camera move |
| Scream + flash (t62–66) | 49.84 px | **Feather explosion + flash, not camera** — the frame content explodes, phase correlation reads it as shift |

**Correction to the prior study's reading:** the prior study measured edge (background) diff at 72% of centre diff and "background moving in 89% of seconds," and attributed it to a constantly moving camera. The phase-correlation measurement says the camera is **essentially locked within each shot**; the edge diff is mostly **AI frame-regeneration shimmer** (the whole frame is re-rendered every frame, so even a "static" background changes slightly) plus the ~46 hard cuts. The "real camera angles" the owner feels are the **~10 distinct angles the video cuts between** — fridge POV, high angle, low angle, Dutch tilt, overhead/God's-eye, extreme close-up (eyes, beak), close two-shot, wide establishing, push-in — one angle per shot, held still, then a hard cut to the next angle. **That is a shot-list discipline, not a camera-move discipline.** (Camera movement proper is thread 4's territory; thread 2's measured contribution is: within-shot camera motion is ~zero, and the feel comes from angle variety + hard cuts.)

**The one genuine in-shot camera move measured:** the opening fridge sequence (frames 24–59) holds a steady diff ~5 for 36 frames — a slow continuous drift (Rari peering in, camera breathing with her). That is the only window where the diff stays in the 4–7 band without alternating — a slow push/drift, not a cut. It lasts 1.5s and then cuts.

### 2.5 What Crazy Rari's feel is made of — the measured recipe

1. **Motion source with real timing in it** (rough Blender blocking + a video model trained on real footage) — the curves are inherited, not invented.
2. **On-twos stepping** (12 distinct poses/sec, near-frozen intervening frames) in ordinary motion — the anime grammar.
3. **On-ones bursts** (24 distinct frames/sec) at action peaks — muzzle flash, feather explosion.
4. **Deliberate near-frozen holds** after actions — reaction shots, aftermath, eyes close-ups.
5. **~46 hard cuts between ~10 locked camera angles** — the angle variety does the work a moving camera would do.
6. **A signature effect** (feathers) that marks impact and litters the aftermath, so the environment remembers the fight.
7. **Fully dressed, warm/cool-lit environments** (amber interior vs neon pink/cyan city) — the space feels real, so the movement in it feels real.

Items 2–7 are all reproducible in 2D douga. Item 1 is not — and that is exactly what §3 replaces with hand-built technique.

---

## 3. HOW DREAM GIRL GETS THE FEEL IN 2D DOUGA — NO MOCAP

Dream Girl's standard is **2D douga: hand-drawn drawings, no mocap, no 3D puppets in the intro**. The rotoscoped feel therefore has to be **authored into the drawings and the timing chart**, not captured. The techniques below are taken from our own V4/V5 movement research (read in full — `~/workspace/_v4v5-movement-research-20261112/REPORT.md`), which itself grounds every number in professional timing sources (Artemisia College timing/spacing, aseprite timing rules, html-anime-timing, Blender/Thomas & Johnston 12-principles doc, Maestro motion-principles, Sakuga Wiki). The flow-diagnosis numbers quoted here are as recorded in that report (§4.3): head jumps 9–48px/frame at 320 scale, template-match <0.5 in up to 90% of frames; energy flat 56–82/frame with no bell curve; holds 5.9% true vs 35.3% real anime; change rate 2175/sec vs 201/sec real (~11×); corner (background) change 43.18 vs 7.77 (5.5×); 50+ framing pops ≥24px bbox change inside runs.

### 3.1 The timing chart comes first — this is the rotoscoping substitute

Professional practice (Artemisia College, quoted in V4/V5 §1.10): timing is planned on a **timing chart / X-sheet before a single frame is drawn** — a grid mapping exactly how many frames each pose, hold, or transition occupies. Rotoscoping gets its timing free from the filmed performance; douga gets its timing free from **nothing** — the chart is the performance. **Rule: no grid is generated until the chart exists.** Every entrance/action gets five numbers in the frame map: anticipation (fX–fY), travel (fY–fZ), overshoot (fZ, 1f), settle (fZ–fW, 4–6f), hold (fW–end, ≥12f), plus the camera call and the locked framing. This fixes the flow-diagnosis root cause ("no shot plan, no timestamps, no camera call — cells drawn with no plan above the cell").

### 3.2 The entrance/action curve — anticipation → travel → overshoot → settle → hold

| Phase | Frames @24fps | What it is |
|---|---|---|
| **Anticipation** | **2–3f** (4f on the silhouette for a hero move; 2–8f at −10–20% of travel, general rule) | Small counter-move in the OPPOSITE direction before the action — step back, crouch, wind-up. Tells the eye something is about to happen. This is the phase Crazy Rari **does not have** (its actions start with cuts) — it is our edge over it. |
| **Travel** | Varies; normal walk step **12f/step**, full cycle 24f = 1s | The move itself. Fast in the middle, bunched at both ends (§3.3). |
| **Overshoot** | **1 frame** past the stop, **+5–10%** of travel (or scale 100%→106%) | The character goes PAST the final position, then comes back. This is what makes a stop feel like weight instead of a slide hitting a wall. Crazy Rari has no measurable overshoot — ours must be drawn. |
| **Settle** | **4–6f** | Return from overshoot to final pose, body relaxing into it. |
| **Hold** | **≥12f** after settling | The payoff — the audience reads the character. Body locked; only secondary motion moves (§3.5). |

Narrative arc behind the curve (Maestro consensus envelope): setup/build **20–30%** of the beat → action **30–50%** → resolution/settle **25–40%**, then **100–200ms stillness** before the next motion. A 1.5s entrance (36f) wants ~7–11f build, 11–18f action, 9–14f settle, then a hold. Cost per entrance: **1 overshoot drawing + 1 anticipation drawing**; the settle reuses the final drawing with a decreasing offset in assembly.

### 3.3 Ease with spacing in assembly — never linear

Timing is *how many frames*; spacing is *how far the character moves between frames*. The feel comes from spacing, not count. **Linear (even gaps) = a machine, a conveyor belt — never use it on a character.** Entrances use ease-in arrival: gaps wide in the middle, bunched at the stop — the 1,2,3,3,2,1 shape over 6 frames (aseprite timing rules), or the 33/25/17/12/8/4% ease-out ladder. Exits use ease-out (bunched at start, widening later). This is a **code change to the assembly script, not a drawing change** — same 12 drawings, completely different feel. Highest leverage in the whole report. Measured proof it matters: the Boochie sword clip's per-beat energy was flat 56–82/frame, first half ≈ second half in all 7 beats — no bell curve, no anticipation, no settle. Real anime has a bell curve; the gate is energy rising **≥30% to peak**, falling **≥30% to end**.

### 3.4 Smear frames — fast moves only, 1–2f, right before the arrival

A deliberately distorted, elongated in-between (up to **3× stretch**) that exists for **1–2 frames** to sell speed; the brain reads a stretched shape as fast, a clean drawing in the same spot as a teleport. Three types: stretched smear (punches/vehicles), multiple limbs (repeated fast motion), duplicated smears (spins/flips). Placed **right before the apex/arrival**. Naotoshi Shida (*One Piece*, Toei) is the reference master. **Do NOT smear slow walks** — smears are for fast moves only. The v1 defects "dreads snap D05→D06" and "grid pop D15→D16" (Quezada) are exactly what a missing smear looks like: two clean drawings with a gap and nothing bridging it.

### 3.5 Secondary motion in holds — the hold stays alive

When the body stops, the trailing parts — hair, dreads, clothes, cape, weapon tip — keep moving and settle later: followers trail the leader **1–2 frames late** (follower curve = leader's curve shifted **+1 to +4f**, amplitude slightly reduced, ending in a decay oscillation **3→2→1→0px with a 1px overshoot**); child delay/stop offsets **50–150ms / 100–200ms**; secondary amplitude **30–50%** of the main action, **50–100ms after**. Inside a hold, a **2-frame blink or a hair follow-through is allowed; do not keep tweening the pose**.

**Measured why:** the flow diagnosis found the shugorei clip was **76.1% pixel-frozen holds** — everything stops at once, so the hold reads as a frozen frame. Real anime (Prism Nana control) is **35.3% true holds** with secondary motion inside the rest. Crazy Rari's holds are *also* near-frozen (69% frozen in the lean-over window) — its shimmer is not secondary motion. **Our holds must be better than Crazy Rari's holds, not equal to them.** Cost: 2–4 follow-through drawings per character (or a small post offset of the hair piece decaying over 2–4f — the puppet pieces are separate, so the hair piece can move while the body piece holds).

### 3.6 Impact frames — 1–3f, once per fight

At maximum force, one abstract drawing — high-contrast, inverted, monochrome, or a colour/shape flash — for **1–3 frames** (Yutaka Nakamura-associated device; also *Demon Slayer* / *Mob Psycho*). **Once per fight, not per hit.** In our pipeline it is a satsuei/compositing-layer effect as much as a drawing — a 1–2f white or colour flash at the landing frame of a drop-in reads as impact without any new character drawing. Crazy Rari's muzzle flash is the live example: a light source that changes the lighting of the whole room for ~1.5s.

### 3.7 Framerate modulation inside the cut — not everything on twos

| Rate | Drawings/sec | Use |
|---|---|---|
| On ones | 24 | Highlight sakuga only: fight climax, transformation, hero shot. Spent deliberately, not everywhere. |
| On twos | 12 | Default for the large majority: dialogue, walk cycles, ordinary reactions. |
| On threes | 8 | Slow, heavy, deliberate motion. |
| On fours | 6 | Very sparse; slow/held or background motion. |

Element-wise rates: a fast foreground effect can run on ones while a large slow object runs on twos — this steers the eye. **Crazy Rari does exactly this** (§2.2: bursts on ones, ordinary motion on twos, holds near-frozen) — it is the measured confirmation of the rule. Frames-between-keys is personality: 0–1 in-betweens = violent snap; 2–4 = sharp, alert; 5–8 = casual; 9+ = slow, heavy.

### 3.8 Lock the head per run; one locked framing per beat

- **Head lock (flow-diagnosis defect 1):** head jumps **9–48px/frame at 320 scale in EVERY run**, template-match **<0.5 in up to 90% of frames**. Fix: **ONE head drawing per run, body drawn around it**; gate = match **≥0.9**, jump **≤3px**. The Grease Pencil overlay on the good flat sheet is the registration check (owner's Grease Pencil law). A rotoscoped head never jumps — the filmed head is continuous. A jumping head is the single fastest way to break the rotoscoped feel.
- **Framing lock (flow-diagnosis defect):** **50+ framing pops ≥24px bbox change inside runs**. Fix: one locked framing per beat, called in the frame map; a framing change is a new shot with a CUT TO. Crazy Rari never pops framing inside a shot — it cuts to a new angle instead. Same rule.
- **Backgrounds rest when the camera is still:** our sword clip's corner change was **43.18/frame vs 7.77 real anime (5.5×)** — the background never stopped moving. Crazy Rari's holds are truly frozen (mean diff 0.02 in the frozen holds). Rule: **background moves on purpose (camera + living environment), never by accident (jitter).** When the camera is still, the background is STILL.

### 3.9 Camera as the rotoscoping partner (camera mapping, brief — thread 4 owns the detail)

The One Piece OP grammar (verified from shot-by-shot OP descriptions, V4/V5 §1.11): walk in one by one in join order; individual pose + face close-up + name in join order; a feet pan that stops on the leader and zooms up; the camera swirls around the leader; the cast runs together with one member falling behind. The ufotable method (§1.4): previs in Blender → virtual camera move → hand-drawn keys over the CG layout. For Dream Girl this means Change 9 from the V4/V5 report: build the layout in Blender as a previs, move **one continuous camera move** through it (slow push-in or gentle arc — not a cut), place the 2D entrance drawings over the layout. First test: the 000D v2 orbit method applied to the finale layout.

### 3.10 Which cuts need which technique

| Cut / scene | Status (per cut-tracker / brief) | Rotoscoping-feel technique needed |
|---|---|---|
| **000A** (diary open) | v6 approved, safe | Timing chart first; slow push-in on the diary (camera mapping); eyes close-up as the signature shot (Crazy Rari ends on Rari's eyes — 000A needs its own); anticipation 2–3f on the diary opening; hold ≥12f on the diary page with a 2f blink. One ordered change = one change — do not re-cut. |
| **000B** (room/kitchen scenes) | v2 rendering (satsuei — do not touch) | Living background (steam, light flicker, camera drift) — the cut where the background-movement bar matters most; action beats burst on ones, reaction beats hold; overhead/God's-eye geography shot for any tangle/fight beat (the t40 overhead is the model). |
| **000C** | v3 merged, strong | Already strong; shrug beat stays. Next pass only: one living background element; secondary motion in the shrug's settle (hair 1–4f late). |
| **000D** (Tammy's room) | v1 merged | The room pan → **orbit** the owner ordered (camera-mapped room is the tool); room fully dressed before characters enter; slow continuous camera move, not cuts, inside the pan. |
| **000E** (eye scenes) | v1 approved, strongest cut | Keep it — it IS the eyes-close-up bar. Add only: 2f blink inside the eye holds; hold ≥12f. |
| **000F** (title card) | v1 approved | Keep it. |
| **Ozzie v3** (transformation Z1/Z2/Z3) | Approved, version of record | Transformation **bursts on ones** (24 dps at the peak), then **HOLD on the finished zombie** ≥12f; 1–2 smear drawings on the drop-in/lunge right before arrival; ooze drips and pools as the signature effect (feathers' equivalent); impact frame (1–2f flash) at the landing. |
| **Montray v3** (skate scene) | Rendering — do not touch | Street moves past him (parallax + camera); tricks burst on ones, landings hold ≥12f with board/shoe settle 4–6f; anticipation 2–3f crouch before each trick (the crouch is the weight — without it a trick reads as a float). |
| **Quezada shugorei beats** (incl. video-ramp v1, owner grade V4) | V4 clip landed | Secondary motion is the gap: shugorei clip measured 76.1% pixel-frozen holds — add hair/dread follow-through 1–4f late, decaying 3→2→1→0px, + 2f blink; shugorei light floods the room like a muzzle flash (satsuei colour bounce) when Ara manifests. |
| **CUT 101** (Quezada, morning; mirror point) | v3 landed; v4 real drawings OWED — 8 genga keys + ~148 douga, branch `cuts/cut101-v4` NOT merged | The v4 douga set is where the full curve is built from scratch: timing chart per beat BEFORE the 148 drawings; anticipation 2–3f + overshoot 1f + settle 4–6f on every move; head locked per run (gate ≥0.9 / ≤3px); shugorei manifestation floods the room like a muzzle flash; camera moves (one continuous move, not cuts). This is the show's V4+ proof cut. |
| **Poster finale** (intro assembly) | v1 = V3 edition | All eleven V4/V5 changes; the four One Piece grammar pieces it lacks: individual pose + face close-up per character in join order, feet pan → zoom up to Tammy, camera swirl around her, cast running together with one falling behind. Fix the logo pop as a decision: hold the framing, or cut on a beat with a 1–2f flash. |
| **Character beats (Tammy / Janae / Valerie)** | Sheets approved/locked | Tammy: head lock per run (her chibi drift was a registration failure). Janae: buckle sparkle used as an **impact** (1–2f flash), not decoration. Valerie: fang/mouth as the face focus in every head panel; secondary motion in her hair in holds. |
| **Outro (V5, later)** | Planned, not built | Opposite grammar: ONE continuous slow camera move over the whole 90s (slow zoom-in like One Piece "Memories" or zoom-out like "Dear sunrise"), characters appear one by one slowly, holds ≥12f everywhere. No fast entrances, no smears, no impact frames, no swirl. |

---

## 4. THE ROTOSCOPED-FEEL CHECKLIST (GATEABLE)

A cut has the rotoscoped feel when ALL of these measure true — this is the gate the sakkan check runs:

1. Timing chart exists in the frame map before any grid (anticipation / travel / overshoot / settle / hold + camera call + locked framing).
2. Every entrance/action has anticipation 2–3f + overshoot 1f (+5–10%) + settle 4–6f + hold ≥12f.
3. Spacing is eased (1,2,3,3,2,1 or 33/25/17/12/8/4%) — **never linear on a character**.
4. Energy per beat is a bell curve: rises **≥30% to peak**, falls **≥30% to end**.
5. Fast moves have 1–2 smear drawings right before arrival; slow walks have none.
6. Holds are alive, not frozen: hair/dreads 1–4f late, decay 3→2→1→0px, + 2f blink; true-hold share near real anime's 35%, not our 76% frozen.
7. Head locked per run: template-match **≥0.9**, jump **≤3px**.
8. One locked framing per beat; framing change = new shot with a CUT (or a 1–2f flash marking the cut).
9. Framerate modulates inside the cut: ones at peaks, twos default, threes/fours in holds — never flat.
10. Background moves on purpose (camera + living elements) and is **still** when the camera is still.
11. One bold angle per cut (POV / overhead / Dutch / extreme close-up of the eyes).
12. One signature effect used as an impact, and the aftermath staged (debris, floor, standing-over shot).

---

## 5. WHAT DREAM GIRL IS MISSING vs THE ROTOSCOPED FEEL — CONCRETELY

Not "more realism." These, in priority order:

1. **No timing charts (0 cuts).** The flow-diagnosis root cause stands: cells are drawn with no plan above the cell — no shot plan, no timestamps, no camera call. Rotoscoping gets timing from the performance; we get it from nowhere unless the chart is written first. **Fix: a timing chart per entrance/action in the frame map before any grid, starting with CUT 101 v4 (the 148 douga drawings must not start without it) and the finale v3.**
2. **No anticipation, no overshoot, no settle on any entrance.** Our v1 entrances have travel + hold only. A slide that stops dead reads as V3. **Fix: 2–3f counter-move + 1f overshoot (+5–10%) + 4–6f settle on every entrance — 1–2 new drawings per entrance. First: finale v2's two fixed entrances (zombie + Tammy), then all seven.**
3. **Linear spacing in assembly.** Same 12 drawings, machine feel. **Fix: ease the assembly interpolation (1,2,3,3,2,1 / 33/25/17/12/8/4%) — 0 new drawings, code change, applies to every entrance immediately including the five already-good ones.**
4. **Holds are 76.1% pixel-frozen (shugorei clip) vs 35.3% real anime.** Everything stops at once. **Fix: 2–4 follow-through drawings per character per hold (hair/dreads 1–4f late, decay 3→2→1→0px) + 2f blink. First: Quezada's dreads, Ozzie's dreads, Tammy's blue hair, Janae's long hair, Boochie's curls — in that order.**
5. **Head never anchors: jumps 9–48px/frame, match <0.5 in up to 90% of frames.** A rotoscoped head never jumps. **Fix: one head drawing per run, body drawn around it; gate match ≥0.9 / jump ≤3px; Grease Pencil overlay check. First: Tammy's entrance (chibi drift) and Quezada's dreads snap D05→D06.**
6. **No smear frames on fast moves.** Ozzie's drop-in, the zombie lunge, Tammy's run-in have clean drawings with gaps between them — they read as teleports. **Fix: 1–2 smear drawings (up to 3× stretch) right before arrival on fast entrances only. Do not smear the slow walks.**
7. **Flat 12 dps with no bursts and no holds.** Our cuts run a flat 12 dps; Crazy Rari runs 20–24/s in bursts and 0–5/s in holds (measured §2.2). **Fix: action beats on ones (Ozzie Z1/Z2/Z3 transformation, Quezada shugorei beats, Montray tricks), reaction beats held (0–5 dps). The average stays ~12 dps; the SHAPE changes.**
8. **Framing pops inside runs (50+ pops ≥24px) + the logo pop (frame 273→274).** Crazy Rari never pops framing inside a shot — it cuts. **Fix: one locked framing per beat; logo ending either holds the framing or cuts on a beat with a 1–2f white flash. Pick one; do not leave it unmarked.**
9. **Background never rests (corner change 43.18 vs 7.77 real, 5.5×) — and, separately, backgrounds in our cuts are often static flat rooms with nothing living in them.** Two defects, one rule: background moves on purpose (camera + 1–2 living elements: steam, dust, light flicker, city lights) and is still when the camera is still. **Fix per cut: 000B v2 (steam/light flicker/camera drift), 000D (camera-mapped room + orbit), Montray v3 (street parallax).**
10. **No bold angles per cut.** Our cuts are mostly medium/wide with a locked frame; Crazy Rari uses ~10 angles in 97s. **Fix: a shot list before drawing, at least one bold angle per cut — POV, overhead, Dutch tilt, or extreme close-up of the eyes. 000A needs a POV + eyes close-up; 000B needs an overhead + a low angle.**
11. **No camera-mapped space under the movement (except the 000D room lane).** The "camera mapping" half of the owner's phrase. **Fix: Blender previs → one continuous camera move → 2D drawings over the layout (V4/V5 Change 9), finale v3 first test.**
12. **CUT 101 v4 is the proving ground and it is not started.** 8 genga keys + ~148 douga owed, branch `cuts/cut101-v4` unmerged. If the full curve (chart → anticipation → overshoot → settle → living holds → locked head) is built there first, it becomes the template every other cut copies. If it is built the old way (cells with no chart), the rotoscoped feel stays out of reach for another cycle.

**What we should NOT copy from Crazy Rari:** its holds (near-frozen with AI shimmer, no secondary motion — ours must be better); its lack of anticipation (actions starting with cuts instead of wind-ups — ours must have wind-ups); its anatomy drift between shots (the duck's form shifts subtly — our likeness locks exist precisely to prevent this); its fake brand text / garbled small text (AI tells the audience forgives because the shots are good — our shots must be good without the tells).

---

## 6. SOURCES (title + URL each)

### Rotoscoping — history and technique
1. **Rotoscoping — Wikipedia** — https://en.m.wikipedia.org/wiki/Rotoscoped#See_also (also https://en.wikipedia.org/w/index.php?title=Rotoscoping&oldid=1368842578) — definition, Fleischer 1915 invention, patent expiry 1934, Bakshi's films and the $50,000 *Wizards* budget refusal.
2. **What is Rotoscoping: Concept, History and Application — VideoProc** — https://www.videoproc.com/resource/rotoscoping.htm — Koko the Clown / Dave Fleischer, patent 1915, rostrum-camera projector onto glass easel, Rotoshop/interpolated rotoscoping 1997.
3. **What is Rotoscoping: Complete Guide — Boris FX** — https://borisfx.com/blog/what-is-rotoscoping-complete-guide/ — Fleischer 1915, *Snow White* (1937) and *Gulliver's Travels* (1939) as first features, Sabiston/Rotoshop mid-90s, Linklater first to use digital rotoscoping for a live-action feature.
4. **What Is Rotoscoping? From Max Fleischer to A Scanner Darkly — FilmDaft** — https://filmdaft.com/what-is-rotoscope-animation-definition-history-modern-use/ — Fleischer 1915/patent 1917, Stereoptical Process (3D model set behind cels), Disney *Snow White*/*Pinocchio*/*Cinderella*, Rotoshop 1997 (artist draws keyframes, software fills in-betweens), *A Scanner Darkly* scramble suit.
5. **The Art of Roto: 2011 — fxguide** — https://www.fxguide.com/fxfeatured/the-art-of-roto-2011/ — Fleischer's 1920 NYT interview, rotoscope patented 1917, Koko/Betty Boop/Popeye.
6. **How Rotoscoping Blends Live Action And Animation — Binus University** — https://binus.ac.id/bandung/dkv/2025/11/04/how-rotoscoping-blends-live-action-and-animation/ — glass-topped workstation, projector under glass, trace frame by frame; Disney use.
7. **Max Fleischer — Encyclopedia.com** — https://www.encyclopedia.com/history/encyclopedias-almanacs-transcripts-and-maps/max-fleischer — patent 1917, "frustration with cel animation, which didn't allow a realistic enough product," Dave's positions traced frame by frame.

### Bakshi
8. **Ralph Bakshi — All The Tropes** — https://allthetropes.org/wiki/Ralph_Bakshi — rotoscoping on *American Pop* and *Lord of the Rings*; Bakshi regretted it.
9. **Ralph Bakshi (Creator) — TV Tropes** — https://tvtropes.org/pmwiki/pmwiki.php/Creator/RalphBakshi — rotoscoping as "an uncreative dead end," fallen back on for shoestring budgets, retiring veterans, unskilled new hires.
10. **Will's Core Canon: The Beautiful, Experimental and Visceral Nature of Ralph Bakshi's 'American Pop' — International Policy Digest** — https://intpolicydigest.org/will-s-core-canon-the-beautiful-experimental-and-visceral-nature-of-ralph-bakshi-s-american-pop/ — *Wizards* battle sequences, rotoscoping + live-action footage + still paintings, "fluid movement of the revolutionary rotoscoping method."
11. **A Genius Director Made the Animated Lord of the Rings, But His Other Fantasy Film Is Even Better — CBR** — https://www.cbr.com/ralph-bakshi-wizards-better-than-animated-lord-of-the-rings/?utm_source=syndication — rotoscoped images "move like real people but look impressionistic and bizarre"; Nazi propaganda footage traced in *Wizards*.
12. **American Pop Production Cels — Heritage Auctions** — https://comics.ha.com/itm/animation-art/production-cel/american-pop-production-cels-group-of-2-ralph-bakshi-columbia-1981-/a/322210-47244.s?ic16=ViewItem-BrowseTabs-Auction-Archive-ThisAuction-120115 — "Bakshi rotoscoped American Pop very much the same way as he did with Wizards (1977) and The Lord of the Rings (1978)."

### Linklater / Rotoshop
13. **Richard Linklater — Wikipedia** — https://en.wikipedia.org/wiki/Richard_Linklater — *Waking Life* and *A Scanner Darkly* shot and edited as live-action, then traced over with Sabiston's Rotoshop; "semi-real" quality praised by Ebert; rotoscoping as memory/subjectivity/paranoia tool.
14. **Rotoscoping: A Promising Art — Ceasefire Magazine** — https://ceasefiremagazine.co.uk/rotoscoping-promising-art/comment-page-1/ — "the movements... have not been created so much as recast"; Rotoshop interpolates midway points between hand-drawn frames.
15. **Undone's animation style has a polarizing history in film, TV and games — Polygon** — https://www.polygon.com/2019/9/23/20876266/undone-animation-style-movies-tv-shows-games-rotoscope/ — Rotoshop captures "all the rich nuances of performances, from the way Rosa Salazar moves her eyes to Bob Odenkirk's furrowed brow"; *A Scanner Darkly*'s "solid yet muddy look."
16. **The Trick That Made Animation Realistic: Watch a Short History of Rotoscoping — Open Culture** — https://www.openculture.com/2019/12/the-trick-that-made-animation-realistic-watch-a-short-history-of-rotoscoping.html — Vox "Hollywouldn't" mini-doc; Disney princesses traced from live action; phone face filters descend from the rotoscope.

### Uzumaki
17. **Uzumaki Spiraled Out of Control — Frederick Lantern** — https://fredericklantern.com/13749/archives/uzumaki-series-review/ — ep 1: mocap → 3D models → drew over each frame "in the exact position as the 3D renders"; eps 2–4 downgrade, static drawings with only mouths moving, DeMarco "screwed over" quote.
18. **Uzumaki Is A Spiral Into Disappointment — The Stuyvesant Spectator** — https://stuyspec.com/article/uzumaki-is-a-spiral-into-disappointment — ep 1 rotoscoping + CGI, "moved as fluidly as a live-action movie"; ep 2 abandoned the technique, 24 animation directors across nine studios, Nagahama absent from ep 2 credits; DeMarco's three options (air nothing / air ep 1 only / run all four "warts and all").
19. **Uzumaki Episode 2 Discussion — MyAnimeList forums** — https://myanimelist.net/forum/?show=30&topicid=2182781 — "they rotoscope from amateur 3d animation instead of live action humans"; ep 1 vs ep 2 quality drop; studio change (Fugaku ep 1, Akatsuki ep 2).

### Rotoscoping vs mocap vs AI
20. **Using Motion Capture as Reference or Straight out of the Box — 1Library** — https://1library.net/article/using-motion-capture-reference-straight-box.q78ejvoz — mocap "delivers the basic elements of weight and timing with a foundation grounded in real-world physics"; rotocapture vs rotoscoping (2D plate vs 3D data; roto limited to one perspective); Thomas & Johnston ch. 13 "The Uses of Live Action."
21. **Rotoscope Animation and How AI Mocap Replaced It — Viggle** — https://a93kx7d2fmq8l.viggle.ai/blog/rotoscope-animation — "Rotoscoping captures how a performance looks, one frame at a time, while motion capture captures how it moves, all at once"; 1 second = 24 traced frames; lines must stay steady or the animation jitters and boils.
22. **Rotoscoping — Vectree** — https://vectree.io/pdf/c/rotoscoping — "Because the movement comes from a real body, rotoscoped motion has a sense of weight and timing that's hard to invent from scratch"; traced too literally → floaty/uncanny; 12–24 drawings per second.
23. **AI Anime Filter App Vs Professional Rotoscoping Tools — Alibaba Product Insights** — https://www.alibaba.com/product-insights/ai-anime-filter-app-vs-professional-rotoscoping-tools-for-indie-animators-on-tight-budgets.html — AI filters "cannot invent new poses, correct anatomical errors, or maintain consistent character design"; rotoscoping is authorial — "a character's eye blink timing, the weight shift in a walk cycle... all remain under your command."
24. **Image to Video AI: Complete Guide to Animating Stills in 2026 — BytePlus** — https://www.byteplus.com/en/topic/578434 — temporal diffusion models "calculate gravity, tissue elasticity... and human biomechanics directly within the latent space"; temporal coherence across 5–15s is "the primary benchmark separating production-grade models from novelty generators."
25. **Kling O1: Generate Perfect AI Video Clips In Seconds (2026 Guide) — NowADais** — https://www.nowadais.com/kling-o1-secrets-perfect-clips-in-seconds/ — Kling O1 (Kuaishou, launched Dec 1, 2025) claims "Chain of Thought" reasoning about physics/object permanence and >96% character consistency, "eliminating the shimmer and morphing effects that plague earlier AI video generators" — vendor claims, not measurements; included to show the direction AI is heading, not as a verified fact.

### Crazy Rari (the video studied)
26. **Crazy Rari — Showrunner TV ad, S1 E1 "Duck and Cover" (Facebook reel 1496142425753181, posted 2026-10-30)** — https://www.facebook.com/share/v/1AEKi6QE6Y/ — the exact video the owner sent. Local file: `~/workspace/_crazy-rari-study-20261113/fb-crazy-rari.mp4` (24,451,281 B).
27. **Crazy Rari show page — Showrunner Studio** — https://www.showrunnerstudio.com/app/show/41f8e085-bc41-4adf-8491-42562b928348 — 1 season, 32 episodes; S1 E1 "Duck and Cover", 2:15.
28. **Crazy Rari | Act 1 — YouTube** — https://youtube.com/watch?v=TpXRZZQChm4
29. **Crazy Rari Ep 1 — YouTube** — https://www.youtube.com/watch?v=ymuEe8fqEx4

### Our own prior research (read in full, on disk)
30. **V4/V5 Movement Research — How Real Anime Moves, and What We Change** — `~/workspace/_v4v5-movement-research-20261112/REPORT.md` (43,151 B) — the entrance curve (anticipation 2–3f / overshoot 1f +5–10% / settle 4–6f / hold ≥12f), ease spacing (1,2,3,3,2,1; 33/25/17/12/8/4%), smear frames (1–2f, 3× stretch), secondary motion (1–4f late, decay 3→2→1→0px), framerate modulation, One Piece OP grammar, ufotable satsuei/previs, and the flow-diagnosis numbers quoted in §3.
31. **Crazy Rari — The Quality Bar for Dream Girl** — `~/workspace/_crazy-rari-study-20261113/REPORT.md` (22,127 B) — measured 24.0fps, ~12.5 dps effective, bursts 20–24/s vs holds 0–5/s, ~46 cuts, edge/centre diff ratio 0.72, background moving in 89% of seconds; Blender rough → Sora 2 / Seedance 2.5 → Premiere + After Effects pipeline; Sora 2 shut down 2026-09-24.
32. **Dream Girl cut tracker** — `~/workspace/dream-girl/production/cut-tracker.md` — CUT 101 v4 status (8 genga keys + ~148 douga owed, branch `cuts/cut101-v4` unmerged), cut/part structure.
33. **Anime Timing Measurements** — `~/workspace/_anime-timing-measure-20261111/TIMING-MEASUREMENTS.md` — swirl 279f, zoom-punch 3f, eye snap-open 1f, head turn 5 drawings / 16f rotation.

---

## 7. FILES

- This report: `~/workspace/_living-worlds-study-20261113/thread2-rotoscoping/REPORT.md`
- Checkpoint: `~/workspace/_living-worlds-study-20261113/thread2-rotoscoping/CHECKPOINT.md`
- Measurement script: `~/workspace/_living-worlds-study-20261113/thread2-rotoscoping/measure_crazy_rari.py`
- Measurement output: `~/workspace/_living-worlds-study-20261113/thread2-rotoscoping/measure_output.txt`
- NOT staged to git (coordinator synthesizes all 5 threads and stages once, per brief).
- Nothing touched in the running lanes (Montray satsuei, 000B satsuei, guardian Blender renders) — read-only measurement only.

## 8. HONEST GAPS (do not guess these)

1. **Phase correlation is unreliable across cuts.** The median-shift table (§2.4) uses medians precisely because pairs crossing a hard cut return spurious 100–158px shifts. The "camera locked within shots" conclusion rests on the medians (0.00–1.57px in six clean windows), not on any single pair. A per-shot optical-flow pass would firm this up, but the conclusion is robust at the median level.
2. **Weight has no direct numeric measure in this session.** "The duck feels heavy" is assessed from staging/contact/aftermath (own-eyes) and from the absence of measurable overshoot/settle curves — not from a force or mass number, which the footage does not contain.
3. **Anticipation/overshoot/settle frame counts (2–3f / 1f / 4–6f) are professional timing-table rules** (Artemisia College et al., via the V4/V5 report), not counts measured from anime footage in this session — the V4/V5 report flags the same gap (§5.1–5.3). The Crazy Rari contribution is the negative finding: it has none of them, measurably.
4. **The flow-diagnosis numbers are quoted from the V4/V5 report's §4.3**, which read the diagnosis in full; the `docs/flow-diagnosis` branch itself was not re-read in this session (the branch checkout was not in scope for a read-only thread, and the numbers are fully cited there).
5. **Kling O1's physics/consistency claims (source 25) are vendor marketing**, included only to show where AI video is heading — not verified, not relied on.
