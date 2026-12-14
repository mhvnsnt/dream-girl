# DREAM GIRL — PRODUCTION LINE V4+ (DESIGN DOC)
**Owner order 2026-11-14 ~10:00 CT:** get the production line and the studio ready for a V4/V5-level show all the way through. Base V4 at 80–90% of the running show; push V5/V6; try to break a V7 if there is one. V1/V2/V3 (and V4) moments exist ONLY for transitions and universe language.
**Status:** DESIGN (Steps 1–2 done: research + audit). Branch: `tools/production-line-v4` (NO MERGE).
**Sources:** `research/BAR-STUDY.md` (research lane 2026-11-14) + `audit/LINE-AUDIT.md` (audit lane 2026-11-14). Every number below is cited to one of those two, or marked UNMEASURED.

## 0. THE COUNTING RULE — DECIDED (this doc settles audit §0)

**The problem:** the standing V3 floor says "42+ drawings/sec", but every deliverable plays at a 24 fps master, and at 24 fps the maximum distinct exposures per second is 24 drawings/sec (on ones). 42 unique drawings/sec is physically impossible on this timeline. Both lanes flagged it independently. Until it is settled, no cut can pass or fail V4 on dps.

**The decision — DUAL-COUNT, master stays 24 fps:**
1. **Unique dps** = distinct new drawings per second of screen time, counted PER LAYER, at 24 fps playback. Hard cap 24 per layer. This is the conventional anime count (on ones = 24, twos = 12, threes = 8).
2. **Layer-summed drawings/sec** = the sum of unique drawings across all layers in the same second (body + hair/cloth secondary + FX + BG animation). This is what the "42" counts.
3. **V3 floor, restated measurably:** unique body dps ≥12 sustained in action (≥8 dialogue/acting), faces held, likeness locked, no flicker, clean topology, composited — **AND layer-summed ≥42 in action cuts**. Worked example: 12 body + 12 hair + 12 cloth + 6 FX = 42. The owner's 42 survives as a layer sum; the physics survives as a per-layer cap.
4. **48 fps is a real register, but NOT the episode master.** The scene-builder skill's "12 → 24 → 40/48+ dps" sketchbook-to-real ramp names a 48 fps top register; it stays for those ramp/transition moments only. The episode master stays 24 fps — every assembly, safety check, and gate assumes it, and changing it would rebuild the whole line for no gain (42 is reachable as a layer sum at 24 fps).
5. **Every gate reports BOTH numbers, every time, counted the same way** (timing checker, §4.3). A gate that reports only one number is incomplete.

**What this does NOT do:** it does not lower the bar. V4 still requires full secondary motion + clean effects + consistency in all three phases, and the layer-summed 42 still has to be drawn — it is drawn across layers that the line previously did not have at all (secondary motion, FX), which is exactly the work.

## 0.5. THE OWNER'S LADDER — THE BAR, IN HIS OWN TERMS (2026-11-14 ~10:23 CT)

This ladder supersedes any generic tier framing. The bar is NOT photorealism. It is the MOVEMENT looking real — the animation looks real no matter how many movements are happening. Simple scenes showcase it.

- **V3 = a talking scene:** a character just standing there talking, no other movements, no head tilt, nothing.
- **MORE THAN V3 = the talking plus hair movement in the wind that looks kind of real,** casual beats like "hey there, god damn, yeah me too".
- **V4 = slight hand movements, head tilt, expressions actually changing, and 48fps stuff like that.**
- **The model simple scenes:** the Quezada point + head tilt, and the Ozzie mouth opening with ooze coming out — simple scenes, no fighting, no big talking, just one real movement. That is the bar.

**How the ladder relates to the standing tier definitions:** the ladder is what the VIEWER sees at each rung; the phase requirements (§3) are how the line reaches each rung. The secondary-motion requirement maps directly onto the hair-in-wind rung. The standing definitions are not discarded — the ladder is the bar they are measured against in simple scenes. The test cut (§6) demonstrates the ladder, not just action.

**Technique per rung (researched 2026-11-14; full report: `research/ladder-techniques.md` — the table below is the summary; the report carries the sources and the UNMEASURED marks):**

Shared grammar under all rungs: limited animation as a language, not a defect — move only the part that carries the meaning, everything else holds (ANN lexicon: static talking scenes shoot on fours/fives, only the mouth moving). Framerate modulation — change the rate *within* a single cut (fast element on ones, slow element on threes) so the eye is steered to the moving part. Moving hold — a pose held but never frozen (breathing, eye darts, weight-shift).

| Rung | Named technique | Key numbers (sourced) | UNMEASURED |
|---|---|---|---|
| V3 standing talking | Kuchipaku — 3-frame mouth flap (closed/half/open), middle mouth biased toward open so it reads as speech not chewing; kabuse serifu — mouth flaps layered over a finished held body drawing (Frieren/Himmel forest shot); 3-frame blink; moving hold (breathing/weight-shift/eye darts); background carries ambient motion | Mouth: 3 drawings (5 emphatic). Blink: 3 drawings (4 with bounce). Body: 1 held drawing. Blink ~8 frames total / 0.3–0.5s recommended (Tezuka) | Blink frequency; max talking-hold length before it reads dead; breathing frame count; background-cycle count |
| V3+ hair in wind | Nabiki (なびき) — flapping as effect animation, the visible result of invisible forces; hair on its own layer, big masses first, small strands second; follow-through lagging the head, settling after it; ONE wind direction/strength shared by hair + dress + background grass; kept SMALL on casual beats (Violet Evergarden Ep 4 curtsy = the warning: a gust on a casual beat stops being casual) | 14→7 frame reduction sharpens wind feel (tutorial rule of thumb); 8-frame study loop exists as a shape | Studio wind-cycle drawing count; hair timing vs body in frames |
| V4 hand movements | Hand acting is a named discipline (Summer Wars hesitant touch; The Wind Rises note-taking; A Silent Voice pat on shoulder) — tiny take: small opposite move → snap → settle → hold; drawn from observation of a real hand, feeling named before keys (KyoAni: emotion carried in eyelids and fingertips) | Take shape: anticipation 4–8f, action 2–4f, settle ~7f (guide rules, not studio standards) | Keys per gesture (studio count); hand ease % |
| V4 head tilts | Tilt is a meaning first (down = humility, up = confidence); eased in with a blink on the turn; the single movement in the shot. Shaft tilt (Bakemonogatari E02, Senjougahara ~110° up / ~30° left) is the extreme boundary marker, NOT the model — used unmotivated it reads as a lazy template | Bakemonogatari E02 tilt ~110° up / ~30° left (sourced angle) | Frame count for a slight tilt |
| V4 expression changes | Brows lead, eyes follow, mouth lands last, swap masked by a 1-frame blink, everything else held; Ghibli standard: micro-expressions drawn (lip downturn, eyelid crinkle), not a whole-face morph | Masking blink 1f; big-reaction impact frame 2–3f (guide rules) | Frames for an expression change (studio standard); stagger in frames |
| V4 48fps | See 48fps note below | | |

Model scenes — how the rungs stack: Quezada point + head tilt = hand take (point) then tilt as the follow-on beat, sequenced one at a time, each with its own settle, nothing else moving. Ozzie ooze mouth = expression swap (brows lead, mouth lands) + ooze as a nabiki-adjacent effects layer (the visible result of the ooze's own weight/flow); ooze starts when the mouth opens, not before. Ooze/flow timing frame counts: UNMEASURED.

**48fps note (researched — research/ladder-techniques.md §6):** the owner's V4 includes "48fps stuff". The research found NO evidence any anime title ships true 48fps drawn movement — what circulates as "48fps anime" is RIFE interpolation (e.g. Dominion Tank Police 48fps RIFE upscale), which is banned here because it smears the blinks, lip flaps and hand gestures the lower rungs depend on (soap-opera effect). "48fps" means three different things: (A) 48fps playback with 48 unique drawings/sec — true 48fps, 2× the drawings of 24fps on ones, no anime precedent found; (B) 24fps playback with 24 unique drawings/sec — drawn on ones at a 24fps master, the most fluid thing a 24fps master can carry; (C) interpolation — banned. The honest reading of the owner's "48fps slight movement" is (B): the slight movement drawn on ones at 24fps while everything else holds on twos/threes — framerate modulation, the same grammar as Spider-Verse (Miles on twos, camera on ones; 1 sec/artist/week, 4× labour, without going above 24fps). The line's position: V4 slight movement is authored on ones at 24fps (B); a literal 48fps master (A) is a delivery-spec decision — 48fps master, 48 unique drawings/sec, priced at 2× the ones cost — never an interpolated upscale, and only ordered as a Dream Girl first, not a follow-the-leaders move. The 48fps experiment in the test cut (§6) tests (B) first; (A) only if the pipeline supports a 48fps master.

## 0.6. THE GOVERNING RULE — DEFAULT V4+ EVERYWHERE (2026-11-14 ~10:25 CT)

- Even action/fighting sequences must be good — and the slight stuff too. But once we are in the actual anime, the actual show viewers watch, it runs V4/V5/V6 AND UP most of the time.
- **V1/V2/V3 appear ONLY for (a) transitions into a scene, or (b) mid-scene dramatic moments where the universe language is used** — moments that slow the world down, turn it into frames, turn it into anime pages, or make it choppier/flipbook-style, just for dramatic effect or for universe-language purposes.
- **RULE: default V4+ everywhere (action AND slight movement); V1–V3 are deliberate, marked universe-language/dramatic moments, never the default and never an accident of low production value.**
- **ENFORCEMENT:** any V1–V3 moment must be marked UNIVERSE-LANGUAGE on its timing chart with the reason named (transition-in, or dramatic moment + what it does). A sub-V4 beat that is NOT marked is a gate failure, not a style choice. The timing checker (§4.3) flags unmarked sub-V4 beats. The test cut (§6) demonstrates the rule: V4+ by default, one marked dip done on purpose.

**FOURTH-WALL BREAK — a universe-language effect (owner direction 2026-11-14 ~11:28 CT):** the owner sent four videos from a channel (creator "Andy") whose 3D anime characters in Blender feel alive — like they have thoughts and minds, trying to escape Blender / jump out of the computer — and says we have to reach that channel's level. OUR version is different: our characters are NOT escaping Blender. Instead, SOMETIMES they feel like they're breaking out of the FOURTH WALL of the manga/anime — that effect, only sometimes, to give it that feel. Recorded here as a universe-language effect in the same family as the V1–V3 dips: deliberate, marked, occasional, never the default. DIFFERENCE FROM A DIP: a V1–V3 dip is a deliberate quality drop for dramatic effect; a fourth-wall break is a deliberate universe-language moment produced AT V4+ QUALITY — the character pushing against / stepping out of the manga page / anime frame, drawn and composited at the V4 bar, gated on its own rung. The line must be able to produce a fourth-wall-break moment at V4+ quality when the story calls for it. Technique study: a browser study of the Andy channel is running; its findings will be forwarded and folded into this section (technique, not just the effect name) when they arrive — nothing about the channel's method is claimed here until the study reports.

## 0.7. TIER MIX — LOCKED (owner order 2026-11-14 ~11:39 CT)

- V4/V5/V6 = 80–90% of runtime. V1/V2/V3 = 10–20% TOTAL, only where the konte marks a transition or a universe-language moment. Floor = Quezada head-tilt-and-point + Ozzie ooze-mouth (slight movement that looks real).
- Inventory band math (EP01 scene-production lane, PHASE-0-INVENTORY.md): intro (90s) + ink cuts 207/308 (30s) = 120s = 18.2% V1–V3, 81.8% V4+ — inside the band. CUT 106 reads V4 (real hand turns the page on twos); if the owner rules it V3, the band goes to 20.9% — his call.

## 0.8. STUDIO ORANGE LAYERING (owner order 2026-11-14 ~11:39 CT)

- Every scene is built in separate layers — background plate on its own, character drawings on their own, effects on their own layer — then stacked and composited at the end (satsuei). This is the Studio Orange method the owner named.
- The line design must have background / character / effects as separate departments with a compositing stage (§3); the test cut must prove the layering (each layer filed separately, the composite built from the layers, never baked together).

## 0.9. 48+ DRAWINGS PER SECOND (owner order 2026-11-14 ~11:39 CT)

- The storyboard does NOT get us there — it is the plan, not the drawings. Target: 48+ drawings per second; FPS follows drawings (48fps on ones).
- Scale, faced honestly: an 11-minute Part 1 = 660 seconds, so 48 dps = ~31,680 drawings per part (~2,640 grids of 12). The episode's konte drawings total 6,192 — the 48-dps budget is ~5× the konte count (PHASE-0-INVENTORY.md states both numbers per cut).
- Honest tension with §0: the dual-count rule says a 24fps master caps unique drawings/sec at 24. 48 unique drawings/sec requires a 48fps master. The 001R proof (§6B) is where this gets settled: if a 48fps master + 48 unique drawings/sec cannot be done on the line, the lane reports EXACTLY what is missing — the doc does not pretend the 24fps master already delivers 48 unique/sec.
- §5's throughput math is the V5-profile plan; the 48+ target prices at ~31,680 drawings/part — the staffing plan for 48+ is owed from the 001R proof's measured throughput, not asserted here.

## 1. THE BAR — WHAT V5/V6 ACTUALLY MEASURES (research)

| Title | Overall rank | Why (measured) |
|---|---|---|
| Akira (1988) | **V6** | Baseline 12 dps (twos), peaks 24 (ones), 160,000+ cels / 2,212 shots, 327 colours. Density + pre-score + backgrounds as paintings. |
| Demon Slayer TV / Infinity Castle film | **V5 / V6** | TV: mostly 12 dps, ones in peaks, camera shake at 24 fps over 12 fps animation. Film: >2,000 cuts, >680 with 3D cameras, 3.5 years, ~$20M. Compositing is the current ceiling. |
| Jujutsu Kaisen (MAPPA) | **V5** (V6 peaks, V4 troughs) | S2E17 shipped at ~30% of the animators' vision — peaks do not rescue troughs. Consistency gate, negative proof. |
| Frieren | **V5** | Quiet-scene grammar, background animation (crowds, horses, water, weather), camera holds on the tremble. dps UNMEASURED in print — measure from footage. |
| Violet Evergarden | **V5** (V6-grade secondary motion/lighting) | Best secondary motion in the set: hair/fabric + animated shadows/highlights + breathing/weight-shift in static scenes. dps UNMEASURED in print. |
| Ghost in the Shell (1995) | **Top-end V5** | Backgrounds that hold a wordless shot alone (boat-montage test). dps UNMEASURED in print. |
| Spider-Verse | **V6** | fps-as-character (Miles 12, Peter/Miguel 24, Hobie 8); V6 = inventing a new grammar, not just more drawings. Cost: 4× labour (1 sec/artist/week vs 4 sec normal). |
| **Aeon Flux** | **V4 overall** | Design + silent visual storytelling V6; motion density, backgrounds-as-system, compositing V3–V4 TV limited animation (dps UNMEASURED; contemporary accounts cite limited frames and off-model drift in the half-hour season). Steal the design courage and silent-storytelling discipline, NOT the dps economy. |

**The V5/V6 bar as measurable targets (research §9):**
- **Drawings:** V5 = 8 dps dialogue/acting, 12 dps action sustained, 24 dps peaks; sustained episode average 8–12. V6 = sustained ~15 dps episode average (Mob Psycho S3 derived) OR film-level 12-baseline + 24-peaks + Infinity Castle-grade compositing/camera. Hard cap 24 unique dps.
- **Backgrounds:** V5 = finished painted/detailed background on every hero cut, parallax/depth in every moving-camera cut, background animation where the scene calls for it, art direction as a named role with a style bible. V6 = Akira/GITS bar — backgrounds as locatable paintings, graded detail by depth, location-derived reference for every hero environment.
- **Secondary motion:** V5 = hair/robe/cloth animated on the same cadence as primary motion in every cut where visible, never held while the body moves (Violet bar). V6 = secondary motion with its own timing, carrying acting.
- **Compositing:** V5 = credited compositing pass on every cut, 2D/3D lockstep tested BEFORE keys are finished, per-scene light, colour-coded light for readability in fights, camera shake at 24 fps over 12-fps animation. V6 = Infinity Castle bar — 3D camera in a majority of action cuts, composite that makes 12-dps animation read as film-grade.
- **Effects:** V5 = hand-drawn/hand-directed effects on the same cadence as the action, prepare (long) / strike (1 frame) / relax (long), impact frames. V6 = effects as a system with its own language per power/emotion.
- **Camera:** V5 = storyboarded camera grammar (centre-framed action, camera bump in the direction of each strike, slow push-ins and long holds trusted to carry quiet scenes). V6 = camera as character language, 3D-camera majority in action.
- **Consistency (the gate that decides V5 vs V6):** V5 = no cut in an episode drops below V4. V6 = no cut drops below V5 AND at least one axis exceeds the ceiling sustained. The line's V-rank is its worst shipped cut, not its best.
- **Cost honesty:** V6 at V5 cost/schedule without naming what is cut is a wish, not a plan. The audit prices V5 and V6 separately (§5).

## 1.1. THE FIVE-SHOW BAR (owner order 2026-11-14 ~11:39 CT — RESEARCHED 2026-11-14; full report: `research/five-show-bar.md`)

- The show's quality bar is BETTER THAN Dragon Ball Z, Yu Yu Hakusho, Fullmetal Alchemist, Black Clover, and Bleach. Ranked honestly (same V-scale + counting rule as BAR-STUDY.md):

| Show (measured version) | Overall | Peak | Floor | Filler | Closest bar it sets |
|---|---|---|---|---|---|
| Dragon Ball Z (Toei, 291 eps) | V4 | V5 (Ep 95–96 SSJ transformation, Ep 30, Ep 86) | V3 (Garlic Jr. 108–117; off-model Ebisawa episodes) | ~13% pure (38/291; sources vary 10–13.7%) | Fight grammar: transformation / impact / aura |
| Yu Yu Hakusho (Pierrot, 112 eps) | V4 (high) | V5 (Dark Tournament Ep 26–66; Ep 58 Dragon, Ep 61) | V3–V4 (Three Kings 95–112, rushed ending) | Almost none | Tournament staging; ink-smear energy effects |
| Fullmetal Alchemist: Brotherhood (Bones, 64 eps) — measured version | V5 | V5 (Ep 62–63, Ep 53–54 Mustang/Envy dialogue peak, Ep 56–57 Bradley) | V4 (Ep 1–13 rushed; occasional blurry backgrounds) | ~0% | Consistency / floor — the closest bar in the set |
| FMA 2003 (contrast, not the bar) | V4 (V5 atmosphere) | — | More stills; original second-half ending | — | Atmosphere, not technical achievement |
| Black Clover (Pierrot, 170 eps) | V4 (low) | V5 (Ep 151 captains, Ep 100, Ep 63 Yoshihara, Ep 163) | V3 (Ep 1–50: stills, flashback padding, melted faces) | ~11% + 10–15% recap/padding | Peak sakuga under a weekly schedule; what NOT to schedule like |
| Bleach original (Pierrot, 366 eps) | V4 | V5 (Ep 271–272 Ulquiorra, Ep 58, Ep 252) | V3 (Bount 46 eps, Zanpakuto 36 eps) | ~45% (>160 eps) | Sword-fight speed + Bankai spectacle |
| Bleach TYBW (Pierrot Films, seasonal, 52+ eps) | V5 | V5+ (Ichibei vs Yhwach ink-wash; Cour 2 MAL 9.18; Nemu Ep) | V4–V5 (dialogue scenes simpler than original's quiet moments) | 0% | Compositing / camera / seasonal-model bar — the highest bar in the set |

- **Honest headline: only two of the five clear V5 overall — Brotherhood and TYBW — and neither is V6 overall.** "Better than all five" means: beat Brotherhood's floor AND beat TYBW's peaks, at the same time, without inheriting any of the four V4 titles' troughs. DBZ is the most famous name in the set and the lowest sustained bar in it on consistency.
- **Why Brotherhood was measured (not 2003):** complete faithful manga adaptation, highest MAL score, the only full run in the set that kept a high baseline throughout without major compromises, padding or breaks — i.e. the floor bar. 2003 wins on atmosphere, Brotherhood on technical achievement.
- **NO published dps for any of the five** (zero studio-published or frame-counted unique-dps numbers found; the "3,000–5,000 drawings/episode" counts fail arithmetic as totals — 2.5–4.2 dps — and are key-drawings counts at most). Targets below are therefore floors from TV-standard grammar (8 dialogue / 12 action / 24 peak), not "beat X by N dps". NEXT STEP (owed): measure dps from footage with the frame-map method (house baseline CUT101 V4 = 7.65 dps) — at least one best cut + one trough cut per show — before any "beat X by N dps" claim is made.
- **Measurable targets that beat all five:** dialogue ≥8 dps sustained (on threes), no talking-head holds below 8 without a marked universe-language reason; action ≥12 dps sustained (on twos) across a whole cut, not just the money shot; peaks 24 dps (on ones) for impacts/transformations/technique releases — every peak cut, not one per episode; compositing — named satsuei stage on every cut (BG + character + effects as separate layers, zero ffmpeg-concat deliveries); secondary motion — drawn secondary on every V4+ cut (hair + cloth + held-object settle, own layers, named technique per cut); backgrounds — finished painted plate per cut, no blurry/rushed plate ships; camera — deliberate camera plan per cut in the frame map, at least one forced-perspective / fisheye / foreshortened fight cut per part (owner order 2026-11-14 ~11:50 CT: camera + perspective as a core V4+ ingredient; Aeon Flux / forced perspective as the reference); consistency — no cut below V4 (unmarked), no V3 trough, 0% filler; dark pole per Uzumaki below.
- **The sentence to carry:** Better than all five = Brotherhood's floor (no cut below V4, 0% filler) + TYBW's peaks (seasonal compositing, 3D camera, 24-dps ones on every marked peak) + DBZ's transformation grammar without its stall + YYH's tournament staging without its rushed ending + Black Clover's Ep 151 spike without its Ep 1–50 trough — with the dark pole held to Uzumaki Ep 1's B&W discipline in a protected lane.
- **Closest bar per axis:** floor/consistency = Brotherhood; compositing/camera/seasonal model = TYBW; fight/transformation grammar = DBZ; tournament staging / ink-effect secondary = YYH; peak-under-pressure = Black Clover Ep 151. Close compositing + consistency FIRST (audit: no satsuei stage exists; TYBW proves composite carries 12-dps drawings to a film read) — density without those two is a V5 peak on a V3 line, which is exactly what four of the five shows already are.
- **48+ dps flag (carried):** 48 unique dps is impossible on a 24fps master (cap 24); it requires a 48fps master or the dual-count (layer-summed) rule — the file states which per cut before gating (§0.9).

**Dark pole — Uzumaki (2024), Episode 1 ONLY:**
- Produced by Adult Swim + Production I.G USA; animated by Studio Drive (series credit); dir. Hiroshi Nagahama; music Colin Stetson; 4 eps, premiered 28 Sep 2024 (announced 2019, delayed from 2020). Episode credits complicate it: Ep 1 by studio Fugaku/Nagahama, Ep 2–3 by Akatsuki / Yuji Moriyama (Nagahama out after Ep 1), Ep 4 back to Fugaku — do not cite "Studio Drive made Episode 1" as settled fact; cite the episode credit (Fugaku) for Ep 1.
- How they get the look: B&W was Flying Lotus's idea, taken up by exec producer Jason DeMarco and Nagahama (previous Ito adaptations in colour had middling results — colour was the failed route; monochrome makes the line work legible). Nagahama's method: mocap + build everything in CG, then RE-DRAW ALL OF IT to tackle Ito's hyper-detailed line work (rotoscope / 2D+CG blend). Ito's line: neat controlled line for normal scenes → panicked/disorganized hatching as dread rises; cross-hatching instead of black fills; clean blank-slate characters vs. hyper-detailed grotesque horror; spiral introduced subtly, escalating scenery → body → frame; eyes as the horror instrument; Stetson score carries half the dread. For Dream Girl: the dark pole is a B&W discipline (line + tone), not a "dark colour grade" — the B&W manga intro language already in the show is the same decision.
- **WARNING — the dark pole is Episode 1, NOT the series.** Ep 2 collapsed (stiff CG, "PS2 cinematic"; finale mocked as PowerPoint-grade) after a ~1-year COVID halt, staffing crisis and budget/time collapse forced the studio switch — DeMarco's options were (A) air nothing, (B) air Ep 1 only, (C) run all 4 warts-and-all; they chose C. Ep 2 had 24 animation directors across 9 studios. **A dark-pole lane copying the method without schedule protection (one director + one studio, no mid-cut handoff) repeats Ep 2.** The dark pole must be produced as a PROTECTED LANE (same director + same studio + no handoff mid-cut), or not attempted at that method at all. A cheaper honest alternative — hand-drawn B&W without the mocap/CG underlay — is a different look and must be gated as such, not passed off as the Uzumaki method. Gate the dark-pole cut against Uzumaki Ep 1 ONLY — never against Ep 2–4.

## 2. WHERE THE LINE STANDS — AUDIT SUMMARY (audit §2–§3, §6)

**Current tier: V2, honestly graded** (the line's own gates say so). Strongest phase: pre-production law + likeness discipline + the safety checker (PASS on all four deliverables). Weakest phase: post-production, on every recent gate's own words.

| Deliverable | Duration / fps | Unique dps (measured) | Compositing? | Gate tier |
|---|---|---|---|---|
| CUT101 V4 (best episode cut) | 20.000s / 24fps, 480f | **7.65** (153 unique / 20.0s) | NO — ffmpeg concat; square cells over blurred copies of themselves | V2 (weakest: post-production assembly) |
| S1 intro v1 | 99.625s / 24fps, 2391f | Overall UNMEASURED; segments 3.93–6.92 (000F title card 19.00) | NO — ffmpeg concat, stream copy | Gate PASS (assembly only) |
| AMV v1 | 150.000s / 24fps, 3600f | UNMEASURED as a whole | NO — edit assembly only | V2-level |
| AMV v2 | 150.000s / 24fps, 3600f | UNMEASURED as a whole | NO — edit assembly + grade rework | V2 (weakest: post-production assembly) |

**Gap list (condensed from audit §3 — full table with measurements in LINE-AUDIT.md):**

| # | Gap | Caps at | Closes with |
|---|---|---|---|
| P1 | No timing checker (TIMING-STANDARD §11 is a spec, not a tool) | V2 | Build the checker (§4.3) |
| P2 | One filled timing chart in the whole repo (000A + 000B only) | V2 | One xsheet per cut before production |
| P3 | No beat map, no audio bed, no voice refs (0 of 8 held) | V2 | First beat map + audio bed; voice-weights lane delivery |
| P4 | E-konte is text, not drawn manga pages; Part 2 has no e-konte | V3 | Drawn manga e-konte per part |
| P5 | 42 dps bar undefined as a measurement | V3 | **Settled in §0 above (dual-count)** |
| R1 | Density 40–64% of the 12 dps floor, 9–18% of the 42 bar | V2 | Throughput + method change (§5) |
| R2 | No cleanup/shiage stage runs (no Tahoma2D pass, no flats/cel-shadow/highlight) | V2 | Wire Tahoma2D into the douga path (§4.2) |
| R3 | No secondary motion designed or measured | V2 — V4 impossible by definition without it | Secondary-motion layer (§3, stage 7) |
| R4 | Faces held by eye-gating only (no LoRA v2 trained; yield ~64%) | V2 | Train/land LoRA v2 or named equivalent; measure face-hold rate |
| R5 | Rig fork unresolved as a line decision (douga vs GP cutout vs 3D-that-looks-2D) | V2 | **Ruled in §3:** douga-first for episode cuts; GP cutout for intro/packaging; 3D-that-looks-2D scoped to reference/turnaround only until owner rules otherwise |
| R6 | Backgrounds are mid-quality layouts, not finished plates; no cut uses them | V3 | Paint-over pass per hero plate; first cut composited over its plate (§6) |
| R7 | No per-cut layout sheets (no field chart, no camera plan) | V2 | Layout template + first layouts (§3, stage 2) |
| O1 | **No compositing/satsuei stage exists** — the single most-missing piece | V2 | Stand up the compositing owner (§4.1) |
| O2 | No effects stage (no FX design sheet, no FX timing) | V2 | FX design sheet + composited FX pass (§3, stage 11) |
| O3 | No sound/music/voice on any episode cut | V2 | Voice-weights lane + per-cut spotting; temp bed labelled TEMP |
| O4 | No delivery spec; three frame shapes in use (1280×1280, 1920×1080, 1240×1754) | V3 | Delivery spec (§7) |
| O5 | Safety is reactive (AMV v2: CRF-24 recompression CREATED chained flashes; 3 rework rounds) | — (floor, passes) | Encode-grade safety re-check mandatory on the deliverable, not just the master |
| O6 | No cut tracker / schedule | V3 | One tracker file (§8) |

**What is genuinely working and must NOT be rebuilt:** the method docs (unusually honest — they record their own below-bar numbers), the safety checker, the BG plate pipeline (42 BG + 14 BOOK plates, real code), the grid method's throughput at the 12 dps floor, and the eye-gate discipline (gates disclose defects instead of hiding them).

## 3. THE LINE — DEPARTMENTS, STAGES, GATES

One cut moves left to right. No stage is skipped; a stage's gate is a measurement, not an opinion. "Tier cap if skipped" = the highest tier the cut can credibly claim while that stage is missing.

| Stage | Department | Owner tool | Input → Output | Gate (measured) | Cap if skipped |
|---|---|---|---|---|---|
| 0. Series comp / script | Writing | Text (exists) | Script per part, locked | Script locked per part before boards | V3 |
| 1. E-konte (drawn manga boards) | Boards | Krita template (exists); boards MISSING | Script → drawn board pages with timing per panel | Boarded cut list filed; every cut has panels + timing | V3 |
| 2. Layout | Layout | Layout template (NEW — build lane) | Boards → layout sheet per cut (camera, placement, BG brief, field/frame guide, safe area) | Layout filed before keys; field standard applied | V2 |
| 3. Timing chart + beat map | Timing | Xsheet template (1 exists); one per cut | Layout → timing chart + beat map + audio spotting | Chart filed before production; beat map names every beat's rate (8/12/24) and hold | V2 |
| 4. Settei / likeness | Design | Sheets (exist) | References → locked settei per character | Likeness-lock check per character per cut (skin tone, body, face, hair) | V2 |
| 5. Genga keys | Drawing | Grid method (working) | Layout + settei → key drawings | Keys on-model, eye-gated at full size | V2 |
| 6. Douga inbetweens | Drawing | Grid method (working) | Keys + timing chart → inbetween drawings | Unique dps measured by timing checker; yield tracked per grid (target ≥64% and rising) | V2 |
| 7. Secondary motion | Drawing | Secondary layer method (NEW — §4.4) | Keys + chart → hair/cloth layer, own timed layer | Secondary layer present in every cut where hair/cloth is visible; own cadence; settle 10–20f after action; layer count reported | **V4 impossible without it** |
| 8. Cleanup / shiage | Cleanup | Tahoma2D (present, unused — §4.2) | Douga cells → cleaned lines, flats, cel shadow + highlight, palette vs settei hex (hex palette file NEW) | Line close, flat, shadow, highlight per drawing; colour lock vs palette | V2 |
| 9. Backgrounds | Backgrounds | BG pipeline (42 BG + 14 BOOK exist) | Layout → painted plate + BOOK overlays | Hero plates painted (paint-over pass); BOOK overlays filed; plate graded per TOD | V3 |
| 10. Compositing / satsuei | Photography | Blender compositor template (NEW — §4.1); Natron attempt | Cells + secondary + FX + BG + BOOK → composite shot | Layer stack present (BG + body + secondary + FX + BOOK + grade); multiplane/camera move; composite-vs-concat check; 2D/3D lockstep tested before keys finish on hero cuts | **V2 — V3 floor requires "composited"** |
| 11. Effects | Effects | FX design sheet (NEW) + composited FX | Board → FX timed to frames (prepare/strike/relax, impact frames) | FX timed to frames; impact frame where boarded; effects change grade only where designed | V2 |
| 12. Sound / music / voice | Sound | Voice-weights lane (owns delivery); temp bed allowed | Spotting sheet → voice + SFX + music bed + mix | Spotting sheet per cut; temp bed labelled TEMP, never passed off as final | V2 |
| 13. Safety | QC | check_flash.py (proven) | Deliverable encode → flash report | PASS on the DELIVERABLE encode (not just the master) — mandatory re-check after any re-encode | Fail = do not ship |
| 14. Delivery gate | QC | delivery_gate.py (exists; run record UNVERIFIED) + timing checker (§4.3) | Final cut → gate report with both dps numbers published per cut | Both tools run on every deliverable; numbers published; tier named honestly with weakest phase | V2 (ungated = unproven) |
| 15. Final / master | Delivery | Delivery spec (§7) | Gated cut → master file | Spec conformance (res/codec/colour/audio) | V3 |

**Method ruling (settles audit R5):** douga-first is the method of record for episode cuts (CUT101 V4 proved it by owner order). GP cutout (Harmony/FLA pieces) is the method for intro/packaging and banked reusable moments. 3D-that-looks-2D is scoped to reference/turnaround work until the owner rules otherwise. One method per cut, named on its timing chart — no cut mixes methods without the chart saying so.

## 4. TOOLING — WHAT GETS WIRED, AND WHO OWNS EACH MISSING PIECE

### 4.1 Compositing / satsuei — PRIMARY: Blender compositor template (build lane)
- **Owner:** Blender compositor node-tree template + driver script (`tools/comp/v4_comp_template.py` + `tools/comp/comp_cut.py`, new). Blender 5.2.4 is on disk and proven; its compositor is a real node compositor, scriptable headless under `xvfb-run`. The template: image inputs per layer (BG plate, body cells, secondary layer, FX layer, BOOK overlays) → transform/multiplane moves → grade (per-TOD LUT) → light wrap / glow → output. The driver takes a frame map + layer folders and renders the composite at 24 fps. The template must also support a fourth-wall-break layer (character breaking the page/frame edge — page/frame-edge matte + character-over-frame layer) so the line can produce a fourth-wall-break moment at V4+ quality when the story calls for it (§0.6).
- **Why not Natron first:** Natron is the industry-standard free compositor and remains the named alternate, but it is NOT installed on this VM and the build lane's first job is a proof, not an install quest. The build lane attempts the Natron install in parallel; if it installs cleanly and the proof comp runs through it, Natron becomes co-owner. If it does not, the Blender template is the owner and Natron is logged as deferred, not as a gap left open. Either way the line has a compositing owner by the end of the build.
- **Proof:** one douga cut re-composited (CUT101 V4 material over its BG plate) + the new V4 test cut (§6) composited through the same template, both gated own-eyes against their concat versions.

### 4.2 Cleanup / shiage — Tahoma2D (present, unused → wired)
- Tahoma2D 1.6.3 is on disk (`~/workspace/tools/tahoma2d/`); a CUT 001R `.tnz` proof exists. The build lane wires it into the douga path as the cleanup/composite stage for the test cut: line cleanup + flats + cel shadow/highlight in a `.tnz` scene, absolute paths only (tcomposer hangs on relative scene paths — recorded in TOOLS.md). If Tahoma2D cannot be driven headless inside the build lane's run, the fallback is a documented manual shiage checklist run in Krita + the palette check — recorded honestly in the lane's report, never silently skipped. Either way a hex palette file per character is created (no hex palette file exists yet — audit R2).

### 4.3 Timing checker — BUILD (spec exists, tool does not)
- TIMING-STANDARD §11 specifies it; the build lane builds it: `docs/production/tooling/timing_check.py` (new). Input: frame map + video file. Output: unique dps, layer-summed drawings/sec, hold distribution, longest near-static run, interpolation/uniform-rate flags. It runs on every deliverable at stage 14 alongside `delivery_gate.py`. No cut is gated on dps without this tool's output attached.

### 4.4 Secondary motion — METHOD (new layer, not a new install)
- Hair/cloth/robe are drawn as their OWN timed layer with their own timing, not as redraw variance inside body cells. Rules: secondary layer follows through after the primary action (settle 10–20f after an action per ANIME-FPS §2); never held while the body moves; counted as its own layer in the dual-count (§0). The test cut (§6) is the first cut built with this layer, and its throughput is the first measured secondary-layer throughput — until then, secondary throughput is UNMEASURED and no staffing plan may assume it.

### 4.5 What is NOT being built in this pass (named, not hidden)
- **LoRA v2 training** (face-hold system): staged, not trained; needs a Kaggle T4 + 15–25 approved portraits. Owned by the likeness lane, not this build. Until it lands, face-hold stays eye-gated and the ~64% yield stands.
- **Voice / sound delivery:** owned by the voice-weights lane. This line takes a temp bed and spotting sheets only.
- **Natron install:** attempted in parallel (§4.1); deferred if it does not land cleanly.
- **Drawn e-konte pages for all of EP1:** the template and the first boards are part of the line, but boarding the whole episode is a separate lane's volume, not this build.

## 5. THROUGHPUT MATH — FLAT MATH (AUDIT) + MODULATED PLAN (DESIGN)

### 5.1 Flat math (audit §4 — cited, not re-derived)
| Target | Drawings needed |
|---|---|
| 11-min part at 42 dps (flat) | 27,720 (42 × 660s) |
| 11-min part at 12 dps (flat) | 7,920 (12 × 660s) |
| 32-min episode at 42 dps (flat) | 80,640 (81,480 at EP1's actual 32:20) |
| 32-min episode at 12 dps (flat) | 23,040 |

Reality check: real TV anime runs ~3,500–5,000 drawings per episode. Flat 42 dps demands 16–23× real TV; flat 12 dps demands 4.6–6.6×. The difference is holds + bank + modulation, which the flat bar does not account for. **Any plan built on the flat 42 without a holds/banks economy over-provisions by an order of magnitude — or gets declared impossible.**

### 5.2 Modulated plan (this design — the line's actual rate plan)
Real TV buys density with holds, bank material, and modulation — not by drawing every second at full rate. The line's rate plan, per cut, by beat type:
- Dialogue / acting: **8 unique dps** (threes); 12 where face/hands move.
- Everyday motion (walk, daily life): **8–12 unique dps**.
- Action / fight: **12 unique dps sustained**; peaks **24** (ones) for rotations, slow-mo, impacts.
- Holds: capped at **24f (1s)** unless a charted dramatic choice on the timing chart.
- Bank reuse: banked material (guardian formation, point variations, turnaround, talking shots) is reused with logged bank use and counts at its original drawing cost, never re-drawn.
- Layer-summed 42 applies in **action cuts** (body + secondary + FX layers summed); dialogue cuts are gated on unique dps + secondary presence, not on a flat 42.

**Modulated demand per 11-minute part (arithmetic from research §9.1, not measured production figures):** at a V5 profile (50% action / 50% dialogue-acting, ~10 unique dps average) → **~6,600 unique character drawings per part** before secondary/effects layers. At V6 sustained 15 dps → ~9,900. Secondary-layer throughput is UNMEASURED until the test cut (§6) measures it.

**Governing rule (§0.6) applied to the rate plan:** the plan above assumes V4 as the DEFAULT rate for every cut. V1–V3 moments are marked exceptions (transition-in or deliberate dramatic universe-language), never the default rate and never an accident — a cut boarded below V4 without the UNIVERSE-LANGUAGE mark fails its gate.

### 5.3 Lane staffing plan (planning figures — corrected by the test cut's measurements)
- Current grid method: **~230 usable drawings/lane-hour peak** (4-parallel batching), **~92 conservative** (sequential), yield **63.75%** (audit §4.2).
- One 11-min part per week at the 12 dps floor: **0.9–2.2 parallel lanes** (audit §4.3). At flat 42: 3.0–7.5 lanes.
- **V4 line staffing: 3 parallel lanes minimum for one part/week** (one drawing lane, one secondary/FX lane, one compositing + QC lane), with a fourth lane for cleanup/shiage as volume grows. This is a planning figure: it assumes the modulated profile (§5.2), not the flat 42, and it will be corrected once the test cut measures secondary-layer throughput. Sustained pace sits closer to the conservative column; the yield falls further if face-hold is not fixed (audit R4).
- **Pricing V5 vs V6 separately (research §9.7):** V5 sustained is the line's target at the staffing above. V6 (sustained ~15 dps avg or Infinity Castle-grade compositing/camera) costs more — more lanes, more time per cut, or narrower scope per episode — and the design doc does not promise V6 at V5 staffing. What costs what is measured by the test cut and priced in the line's first production plan, not asserted here.

## 6. THE PROOF — TWO PARTS (revised per owner order 2026-11-14 ~11:39 CT)

**Purpose:** prove the line can hit V4+ in every phase on real show material — or say exactly which piece is missing and what the route is. No hand-patching, no faking, no re-labelling a lower tier as V4.

### 6A. TOOLING PROOF — THE LADDER REEL (nearly complete; successor finishes + stages it)
- **Status at handover:** L1 own-eyes gated (comp_0010.png — Tammy head over diary-pink room reads well; tight CU, faint card-edge halo, hairback seam at x~1330 are noted, not blocking); L5 fourth-wall-break test render 42/60 frames done when the lane died; Natron proof PASS; timing checker + delivery_gate + Tahoma2D shiage + gate report + staging still owed. Template bug to fix: L1 rebuild failed rc=1 (`CompositorNodeComposite undefined` — diagnose the compositor-tree init in v4_comp_template.py; the guided_tweening addon GPU error is unrelated noise).
- **Material:** the 5-beat ladder reel as specified before (V3 talking → V3+ hair in wind → V4 Quezada point + head tilt → V4 Ozzie ooze mouth → universe-language moment, form (b) fourth-wall break picked). Beats 1–2 are ladder demonstrations labelled with their rung; beat 5 is the marked fourth-wall break at V4+ quality.
- **Bar:** as before — V4 beats on ones, layer-summed ≥42 per V4-beat second (dual-count §0); each beat gated on ITS rung; universe-language moment gated on being deliberate and marked (and on V4+ quality — it is a fourth-wall break).
- **Staging:** branch `tools/production-line-v4`, path `episodes/ep01/ladder-reel/` (LAYOUT.md + TIMING-CHART.md already there in the worktree), with gate report + timing checker + delivery_gate.py outputs. NO MERGE.
- **Why finish it:** the reel is the tooling proof — the compositing template, timing checker, and delivery gate are unproven until it lands. The 001R proof (6B) is built on the proven line, not in parallel with an unproven one.

### 6B. FIRST REAL SCENE — CUT 001R (the test cut, per owner order 2026-11-14 ~11:39 CT)
- **The test cut is now the first real scene, not a throwaway test:** prove the line on the first unproduced episode-body scene in story order (e-konte storyboard v1), built the full layered way (Studio Orange layering, §0.8).
- **Cut:** CUT 001R — Tammy. Layout + BG plates DONE and verified own-eyes by the EP01 scene-production lane (`~/workspace/_ep01-scene-production-20261114/layouts/CUT-001R-LAYOUT.md`; BG+BOOK 2304×1296; gate frames f61 gaze-arrival, f96 end pose; flag: galaxy stars not visible in preview — check full-res BG or add as light layer at composite). That lane owns 001R layout/BG; THIS lane owns the 001R douga+composite proof. Coordinate via checkpoints; nothing built twice. Do NOT build 001R douga until the 6A tooling proof lands.
- **Existing material warning:** cut001r-v1 + cut001r-v2 puppet cuts exist in the clone (4s/96f mp4s, Blender 5.2 EEVEE 2.5D cutout-puppet from approved tammy-figure-fullbody-v1 pieces — NOT 48 newly inked genga/douga drawings). v2 has a KNOWN DEFECT: open eyes at f80 (the blink does not close). NEITHER version has an owner verdict. The proof must fix the f80 blink, not inherit it — and must not present v1/v2 as the finished cut.
- **Bar:** V4+ by default (tier mix §0.7); 48+ dps question settled here (§0.9) — if a 48fps master + 48 unique drawings/sec cannot be done on the line, report EXACTLY what is missing and stage at the tier it honestly hits, never labelled V4 unless it measures V4.
- **Audio:** no voice exists (0 of 8 refs held). TEMP BED only, labelled TEMP. Voice is the voice-weights lane's delivery, not this cut's.
- **Gates:** own-eyes gate (boundary + midpoint reads), safety PASS on the deliverable encode, timing checker output, tier named honestly with weakest phase.
- **Staging:** branch `tools/production-line-v4`, path `episodes/ep01/cut001r-proof/` (or the cut's own folder), with gate report + timing chart + layout + frame map. NO MERGE.

## 7. DELIVERY SPEC — EPISODE MASTER (decided here, first enforced by the test cut)
- **Episode master:** 1920×1080, 24 fps, H.264 video + AAC audio (48 kHz stereo), sRGB / Rec.709 colour.
- **Intro packaging (grandfathered, not the episode standard):** the S1 intro stays 1280×1280 square as approved; multi-aspect derivatives (16:9 / 9:16) use the blur-fill pattern already staged on `cuts/intro-assembly` (foreground 100% visible, nothing cropped).
- **Frame shapes:** no new aspect ratios without a delivery-spec amendment. The three-shape situation on disk (1280×1280, 1920×1080, 1240×1754) ends with this spec — new cuts are 1920×1080 unless their timing chart says otherwise and the owner agrees.
- **Safety re-check:** the deliverable encode is checked with check_flash.py after ANY re-encode (AMV v2 proved re-encoding can create flashes the master did not have).

## 8. TRACKER — ONE CUT LIST (build lane creates it)
- File: `episodes/ep01/CUT-TRACKER.md` on branch `tools/production-line-v4`. One table, one row per cut: cut, status, unique dps, layer-summed dps, gate tier + weakest phase, branch, owner verdict. The test cut (§6) is row 1. Updated per cut by the lane that ships it. This replaces CHECKPOINT.md files as the line's status view (checkpoints remain per-lane working notes).

## 9. V7 STATEMENT — UNCHARTED, NOT DEFINED (research §10, carried verbatim in substance)
**V6 is the defined ceiling; V7 is uncharted territory to define by exceeding V6. This doc does not invent a V7.**
- "More dps" cannot define V7: unique drawings/sec cannot exceed 24 at 24 fps playback, so any V7 defined as "30 dps" or "50 dps" would be a counting error or a different playback rate — a different medium decision, not a higher tier of the same one.
- No title in the study set demonstrates a V7. The strongest candidates for "beyond V6" (Spider-Verse, Akira, Infinity Castle) are all ranked V6 precisely because they exceed the *previous* ceiling; none exceeds the V6 ceiling defined by the others simultaneously.
- **Hypotheses (labelled, NOT definitions) for the design lane to test:** (a) simultaneous V6 on every axis, sustained episodically at TV schedule; (b) a new grammar axis (the Spider-Verse move repeated); (c) a playback/medium break (true 48 fps full animation, real-time/interactive episode); (d) sustained V6 at V5 cost/schedule — a production-line breakthrough. (d) is arguably Dream Girl's real V7 bet: if the line ships V6 episode after episode where ufotable needed 3.5 years for one film, that IS exceeding the ceiling — on the production axis, not the drawing axis.
- **The owner's order ("try to break a V7 if there is one") is honoured by TESTING for it, not by declaring it.** Keep V7 as UNCHARTED. Define it only when a test cut demonstrably exceeds V6 on a named axis — with the measurement attached.

## 10. WHAT HAPPENS NEXT (build order)
1. **Branch + stage this doc** (`tools/production-line-v4`, NO MERGE).
2. **Build lane:** compositing template (§4.1) + timing checker (§4.3) + layout template + hex palettes + tracker (§8) + Natron install attempt — then the V4 test cut (§6).
3. **First production plan** (separate lane, after the test cut measures secondary throughput): price V5 and V6 separately; staff per §5.3; board EP1 Part 1 cut by cut.
4. **V7 test:** only after the line sustains V5 with V6 peaks — a test cut that demonstrably exceeds V6 on a named axis, measurement attached, or V7 stays uncharted.

## APPENDIX — SOURCES
- Research: `research/BAR-STUDY.md` (§0 counting conflict; §9 measurable targets; §10 V7 statement; §13 source URLs grouped by title).
- Audit: `audit/LINE-AUDIT.md` (§0 measurement conflict; §2 measured deliverables; §3 phase gaps; §4 throughput math; §5 tooling inventory; §6 verdict).
- Repo docs (as audited): `docs/ANIME-PRODUCTION-STANDARDS.md`; `docs/production/ANIME-FPS-AND-CONSISTENCY.md`; `docs/production/PIPELINE-V2-DRAWN.md`; `docs/production/TIMING-STANDARD.md`; `docs/production/REAL-STUDIO-GAP-AUDIT.md`; `docs/production/STUDIO-TOOLCHAIN.md`; `docs/production/BG-PIPELINE.md`; `docs/production/EPISODE-PRODUCTION-CHECKLIST.md`; `docs/PIPELINE-TOOLS.md`; `skills/dream-girl-scene-builder/SKILL.md`.

## STANDING RULES (carried)
- Checkpoint-and-save law. No merge without owner say. Never use rejected/unapproved material. Skin-tone and likeness locks.
- Quezada dread tips are BLEACHED (white/blonde/pink/blue/multicolored ends) — fully dark dreads are drift.
- Never guess a number he could check — measure from files or cite sources.

> **Dec 14 2026:** the 12-dps floor above is superseded by the DRAWING-RATE LAW in AGENTS.md: scenes on ones (24 real drawings a second at 24 fps), 12 only where the study supports a hold. Measured by `tools/drawings/gate.py`.
