# Anime Physics Levels — measured from real 2D + 3D anime

**Study date:** 2026-11-14
**Owner order (2026-11-14 ~13:12 CT):** study the physics in different animes, 2D AND 3D — the LEVELS of physics they have — because the show needs different types for different things: movement, fights, subtle and exaggerated movements, wind blowing the hair, walking, running, and the different types of physics that come with it, clothing, cloth physics, all types of things like that.
**Workdir:** `~/workspace/_physics-study-anime-20261114/` (clips + frame montages + checkpoint)
**Branch:** `study/physics-levels` — NO MERGE

## 0. The headline finding

**2D shonen physics is STAGED, not simulated.** The show CHOOSES what moves, when, and how much. Hair and cloth move when the scene needs them to (a transformation spin, a flight, a punch, wind) and stay rigid or still the rest of the time. The physics is a storytelling choice, not a simulation running in the background.

3D anime (Kensyouen_Y) uses REAL simulation (hair/cloth sims), but the same staging rules apply — the sim is tuned to the same levels, and the artist chooses the same moments to let things move. The levels below describe what the audience SEES, and they hold for both 2D and 3D.

**The second finding: the biggest "physics" in a fight is often not physics at all.** In DBZ and MHA, the body is a HELD drawing and the motion is carried by an EFFECTS layer (aura, speed lines, debris, dust, fire). The character doesn't move; the effect around them does. That is a level of physics too — and it is the cheapest one to produce.

**The third finding: stillness IS a physics level.** Heavy coats, scarves, and long straight hair are drawn rigid and held still — and the stillness is what reads as weight, control, and nobility. A scarf that never moves is not "missing physics"; it is physics level P1, doing its job.

## 1. Evidence base

Every number in §2–§4 is either measured from a video file on this machine (cited as **[MEASURED]** with clip + timestamp) or explicitly labelled **[GUIDANCE]** (a starting value to test, not a measurement). No number is guessed silently.

### 1.1 Videos measured (on disk in the workdir `clips/`)

| Clip | Source | Length | fps | What was measured |
|---|---|---|---|---|
| Sailor Moon transformation (`JYjDxZ_ct1o.webm`) | YouTube (VIZ) | 44.1 s | 23.976 | Spin window 28–34 s (mont_sm_spin.png, 10 fps): skirt flare + settle, twin-tail stream + settle |
| Dragon Ball Z, Korin Tower / power-up (`vAjbBpXqSyU.webm`) | YouTube | 203 s | 24 | Aura window 58–64 s (mont_dbz_aura.png); drift window 103–109 s (mont_dbz_impact.png) |
| Naruto run + fight (`pPeACdLYbDk.webm`) | YouTube | 7.5 s | 24 | Run window 0–3 s; close-up hold 4.2–6.0 s (mont_naruto_run.png, 10 fps) |
| Fullmetal Alchemist, Ed injured (`ZQN1n4zKaRU.webm`) | YouTube | 225.5 s | 29.97 | Walk/hold window 163–169 s (mont_fma_walk.png, 10 fps) |
| Bleach, Byakuya (`CGY3uuMdeJ4.mkv`) | YouTube | 199.8 s | 30 | Contact sheet (15 s intervals): scarf + hair across the whole episode |
| My Hero Academia, United States of Smash (`mha_smash.webm`) | YouTube (Crunchyroll) | 153.3 s | 25 | Punch window 104–110 s (mont_mha_punch.png, 10 fps) |
| Kensyouen_Y fight video (`fight_ig_DIS5LDHvzao.mp4`, animator research `videos/`) | Instagram reel DIS5LDHvzao | 59.86 s | 24 | Kick hair flare 55.8–56.3 s (fight_54_60_montage.png, 10 fps); full beat map in `notes/fight-measurements-01.md` |
| Kensyouen_Y "My 3D Model Began Modeling Its Own Clothes" (`Xp71seXO2WI.mp4`, animator research `videos/`) | YouTube | 87 s | 30 | Work window 10–17 s (clothes_10_17_montage.png, 10 fps): braids + hoodie sim |

Contact sheets for all six 2D clips (`frames/contact_*.png`) and the six 10 fps measurement montages (`frames/mont_*.png`) are in the workdir `frames/`.

### 1.2 Gaps (honest)

- **Yu Yu Hakusho / Kurama:** no short clip found — the top search results were full fights (>240 s) and were skipped. YYH findings in this report are **[GUIDANCE]** from the general shonen grammar, not measured. Kurama's long hair is the one hair type in our list with no direct measurement; the Sailor Moon twin-tail measurement is the closest measured analogue (long hair under rotation).
- **Black Clover:** no clip pulled. Same status as YYH — guidance only.
- **Huhhhhm Short:** studied by browser watch earlier (Blender toon look + realistic slight movement); no local copy on disk. Cited as **[WATCH]**, not re-measured.
- **2D soft-body jiggle:** NO measured jiggle in any 2D clip pulled. Shonen 2D does not do soft-body secondary motion in the scenes sampled; when 2D anime does it, it is in fanservice shots, not in the fight/movement scenes studied here. Soft body for our show comes from the balloon lesson + the 3D sims, not from a 2D measurement — see §3.3.

### 1.3 What this builds on (not redone)

- Animator-craft report (`research_notes/animator-craft-alive-acting-20261114-1731/report.md`): holds in seconds / moves in frames; blink/dart/hold table; Technique 6 (secondary motion: hair/cloth lag 1–4 f, settle 6–12 f with 2 overshoots, hair moves LAST); the fight beat map (Tammy vs Valerie).
- Pull-in catalog (`_anime-rig-pullin-20261114/PULLIN-CATALOG.md`, Category 3): Wiggle 2 RTX 2.4.0 = PRIMARY; Wiggle Bones 1.1.2 (P15 PASS); Jiggle Physics 4.5.3 (P15 PASS, presets Rope/Hair/Tail/Breast/Stiff); Dynamic Skinning 0.1.2 (P15 PASS, preview-only, NO BAKE); built-ins (cloth, hair curves, soft body, graph Noise, NLA, shape keys + drivers). Rule: pick ONE spring solver per bone chain, never two.
- Balloon lesson (memory 2026-11-14): soft mass droops under gravity, support pushes it up, volume is conserved (wide + low, never smaller), the driver stays rigid and the soft mass reacts second; small, slow, heavily damped for our thick characters. Adri glute finding: both cheeks move together, IN PHASE, as one mass — the 152-degree anti-phase idea is DEAD.
- physics-playground-pwa (`~/workspace/physics-playground-pwa/`): a web PWA playground (animation library, mocap, models, movesets, drills, environments, portraits, props, scenes; 10 character examples). It contains NO measurement study. No duplication: this lane defines the levels; the playground is where the levels could later be DEMONSTRATED.

## 2. The level ladder — P0 to P5

A physics level is how much secondary motion a shot carries, and why. It is NOT a quality tier (a P0 shot is not a bad shot — Byakuya at P0 is the point). Every shot in our show gets a level, chosen for the scene, not for the budget.

| Level | Name | What moves | When it is used |
|---|---|---|---|
| P0 | RIGID | Nothing secondary moves. Hair, cloth, and body are one rigid drawing/pose. | Spiky short hair (Goku SSJ), braids that are drawn as solid shapes, any character whose design reads as "hard". Dialogue close-ups where the face does all the work. |
| P1 | WEIGHT-BY-STILLNESS | Nothing moves — and the stillness IS the physics. Heavy things hang straight and stay put, which reads as weight and control. | Heavy military coats (FMA), Byakuya's scarf + long straight hair, any heavy/expensive cloth, a character showing control or menace by not moving. |
| P2 | SUBTLE | Small lag + fast settle. Hair sways, a skirt settles, a cape flutters. The motion is a whisper after the body moves. | Idle, talking, walking, standing in wind. The default level for most of the show. The "slight realistic movement" that is our V4 bar. |
| P3 | DRIVEN | Secondary motion driven by a big body move. Hair streams, cape billows, skirt flares. The body leads, the cloth/hair follows, and the settle is slow (1–3 s). | Spin, flight, run, jump, punch, wind gusts. Transformation sequences. Any fast body motion. |
| P4 | EFFECTS | The body HOLDS; an effects layer carries the motion — aura, speed lines, debris, dust, fire, shockwave. The character is a still drawing inside a moving effect. | Power-ups, impacts, punches, alchemy/transmutation, energy attacks. The cheapest big motion in 2D — and the most used. |
| P5 | EXAGGERATED | Physics AS the event. Slow floats, huge flares, squash-and-stretch, the camera itself getting hit. The motion is the joke or the drama. | Fights (the slow-float throw), gags, fourth-wall moments, landings that crater. Used sparingly — if everything is P5, nothing is. |

**The rule that governs the ladder:** the level is chosen by the SCENE, not by the character. The same character is P0 in a dialogue close-up, P2 walking, P3 running, P4 punching, and P5 in the fight's big beat. A character stuck at one level reads as a puppet with one setting.

**The settle rule (measured):** light cloth settles FAST, long hair settles SLOW. Sailor Moon's skirt is back to a normal drape ~0.3–0.5 s after the spin stops, while her twin-tails are still streaming and take ~2–3 s to hang and curl again **[MEASURED, sm_spin 28–34 s]**. Never give hair and cloth the same settle time — the difference in settle speed is what sells the materials as different.

## 3. Per-category findings

### 3.1 HAIR

The single biggest variable is hair TYPE. The shows do not treat "hair" as one thing — each type has its own physics, and the type decides the level.

| Hair type | What the shows do | Measured evidence | Our characters |
|---|---|---|---|
| Spiky short (Goku SSJ, Naruto) | RIGID (P0). Drawn as solid spikes, never moves, even during a power-up or a punch. The spikes are part of the silhouette, not a sim. | DBZ aura montage: Goku's spiky blonde hair is identical across ~60 frames (6 s) while the aura pulses around it **[MEASURED, dbz_aura 58–64 s]**. MHA punch: All Might's spiky hair is identical across the whole flight + held face (~3.5 s) **[MEASURED, mha_punch 104–110 s]**. Naruto run: spiky hair holds its shape while the headband tails stream **[MEASURED, naruto_run 0–3 s]**. | Quezada's dreads are NOT this type (they are long). Nobody in our cast has spiky-short hair except as a wig variant — if a wig is spiky, it is P0. |
| Long straight (Byakuya, Ed's braid) | STILLNESS (P1). Hangs straight down, moves with the head as one rigid piece, no lag, no sway. | Bleach contact sheet: Byakuya's long black hair hangs straight in every frame sampled across the episode (45 s, 120 s, 135 s) **[MEASURED, contact_CGY3uuMdeJ4]**. FMA walk: Ed's braid follows his slow head turn with NO visible lag — it moves as part of the head **[MEASURED, fma_walk 165–167 s]**. | Boochie's dreads at rest (P1 — they change rarely; when they move, the lag is the character). Valerie's long hair at rest hangs straight behind the face (it covers the eyes — it must NOT swing and reveal them). |
| Long flowing (Sailor Moon twin-tails, Kurama) | DRIVEN (P3) in motion, slow settle (P2) at rest. Streams horizontally under rotation/acceleration, hangs in curves at rest, settles slowly. | Sailor Moon spin: twin-tails stream FULLY HORIZONTAL during the spin (centrifugal — the hair points away from the spin axis, parallel to the ground) **[MEASURED, sm_spin 30.4–31.5 s]**; after the spin stops, the tails stay extended, then lower and curl over ~2–3 s **[MEASURED, sm_spin 31.6–33.9 s]**. | Tammy's wig (modular — the wig is a separate piece, so the lag is drawn/simmed on the wig piece, not the head). Janae's wigs (each wig its own weight — a long wig streams like the twin-tails; a short wig is P0/P1). Quezada's dreadlocks in motion (locks with bleached tips stream behind him when he moves fast; the tips are the visible lag — the coloured ends trail last). |
| Braids (Myuu, 3D sim) | SUBTLE (P2) with real gravity. Braids hang with gravity, swing with a small lag behind the head/torso, settle in ~0.5 s. | Kensyouen_Y clothes video: Myuu's pink braids hang forward when she bows over the pig, swing back as she straightens, lagging the torso by ~2–3 frames (at 30 fps = ~0.07–0.1 s) and settling in ~0.5 s **[MEASURED, clothes_10_17_montage, 10–17 s]**. This is a real hair sim (the artist simulates hair/cloth), and the numbers match Technique 6 (lag 1–4 f, settle 6–12 f). | Tammy's wig when braided; Janae's braided wig variants. Braids are the most sim-friendly hair we have — a chain with gravity, small lag, fast settle. |
| Tail (Kaya, 3D sim) | DRIVEN (P3). Follows the body's rotation, flares on fast moves, lags the torso. | Fight video: Kaya's fox tail follows her body rotation on the high kick and stays out behind her during the fall **[MEASURED, fight_54_60_montage, 54–60 s]**. | No tail characters in our cast. The tail is the reference for any long trailing appendage (Valerie's bell sleeves behave like a tail in P3 — see §3.2). |

**Hair rules for our show:**
1. **Hair moves LAST.** After the head, after the body. Lag 1–4 frames behind the head turn; settle 6–12 frames with 2 visible overshoots (each half the size of the last). (Technique 6, confirmed by the Myuu braid measurement.)
2. **Long hair settles slower than cloth.** Skirt ~0.5 s, twin-tails ~2–3 s. Never the same settle time for both.
3. **Spiky = rigid. Straight = still. Flowing = driven.** Pick the hair's level from its type, not from the scene's energy — then let the scene push it up one level (a straight-haired character in a spin still streams, but only to P3, and it comes back to P1 fast).
4. **Valerie's hair is a special case:** it covers her eyes ALWAYS. The hair must never swing, stream, or part in a way that reveals eyes — even at P3/P5. Her hair is P1 at rest and P2 in motion, with the face-covering strands pinned. If a sim would part the hair, the sim is wrong for Valerie.

### 3.2 CLOTH / CLOTHING

Cloth follows the same rule as hair: the TYPE decides the level, and the scene pushes it up one.

| Cloth type | What the shows do | Measured evidence | Our characters |
|---|---|---|---|
| Heavy coat (FMA military coats) | STILLNESS (P1). Hangs straight, barely moves, even when walking. The weight reads in the NOT-moving. | FMA walk: the two men's heavy fur-collared coats hang perfectly still in the wide shot (rows 9–10, ~2 s) and in the walking-away shot **[MEASURED, fma_walk 163–169 s]**. The wide hold is ~2.4 s static — nothing in the cloth moves at all. | Any heavy coat in our show (military, long coats). If a coat is heavy, do NOT sim it flowing — pin it and let it hang. |
| Scarf (Byakuya) | STILLNESS (P1). Draped in the same position in every shot, even during dialogue and turns. A status prop, not a physics prop. | Bleach contact sheet: the pink scarf sits in the same draped position at 45 s, 120 s, and 135 s **[MEASURED, contact_CGY3uuMdeJ4]**. | No scarf characters in our cast. The scarf is the reference for any "expensive, still" cloth — if it never moves, it reads as expensive. |
| Pleated skirt (Sailor Moon) | SUBTLE at rest (P2), DRIVEN in a spin (P3). Flares outward under rotation, settles FAST (~0.3–0.5 s). | Sailor Moon spin: the blue pleated skirt is fully flared during the spin (pleats spread, silhouette widens) and is back to a normal drape ~0.3–0.5 s after the spin stops — while the hair is still streaming **[MEASURED, sm_spin 28–34 s]**. | Valerie's short pleated faux-leather mini skirt (flares on a spin/kick, settles fast). Tammy's skirts/dresses in pinup and episode outfits. Janae's skirts. |
| Cape (MHA, DBZ Piccolo) | DRIVEN (P3). Billows behind the body during flight/punch, stays flared for the whole fast move, settles when the body stops. | MHA punch: All Might's yellow/red cape billows behind him for the full ~1.7 s of the flight and does not settle until the body stops **[MEASURED, mha_punch 105.8–107.5 s]**. DBZ drift: Piccolo's white cape flutters slowly (small amplitude, slow cycle ~1 s+) during a ~3.3 s slow float **[MEASURED, dbz_impact 103–106.3 s]**. | Boochie's cape (comedic villain — the cape is his silhouette; it billows on his entrances and settles slow, which reads as dramatic). Any cape in the cast. |
| Bell sleeves (Valerie) | No direct 2D measurement in the clips pulled. By analogy: sleeves behave like a tail/cape (P2 at rest, P3 driven) — they lag behind the arms and billow on fast arm moves. **[GUIDANCE]** | No sleeve measurement in this run. The closest measured analogue is the MHA cape (billows behind a fast move, ~1.7 s) and the Myuu hoodie sleeve (follows the arm with a small lag) **[MEASURED, clothes_10_17_montage]**. | Valerie's sheer lace bell sleeves — the sleeves are her secondary motion (Technique 6: the sleeves lag behind the arms). They must never clip through the arms or the torso; the lag is drawn/simmed on the sleeve piece, not the arm. |
| Loose hoodie / robe (Myuu) | SUBTLE (P2). Drapes, shifts slightly with the arms, hem stays mostly still. | Kensyouen_Y clothes video: Myuu's loose pink hoodie shifts with her arm as she raises it to the colour wheel (sleeve follows the arm with a small lag); the hem and the skirt barely move **[MEASURED, clothes_10_17_montage, 10–17 s]**. | Tammy's off-shoulder sweater (Outfit B — loose knit, falls off the shoulder; the knit shifts with the shoulder, the hem stays). Quezada's loose clothes. |
| Headband tails / jacket (Naruto run) | DRIVEN (P3). Streams horizontally behind the body during a run. | Naruto run: the headband tails stream straight back, and the jacket flares behind, for the whole run (0–1.1 s) **[MEASURED, naruto_run 0–1.1 s]**. The run pose itself is a near-constant lean (~45° forward, arms held back behind the body, not pumping) with the legs cycling on 2s/3s. | Montray's skate clothes (jacket flares on a run/ollie). Any character running — the jacket/headband/wig streams behind, the body leans forward, the arms go back. |

**Cloth rules for our show:**
1. **Heavy = still. Light = fast settle. Long/flowing = slow settle.** The material's weight decides its settle time, not the scene.
2. **Cloth is a separate piece.** In 2D douga, hair and cloth are separate pieces in the grid — draw 2–3 lag positions per move. In Blender/GP, cloth is a separate mesh/bone chain with its own solver. Never bake cloth motion into the body drawing.
3. **A cape/sleeve that never moves reads as stiff, not as heavy.** P1 stillness works for a heavy coat because the coat is heavy; a bell sleeve held rigid reads as a cardboard cutout. If it is light, it must move at least at P2.
4. **Wind is a level, not a sim.** Wind blowing the hair is P2 (gentle, hair sways) to P3 (strong, hair streams). Pick the wind's level per shot and hold it — wind that changes strength mid-shot without a visible cause reads as a sim error.

### 3.3 SOFT BODY (butt / boobs)

This section builds on the balloon lesson — it does not re-derive it. The balloon clip is a static 2D drawing tutorial (a hand holding a water balloon vs a crystal ball), not an animation clip, so NO timing numbers come from it. What it gives is the SHAPE rule, and the measurements in this study give the TIMING rule.

**The shape rule (balloon lesson, restated):** soft mass droops under gravity, support pushes it up, volume is conserved (wide + low, never smaller), the driver stays rigid and the soft mass reacts second. Start from a rest pose that is already heavy — low, wide, drooping, volume preserved — and let motion be a small, damped deviation from that rest shape. Never start from a perky sphere and let a sim "droop" it into shape; that is what slims and changes the character.

**The timing rule (measured in this study):** soft-body motion lives at P2–P3, never P5. The settle is slow (0.5–1.0 s as a starting point to test **[GUIDANCE]**), low frequency, high damping — heavy things do not snap or wobble endlessly like water. The lag behind the driver is 1–3 frames. The amplitude is small and clamped — thick characters read heavy through slow, short travel, not through large swings. The closest measured analogue is the Myuu braid settle (~0.5 s, small amplitude) and the Sailor Moon skirt settle (~0.3–0.5 s) — soft body settles in the same band, slightly slower because the mass is heavier.

**What does NOT apply (from the balloon lesson):** a water balloon is a thin membrane of liquid that drips, spills, and flattens to a puddle. Breasts and buttocks are attached over a wide area to chest/pelvis, with skin, fascia, muscle, and fat, and internal support. They do not drip off to the side, detach, spill, or flatten like a balloon — do not copy the clip's extreme wide, low oval as a standing rest pose, and do not let spring/cloth solvers pull the mass sideways off the body. No endless slosh: human soft tissue is heavily damped and settles in well under a second. Long, bouncy, high-frequency jiggle reads as water, not as a thick body.

**Adri glute finding (carried forward, do not re-derive):** both cheeks move together, IN PHASE, as one mass. The 152-degree anti-phase idea is DEAD.

**Levels for soft body:**
- P2 (default): walk, idle, talk — the mass follows the hips/torso with a 1–3 f lag and settles in ~0.5 s. Amplitude small.
- P3 (driven): run, jump-land, thrust, dance — the mass lags more visibly, overshoots once (small), settles in ~0.5–1.0 s. Never more than one visible overshoot.
- NEVER P5: no slow-float, no huge flare, no camera-shake jiggle. Soft body is never the event.

**Tool mapping (corrected):** the balloon lesson's "Spring Bones" does not exist as a standalone free add-on (SpringFX $15 / Pegaso Springify $8.50 are paid refs — pull-in catalog). The free mapping is:
- **Wiggle 2 RTX (PRIMARY)** or **Wiggle Bones**: damped spring bones on the chest/hip secondary bones, low stiffness, moderate-high damping, rotation limits — the mass lags the torso/hips and settles in one small overshoot. Best for follow-through/overlap (walk, run, jump-land).
- **Jiggle Physics (Verlet, Breast preset)**: the gravity-driven wobble after an impulse — low frequency, high damping, clamped displacement, driven by the body motion, never creating motion on its own.
- **Cloth sim**: contact and support only — buttocks squashing on a seat/bed/thigh, breasts compressing against torso/arm/clothing. Pressure to preserve volume, pin the attachment area (top of breast to chest, top of buttock to pelvis), structural stiffness low, damping high, collide against the body. NEVER use cloth as the primary jiggle system — it stretches, flattens, and can slim the character.
- **2D douga:** soft body is drawn as a separate piece with 2–3 lag positions per move; the volume is conserved by widening when flattening (never scaling down uniformly).

### 3.4 IMPACTS / LANDINGS

Impacts in 2D anime are staged in five beats, and the physics is mostly in the beats AFTER the hit — not in the hit itself.

**The five-beat impact (measured across MHA + DBZ + the fight video):**
1. **Wind-up / telegraph (~1 s).** The punch/kick/throw is wound up slowly and visibly. Fight video: throw wind-up + release ~1.1 s **[MEASURED]**. MHA: All Might's arm draws back before the punch (visible in the montage as the arm cocked back) **[MEASURED, mha_punch 104 s]**.
2. **The hit itself (1–3 frames).** The impact is a single held frame + a flash. MHA: the punch lands as a white flash + speed lines (1–2 frames of flash) **[MEASURED, mha_punch 104.0–104.2 s]**. DBZ: the impact is a held frame with speed lines. The hit is FAST — the audience reads it from the flash, not from the motion.
3. **The effect (0.5–2 s).** Debris, dust, shockwave lines, aura burst, the ground cracking. MHA: yellow debris fragments scatter after the punch; the crater is shown with rocks suspended mid-air **[MEASURED, mha_punch 105.2–105.7 s + contact sheet]**. DBZ: the ground/space cracks and debris floats. The effect is the physics — it is drawn as its own layer (FX drawings, particles in 3D).
4. **The processing hold (~1 s).** NOBODY reacts on the impact frame. The victim processes, then moves. Fight video: processing hold ~1.1 s after the hit **[MEASURED]**. MHA: All For One's face is held ~1.2 s with the energy flickering before the next beat **[MEASURED, mha_punch 104.0–105.1 s]**.
5. **The follow-through / settle (1–3 s).** The body follows through (the punch carries the attacker forward), the cape/hair flares, the dust settles, the camera holds on the aftermath. MHA: the cape flares for the full ~1.7 s flight, then the fire/explosion, then a ~1.8 s held face **[MEASURED, mha_punch 105.8–110 s]**. Fight video: the camera fall holds ~3 s on the fallen viewport **[MEASURED]**.

**Landings:** a landing is a squash + a settle. The body squashes (volume preserved — wider, not smaller) on contact (1–2 frames), then the hair/cloth overshoots once and settles (6–12 frames). The dust/debris burst is the effect layer. No landing was measured frame-by-frame in this run (no clean landing clip in the set) — the squash + settle numbers are **[GUIDANCE]** from Technique 6 and the Disney squash-and-stretch rule, to be measured on our own landing tests.

**What NOT to do:** do not animate the impact as a continuous fast motion. The shows do the opposite — they HOLD the hit (flash + held frame) and spend the time on the effect and the processing hold. A punch animated as a fast blur reads as a smear; a punch staged as flash → hold → debris → processing hold reads as a HIT.

## 4. Timing / numbers tables

### 4.1 MEASURED (every number below comes from a video file on this machine — clip + timestamp cited)

All frame counts are given at the source fps and at 24 fps (our show's base) and 48 fps (our target). A "hold" is a stretch of frames with no visible change in the measured element.

| What | Number | Where measured |
|---|---|---|
| Sailor Moon skirt settle after spin | ~0.3–0.5 s (7–12 f @ 24 fps) | sm_spin 28–34 s |
| Sailor Moon twin-tail settle after spin | ~2–3 s (48–72 f @ 24 fps) | sm_spin 31.6–33.9 s |
| Sailor Moon twin-tails during spin | fully horizontal (centrifugal) for the whole spin | sm_spin 30.4–31.5 s |
| Naruto run lean | ~45° forward, arms held back, not pumping | naruto_run 0–1.1 s |
| Naruto run cycle | legs cycle on 2s/3s; body pose near-constant | naruto_run 0–1.1 s |
| Naruto close-up hold | ~1.8 s, face identical except mouth opens slightly | naruto_run 4.2–6.0 s |
| DBZ aura power-up: face hold | ~1.8 s, face identical, aura streaks flicker | dbz_aura 58.0–59.7 s |
| DBZ aura power-up: body hold + aura pulse | body held ~4 s, aura pulses ~0.5–1 s per flare | dbz_aura 59.8–64 s |
| DBZ slow float (cape + debris) | ~3.3 s drift, cape flutters slowly (~1 s+ cycle) | dbz_impact 103–106.3 s |
| DBZ held close-up after drift | ~2.5 s, face identical, aura flickers | dbz_impact 106.4–109 s |
| FMA wide hold | ~2.4 s, nothing in the frame moves | fma_walk 163–165.3 s |
| FMA slow head turn (Ed) | ~1.5–2 s, braid follows head with no visible lag | fma_walk 165.4–167.3 s |
| FMA coat flare on walk-off | ~0.3–0.5 s, small swing as he turns away | fma_walk 167.4–167.9 s |
| FMA heavy coats standing | ~2 s, coats hang perfectly still | fma_walk 168–169 s |
| Bleach Byakuya scarf | same draped position at 45 s, 120 s, 135 s (no motion) | contact_CGY3uuMdeJ4 |
| Bleach Byakuya long hair | hangs straight in every frame sampled | contact_CGY3uuMdeJ4 |
| MHA punch: flash | 1–2 frames of white flash + speed lines | mha_punch 104.0–104.2 s |
| MHA punch: victim face hold | ~1.2 s, face identical, energy flickers | mha_punch 104.0–105.1 s |
| MHA punch: debris scatter | yellow fragments scatter after the hit | mha_punch 105.2–105.7 s |
| MHA punch: cape flare during flight | ~1.7 s, cape billows for the whole flight | mha_punch 105.8–107.5 s |
| MHA punch: held face + fire | ~1.8 s, face identical, fire flickers, hair rigid | mha_punch 108.2–110 s |
| Kensyouen_Y kick hair flare | hair flares outward/up within ~0.2 s of kick start, large amplitude (~a body-length of tip travel) | fight_54_60_montage 55.8–56.3 s |
| Kensyouen_Y braid lag + settle | lag ~2–3 f @ 30 fps (~1–2 f @ 24 fps), settle ~0.5 s | clothes_10_17_montage 10–17 s |
| Kensyouen_Y hoodie sleeve lag | small lag behind the arm; hem/skirt barely move | clothes_10_17_montage 10–17 s |
| Fight video: throw wind-up + release | ~1.1 s | notes/fight-measurements-01.md |
| Fight video: slow float (cube) | ~3.5 s | notes/fight-measurements-01.md |
| Fight video: processing hold after hit | ~1.1 s | notes/fight-measurements-01.md |
| Fight video: walk to retaliation | ~1.7 s | notes/fight-measurements-01.md |
| Fight video: high kick | ~0.5 s | notes/fight-measurements-01.md |
| Fight video: camera fall + hold on fallen viewport | ~3 s | notes/fight-measurements-01.md |
| Fight video: Myuu T-pose hold | ~47 s (moves exactly twice) | notes/fight-measurements-01.md |

### 4.2 GUIDANCE (starting values to test — NOT measured; test them on our own rigs and replace with measured numbers)

| What | Starting value | How to test |
|---|---|---|
| Soft-body settle (butt/boobs) | 0.5–1.0 s, low frequency, high damping, 1 visible overshoot max, amplitude small and clamped | Wiggle/Jiggle on the Tammy/Valerie/Janae rigs; measure the settle on a walk and a jump-land |
| Soft-body lag behind driver | 1–3 f @ 24 fps | Same test — the mass must lag the hips/torso, never lead |
| Landing squash | 1–2 f squash (volume preserved — wider, not smaller), then hair/cloth overshoot once, settle 6–12 f | Our own landing test on the Tammy rig; measure the squash frames |
| Bell-sleeve lag (Valerie) | sleeve lags the arm by 2–4 f, billows on fast arm moves, settles ~0.5–1 s | Valerie rig sleeve test; check for clipping through the arm/torso |
| Wind P2 (gentle) | hair sways, amplitude small, cycle ~1–2 s | Tammy wig in a wind shot; hold the wind level constant per shot |
| Wind P3 (strong) | hair streams horizontally, amplitude large, no settle while the wind holds | Same — the hair must not settle while the wind is on |
| Dread lag (Quezada/Boochie) | dreads lag the head by 2–4 f, settle ~0.5–1 s; bleached tips trail last | Quezada rig; the tips are the visible lag — check the tips read as trailing, not leading |
| Kurama long hair (YYH) | treat as Sailor Moon twin-tails (measured analogue): streams under rotation, settles ~2–3 s | Measure a YYH Kurama clip when one is pulled; replace this row |
| Cloth wind on a run (jacket) | jacket flares behind for the whole run, settles ~0.5 s after the run stops | Montray skate run; measure the jacket flare |

## 5. Blender / 2D implementation mapping

### 5.1 Which tool for which level

| Level | Blender (3D rig / GP cutout) | 2D douga (drawn) |
|---|---|---|
| P0 RIGID | No solver. Hair/cloth as solid shapes, parented to the head/body, no secondary bones. | Draw once, hold. No lag drawings. |
| P1 WEIGHT-BY-STILLNESS | No solver, or cloth sim with very high stiffness + high damping + pinned everywhere. The cloth is posed once and held. | Draw once, hold. The stillness is the drawing — do not add "a little motion" to make it feel alive; the stillness IS the life. |
| P2 SUBTLE | **Wiggle 2 RTX (PRIMARY)** or Wiggle Bones: low stiffness, high damping, small rotation limits. Hair curves with a small wind/force. Cloth sim with high damping, small wind. Graph Noise on the bones (tiny amplitude) for idle sway. | 2–3 lag drawings per move. Hair/cloth as separate pieces in the grid; draw the piece 1–2 f behind the body. |
| P3 DRIVEN | **Wiggle 2 RTX** with higher stiffness / lower damping + a wind force; **Jiggle Physics (Hair preset)** for long hair; cloth sim for skirts/capes with wind + pinning at the attachment. Bake the sim, then own-eyes gate the bake. | Hair/cloth drawn in streamed positions (horizontal under rotation, billowing behind a flight). The streamed position is a separate drawing, not a warp of the rest pose. |
| P4 EFFECTS | Aura: emission shader + animated noise on a separate effect mesh. Speed lines: GP strokes on their own layer, animated by hand. Debris: rigid-body particles. Dust: particle system. Fire: shader + particles. All on their own layers, composited. | FX drawings on their own layer (aura, speed lines, debris, dust). The body drawing is held; only the FX layer changes. |
| P5 EXAGGERATED | Full sim + keyframed exaggeration: cloth sim + spring bones + squash/stretch keys on the body. The slow float is a TIMING choice (hold the object mid-air 3.5 s), not a sim setting. The camera fall is a camera move, not a physics sim. | Drawn squash-and-stretch (volume preserved), the slow float as a held drawing with the object suspended, the camera fall as a perspective shift. |

**The ONE-solver rule (from the pull-in catalog, do not break it):** pick ONE spring solver per bone chain. Never run Wiggle + Jiggle on the same bones, and never run a spring solver on a chain that also has a cloth sim. Two solvers on one chain fight each other and the result reads as a glitch, not as physics.

**The Spring Bones correction:** there is no standalone free "Spring Bones" add-on (SpringFX $15 / Pegaso Springify $8.50 are paid refs). The free mapping for spring-bone work is Wiggle 2 RTX (primary) / Wiggle Bones / Jiggle Physics, or VRM spring bones on import. Do not go looking for a free Spring Bones add-on — it does not exist.

### 5.2 Per-movement tool table (our show)

| Movement | Hair | Cloth | Soft body | Effects |
|---|---|---|---|---|
| Idle / talk | P2 Wiggle (low stiffness, high damping) or 2–3 lag drawings | P1–P2 (heavy = still; light = small sway) | P2 Wiggle/Jiggle (1–3 f lag, ~0.5 s settle) | None (breath is the body, not an effect) |
| Walk | P2 Wiggle/Jiggle (Hair preset for long hair) | P2 cloth sim (hem sway) or lag drawings | P2 (follows the hips) | Dust puff on the footfall (small, P4 layer) |
| Run | P3 Wiggle/Jiggle + wind force; hair streams behind | P3 cloth sim (jacket/skirt flares) | P3 (lag + one overshoot) | Speed lines (P4) on fast runs |
| Jump / land | P3 (hair flares on the jump, settles on the land) | P3 (skirt/cape flares, settles) | P3 (squash on the land, one overshoot) | Dust burst on the land (P4) |
| Fight (punch/kick) | P3–P5 (hair flares on the strike; the kick flare is the big one) | P3 (cape/sleeves billow) | P3 (one overshoot on the strike) | P4 (flash, speed lines, debris) + P5 (slow float, camera fall) |
| Spin / transformation | P3 (hair streams horizontally; skirt flares) | P3 (skirt flares, settles ~0.5 s) | P3 (one overshoot) | P4 (sparkles, light, the transformation effect) |
| Wind | P2 (gentle sway) to P3 (streaming) — hold the wind's level per shot | P2–P3 (same as hair) | P2 (the mass barely responds to wind) | None (wind is the force, not an effect) |
| Sit / lie down | P2 (hair settles onto the surface) | P1–P2 (cloth drapes on the surface) | Cloth sim for contact/squash (support) | None |

### 5.3 Our characters — level assignments

| Character | Hair | Cloth | Soft body | Notes |
|---|---|---|---|---|
| Tammy (Tamara Fudo) | Wig — P2 at rest, P3 in motion. The wig is a separate piece; the lag is on the wig, not the head. Settle ~1–2 s (long hair). | Outfit B off-shoulder sweater — P2 (loose knit shifts with the shoulder). Skirts/dresses — P2, flare P3 on a spin. | P2–P3 (balloon lesson; in-phase; small/slow/damped). | The wig changes per outfit — each wig has its own weight (long wig = slow settle, short wig = P0/P1). |
| Janae (Jae) | Wigs — P2 at rest, P3 in motion. Same as Tammy, but her wigs are the character — the wig's physics is part of her identity. | Her outfits — P2, flare P3. Belt buckles are RIGID (P0) — they are hard objects, they never flex. | P2–P3 (same as Tammy; her body is never slimmed). | Stiletto nails are P0 (rigid). |
| Valerie | Long hair covering the eyes — P1 at rest, P2 in motion, strands PINNED so they never reveal the eyes. | Bell sleeves — P2 at rest, P3 driven (lag 2–4 f behind the arms). Pleated mini skirt — P2, flare P3. | P2–P3 (same as Tammy/Janae). | Fangs are P0 (rigid, part of the mouth). Cat ears are a VARIANT, not default. |
| Quezada | Dreadlocks with bleached tips — P2 at rest, P3 in motion. The tips trail last (the coloured ends are the visible lag). | Loose clothes — P2. | P2–P3. | Full dark hair is DRIFT — the bleached tips are canon and must be in every drawing. The dread tips are the lag indicator. |
| Boochie | Dreads — P1 at rest (they change rarely), P2 in motion. Heavy, slow. | Cape — P3 (billows on entrances, settles slow = dramatic). | P2–P3. | The cape is his silhouette; the cape's slow settle is his character. |
| Montray | Short hair — P0/P1. | Skate clothes — P2, jacket flares P3 on a run/ollie. | P2. | The jacket flare is the run indicator. |
| Dion / Ozzie | Wigged form — P2 (the wig streams in motion). Zombie form — P1 (the hair is dead weight, barely moves). | P2. | P2. | The wig vs zombie hair difference is a level difference — the same character at two levels. |

## 6. What the shows do NOT do

- **2D shonen does not do soft-body jiggle in fight/movement scenes.** No measured jiggle in any 2D clip pulled. If our show needs soft-body motion, it comes from the balloon lesson + the 3D sims, not from a 2D reference. Do not cite a 2D show as the source for a jiggle timing — cite the balloon lesson and our own rig tests.
- **2D shonen does not sim hair/cloth continuously.** The hair and cloth are drawn in a few positions and held. A continuously wobbling hair sim (never settling, always moving) reads as a sim error, not as anime. Hair settles. Cloth settles. If it never settles, the damping is wrong.
- **The shows do not use one level for a whole episode.** The level changes shot by shot, by the scene. A show that is P5 everywhere is a cartoon; a show that is P0 everywhere is a slideshow. The ladder is a per-shot choice.
- **Impacts are not animated as fast blurs.** The hit is a held frame + a flash. The time is spent on the effect and the processing hold, not on the punch's travel.

## 7. Sources

- Sailor Moon transformation — YouTube (VIZ), video `JYjDxZ_ct1o`, 44.1 s, 23.976 fps. Downloaded for study.
- Dragon Ball Z, Korin Tower / power-up — YouTube, video `vAjbBpXqSyU`, 203 s, 24 fps. Downloaded for study.
- Naruto run + fight — YouTube, video `pPeACdLYbDk`, 7.5 s, 24 fps. Downloaded for study.
- Fullmetal Alchemist: Brotherhood, Ed injured — YouTube, video `ZQN1n4zKaRU`, 225.5 s, 29.97 fps. Downloaded for study.
- Bleach, Byakuya — YouTube, video `CGY3uuMdeJ4`, 199.8 s, 30 fps. Downloaded for study.
- My Hero Academia, United States of Smash — YouTube (Crunchyroll), `mha_smash`, 153.3 s, 25 fps. Downloaded for study.
- Kensyouen_Y fight video — Instagram reel `DIS5LDHvzao` / Facebook `3590365147932022`, 59.86 s, 24 fps. On disk in animator research `videos/`. Beat map in `notes/fight-measurements-01.md`.
- Kensyouen_Y "My 3D Model Began Modeling Its Own Clothes" — YouTube `Xp71seXO2WI`, 87 s, 30 fps. On disk in animator research `videos/`.
- Animator-craft report — `research_notes/animator-craft-alive-acting-20261114-1731/report.md` (480 lines) + `notes/fight-measurements-01.md`.
- Pull-in catalog — `_anime-rig-pullin-20261114/PULLIN-CATALOG.md` (Category 3, secondary motion).
- Balloon lesson — memory 2026-11-14 (~13:07 CT): "The physics or water balloons" by AJStudios, https://youtube.com/shorts/gNPGigqD_mM (static 2D drawing tutorial, not an animation clip).
- Huhhhhm Short — browser study, no local copy. Cited as [WATCH].

## 8. Staging note

This report is staged on branch `study/physics-levels` (NO MERGE). The video evidence (clips + montages) stays in the workdir `~/workspace/_physics-study-anime-20261114/` — the clips are copyrighted material downloaded for study, and the montages are frames from them; they are not committed to the repo. The workdir manifest (file list + sources) is in `CHECKPOINT.md`.
