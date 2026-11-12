# Anime FPS + Consistency — Research, Grounded in Real Production

**Status: v1.1 — 2026-11-11 ~22:51 CT. v1.1 adds: tweening rule (owner 22:36 CT, §4 + §5) + measured timing numbers (timing lane f807c5ce, PR #69 — swirl sustained vs accent, eye snap-open 1f, zoom-punch 3f, transformation floor ~12s, pan/page-turn/thumb-stroke labelled unmeasured). Owner order 22:11 CT (FPS + consistency research) + 22:12 CT (thumb-stroke action timing).**
**Constraint: this research IMPROVES the working pipeline, it does not replace or restart it. The pipeline (built-in gen → grids → split cells → own-eyes gate → couple-at-a-time delivery → frame map) STAYS.**

Sources (all real, cited in-line): sakuga.kilnwp.com/process (frame-hold reference), expertbeacon.com (episode frame counts), the Japanese production overview at xn--vb0by3i87rf7b5sahb.na.to (in-betweens / threes / holds), gundamunofficial.com (Victory Gundam production interview — cuts + drawings per episode), ghibliaiart.org (Ponyo drawing counts), g-angle.com (full vs limited animation), catzye.com (Tezuka limited animation), laitimes.com (three-frame animation history), copyprogramming.com (studio FPS defaults), fantasticcartoon.com (ones/twos/threes, blink/head-turn frames), sakuga.fandom.com/wiki/Head_Rotation (head-turn drawing counts), manar-tawam.com (blink timing), animatedvideos.co (frame budgets per action), animationexplainers.com + brianlemay.com + rebusfarm.net + cursa.app (walk cycle timing, Richard Williams), souloftokyo.com + eathealthy365.com + otsulabs.com + github.com/nomadonatrip/production-bid-skill (settei / sakkan / genga / douga / timing-sheet pipeline).

---

## 1. Frames per second — how real anime actually run

**Playback is always 24 fps.** The only question per cut is how many of those 24 frames each drawing is held for.

| Shooting | Drawings / sec | What it is | Where real anime use it |
|---|---|---|---|
| **On ones** (1コマ撮り) | 24 | A new drawing every frame | Highlight cuts only — fight climax, transformation, hero shot, sakuga moments. Expensive in genga AND douga, spent deliberately, not everywhere. |
| **On twos** (2コマ撮り) | 12 | Each drawing held 2 frames | **The default for the large majority of a TV episode** — dialogue scenes, walk cycles, ordinary reaction shots. Motion still reads smooth; drawing count halved. |
| **On threes** (3コマ撮り) | 8 | Each drawing held 3 frames | Slower, calmer, or lower-priority cuts, often mixed with held poses and camera moves on the background layer instead of the character, to keep a scene's cost down without going fully static. |

**The history:** this is Tezuka's limited animation (Astro Boy, 1963). Disney averaged 24 drawings/second; Tezuka's team used as few as 8, reusing background cells, holding characters still while only mouths moved, and conveying motion through camera pans and sound. A 30-minute episode still needs thousands of drawings. The method stuck because it works — it is not a defect, it is the form.

**What the big studios actually do (grounded):**
- **TV anime (general):** mostly on twos (12/s) for the bulk of an episode, on threes (8/s) for slow/easy cuts, on ones (24/s) only for sakuga peaks. Production I.G, MAPPA, and Wit Studio default to 12 fps for dialogue-heavy episodes; Demon Slayer uses 24 fps during critical fight scenes; Jujutsu Kaisen reserves 24 fps for dramatic story moments.
- **Studio Ghibli (features):** dialogue at 8–12 fps, action at full 24. Ponyo (2008) — ~170,000 individual drawings for a 101-minute film, far above the typical anime average of 30,000–60,000. A single second of Ghibli footage may require 12–24 unique drawings. A good inbetweener produces 20–40 clean frames per day.
- **Victory Gundam (TV, production interview):** ~300–400 cuts per episode, ~3,500 drawings in practice (told 3,500, took more than 4,000; one episode director used ~6,000 and was scolded for it). The rule on that show was shooting on threes with no shading — and the restriction went away when a cut had a lot of key frames, because "when you have a lot of key frames, at that point you can't do it with threes."
- **A standard 20-minute TV episode:** ~3,000 hand-drawn frames (effective ~12 fps). At 12 fps over 20 minutes = 24,000 frames on screen, halved by shooting on twos to ~12,000 unique drawings in the loosest counting; the tighter production figure is ~3,000–4,000 drawings per episode. Either way: the episode is mostly twos, with threes for slow cuts and ones for peaks.

**Slow scenes (like a diary opening):** on threes + holds. A slow, calm cut does NOT need more drawings — it needs fewer drawings held longer, with the life carried by small moving parts (a blink, a hair follow-through, a page flutter) and camera moves on the background layer. The mistake is the opposite: drawing the same pose over and over and calling it movement. A hold is a hold — it must be *labelled* a hold in the timesheet, not dressed up as inbetweens.

**Our rule (wired in):** CUT 000A and the Opening run on **twos by default** (12 drawings/sec, a new drawing every 2 frames — the owner's delivery gate). Threes only for a labelled slow beat. Ones only for FX (sparkles, page-flutter peaks) and action peaks. The timesheet + contact sheet state the twos/threes/ones **per beat** — no beat without a stated rate.

---

## 2. Action timing — how many frames real actions take (grounded, not guessed)

Every number below comes from a cited source. **No more bullshit timing: every action's frame count comes from research, and the timesheet records it.**

| Action | Frames @ 24 fps | Drawings on twos | Source / note |
|---|---|---|---|
| **Blink (quick)** | ~4 frames | 2 | fantasticcartoon.com: "a quick blink might take four frames." |
| **Blink (casual)** | 7 frames (1 open, 1 inbetween, 2 closed, 2 inbetween, 1 open) | 3–4 | manar-tawam.com (AM lecture): favour the open position as an inbetween before the lid closes, and the closed position before it opens, or the two inbetweens read equal. |
| **Blink (with hold)** | 8–12 frames | 4–6 | animatedvideos.co frame budgets. |
| **Eye snap-open (dramatic)** | **1 frame** | 1 | **MEASURED (timing lane f807c5ce, Prism Nana henshin f613→f614):** the eyes go from closed to open in a single frame — no half-open in-between. A dramatic eye-open is a 1-frame snap, not a gradual opening. **The eye does not tween open — it snaps.** Use for transformation reveals and any "eyes snap open" beat. (The ~8f blink figures above are research-report only, NOT footage-verified.) |
| **Head turn (casual)** | 10–16 frames | 5–8 | animatedvideos.co. Range and attitude decide. |
| **Head turn (slow)** | ~24 frames | 12 | fantasticcartoon.com: "a slow head turn twenty-four." |
| **Head turn (front → profile)** | 16 frames total, 5 drawings | 5 | sakuga.fandom.com/wiki/Head_Rotation: frame 3 is the centre (drawn first), then frame 2 from frames 1+3, then frame 4 from frames 3+5. Most head turns only get two inbetweens (start + end). A character usually drops their head and blinks as they turn — a slight head drop is almost always better than a robotic turn. Blinks and turns are usually both done on 3s. **Our rotation (CUT 000A R-01–R-03 + R-01-IB = 4 drawings) matches the production pattern (start + end + 2 inbetweens).** |
| **Eye dart** | 2–3 frames | 1–2 | manar-tawam.com. Very quick and narrow. |
| **Quick reach (hand)** | 6–10 frames | 3–5 | animatedvideos.co. |
| **Walk step (natural)** | 12 frames per step (24-frame cycle = 2 steps/sec) | 6 per step / 12 per cycle | Richard Williams, *The Animator's Survival Kit* (via animationexplainers.com, brianlemay.com, rebusfarm.net, cursa.app): "walk on twelve." Fast walk 8 frames/step; relaxed stroll 16; slow deliberate step 24 (one step per second). On twos a 24-frame cycle needs 12 drawings. |
| **Anticipation** | 4 frames the other way | 2 | html-anime-timing: anticipation is a small opposite move, 4–8 frames, on the silhouette. |
| **Impact** | 2–4 frames | 1–2 | animatedvideos.co: the impact lands within 2–4 frames; let the settle carry the feel. |
| **Facial take** | 5 anticipation (squash) + 3 stretch (action) + 2 settle | 5 | navone.org tutorial breakdown. |
| **Settle (after an action)** | 10–20+ frames | 5–10 | animatedvideos.co. After an action settles, hold at least 12 frames; inside a hold, a 2-frame blink or hair follow-through is allowed — do not keep tweening the pose. |
| **Thumb stroke (small deliberate hand motion)** | 12–24 frames total | 6–12 | **First application — owner correction 22:12 CT.** No source counts a thumb stroke directly; the grounded analogue is a small deliberate hand motion: a slow head turn is ~24 frames, a quick reach is 6–10. The current CUT 000A stroke (S-03→S-10) is 16 frames — inside the range. **The problem is SPACING, not duration:** the thumb barely moves per drawing. The fix (T-01/T-02/T-03, inserted after S-10) extends the stroke by 6 frames (to ~22 total) AND each new drawing moves the thumb roughly 1/3 of the remaining page edge further along, so the travel is visible. Each T frame must show a visibly different thumb position — if it is in (nearly) the same place as the previous frame, it is a hold, not an inbetween, and it is redrawn, not passed. **NOT measured from footage** (timing lane f807c5ce — no clip found; scenes to measure: Death Note notebook, Your Name diary, Violet Evergarden letters). The 12–24f is an analogue estimate, not a measurement. |

**Spacing is the point.** Timing is how long an action takes (frame count); spacing is where the positions fall inside that duration. Close-together positions = slow; far-apart positions = fast. A thumb that moves 2 pixels per drawing over 8 drawings is not a stroke — it is a near-still, no matter how many frames it spans. Every inbetween must move the figure a readable distance from the previous drawing (the owner's movement gate, 21:54 CT).

---

## 3. Consistency — how real anime keep hundreds of drawings on-model

**The system (Japanese TV anime, per cut):**
1. **Storyboard (絵コンテ / e-konte)** — director-drawn panel-by-panel breakdown. The blueprint for everything that follows.
2. **Design / settei (設定)** — before a single frame is animated, every character gets fully designed: on-model sheets (front/side/back/3/4), proportion guide, expression sheet, color codes (e.g. Y-91). These model sheets are the reference every animator follows. They are the blueprint the sakkan uses to adjust proportions during production.
3. **Layout (LO / genzu)** — detailed staging per cut (character positions, camera movement, background composition), drawn by the animation director or a key animator.
4. **Enshutsu (演出)** — the episode director reviews every layout, marks corrections directly on the drawings, and approves them before anything moves on. Nothing proceeds without this sign-off.
5. **Key animation (原画 / genga)** — key animators draw the most important frames: start, end, and major points of an action. The quality of the genga determines the quality of the final animation. Key animators draw ~2–3 frames; inbetweeners fill the remaining 6–10 between them.
6. **Animation direction / sakkan (作画監督 / 作監修正)** — the animation director reviews ALL key animation and corrects it for on-model consistency. Corrections are drawn on coloured paper: episode-director corrections on yellow, animation-director / character-designer corrections on blue, with a note explaining the desired change. **Sousakkan (総作監)** — correction of the correction, the final check of all key drawings before they pass to genga, used when a cut needs a lot of changes.
7. **In-between animation (動画 / douga)** — inbetweeners draw every frame between the keys, interpolating position along the path the key animator implied. By far the largest headcount on a production; often outsourced (South Korea, China, Philippines, Vietnam).
8. **Douga check** — a QC pass on the inbetweens.
9. **Digital ink & paint (仕上げ / shiage)** — drawings scanned and coloured to the pre-approved colour schemes.
10. **Compositing (撮影 / satsuei)** — character animation, backgrounds, CGI, and effects combined into the final shot.

**The timing sheet (タイムシート / taimu shīto)** is the control document: a grid with one row per frame, listing which drawing goes on each frame, the dialogue broken down frame by frame for lip sync, and the camera instructions. It is the plan that lets a few drawings be spread across a full episode.

**How a cut is measured:** anime is measured in **cuts (カット)**, not shots. A typical TV episode is ~300 cuts.

---

## 4. How this wires into OUR pipeline (explicit, systematic — not ad hoc)

| Real production role | Our equivalent | What it means in practice |
|---|---|---|
| **Settei (model sheets)** | Our approved sheets + portraits | Tammy V4 sheet, cast sheets, approved portraits, good clip art. **Binding likeness standard (owner 22:08 CT):** if a generated image does not trace back to an approved portrait/sheet, it does not ship. |
| **Sakkan (animation director correction)** | Our own-eyes gate | Every frame is gated by own-eyes against the settei BEFORE it counts. The gate is systematic: likeness (does it trace to the sheet?), movement (does it move a readable distance from the previous drawing?), and palette (does it match the cut's selective-color treatment?). A frame that fails any of the three is redrawn, not passed. The owner is the final sakkan on movement — he confirms each couple. |
| **Sousakkan (correction of the correction)** | The owner's correction loop | When the owner flags a frame (L-08 spine, thumb stroke), the fix is a named replacement/insertion in the frame map — never a silent re-do, never a retroactive break of a confirmed cut. |
| **Genga (keys)** | Our storyboard panels + hero keys | The real panels on main (P-001–P-057) are the keys. Never a regenerated key as the anchor (stale-clone lesson, 21:57 CT). |
| **Douga (inbetweens)** | Our generated inbetweens | Each its own generated drawing from the neighbouring keys, same method, same eye-gate. No interpolation, no sliding, no hold-with-camera-move, no RIFE as a drawing substitute. **Tweening (owner 22:36 CT, BINDING):** each inbetween is a clean solid drawing at a point on a tween curve — snappy easing (slow-in/slow-out), squash/stretch, overshoot, anticipation (TikTok tweening trend style: Alight Motion / CapCut / Flipaclip / ToonSquid) — NOT a blend of the two keys, NOT interpolated. The drawing stays clean and solid; it moves along a path, it does not warp or melt. The tweening feel is carried in the drawing (overshoot/squash/stretch/anticipation drawn into the cell) + at assembly (eased hold-weighting). |
| **Taimu shīto (timing sheet)** | TIMESHEET-000A.md (+ per-cut timesheets) | Records per beat: frames, twos/threes/ones, hold lengths, and the grounded frame budget for each action (from §2 above). No beat without a stated rate. |
| **Exposure sheet / frame map** | FRAME-MAP-000A.md | The single source of truth for play order, insertions, replacements, and the resume point. The parent owns it. |
| **Layout (genzu)** | The panel + the cut's staging notes | The panel defines the staging; the timesheet records the camera/layer moves. |

**What changed in the pipeline (improvements only — nothing replaced):**
- The timesheet + contact sheet now state the twos/threes/ones **per beat** (was: a single global "on twos" note).
- Every action's frame count now comes from the §2 table (grounded research), not from a guess. When a new action appears, look it up here first; if it is not in the table, research it before drawing it — do not invent a count.
- The own-eyes gate is now a named three-check sakkan pass (likeness / movement / palette) instead of an ad-hoc look.
- The thumb-stroke fix (T-01/T-02/T-03) is the first application: spacing, not just count, is the gate.

**What did NOT change:** built-in gen → grids → split cells → own-eyes gate → couple-at-a-time delivery → frame map. No new tool. No restart. The couples keep flowing.

---

## 5. Per-effect timing — each effect/motion gets the frames IT deserves (owner correction 22:25 CT)

**The rule: NOT everything gets 3, 4, or 5 frames.** A quick sparkle gets a few frames; a swirl gets many; a transformation gets many; a thumb stroke gets what a thumb stroke takes. Vary the timing per effect/motion. Every number below comes from a cited source or a labelled analogue. **No more uniform timing.**

| Effect / motion | Frames @ 24 fps | Drawings on twos | Source / note |
|---|---|---|---|
| **Sparkle burst (flash)** | 2–6f (on ones) | 2–6 | Impact frames are 1–2 extreme frames; a sparkle burst is the same family (quick flash). Our X-12 light burst is held 6f. A sparkle that *implodes* first is slow-then-fast: exposure 7,2,2,2,2,2,2,1,1,1,1,1,1 (Clip Studio sparkle tutorial — implosion slow at the start, fast at the end; explosion on ones). |
| **Swirl (build → peak → resolve)** | 24–36f (1–1.5s) | 12–18 | Ferngully fairy flying-effects production doc (Sari Gennis, 1990): when a flying trail stops suddenly, it "divides roughly into two or more pieces, swirling and dissipating away from the body in approximately 12–20 frames. Kind of a 'tulip effect' like a swirling air current as it dissipates." The trail is animated on 2's if the character is on 2's; the sparkle "friendlies" follow a loose spiral path, meander and lag behind on 2's, never catch up (no less than 3, averaging about 5 on screen at any one time). The dissipate phase alone is 12–20f — so a full build → peak → resolve arc is 24–36f. **First application (owner correction 22:25 CT):** our Y swirl was 6 cells (12f, build only) — too short. Y-07–Y-12 extends it to 12 cells = 24f = 1s, the floor of the range: Y-07/Y-08 full peak, Y-09/Y-10 starting to resolve (emblems drifting outward, spacing widening), Y-11/Y-12 dissipating (fewer emblems, trailing off — the "tulip effect"). **MEASURED distinction (timing lane f807c5ce):** a SUSTAINED transformation swirl is **279f / 11.64s** (Prism Nana henshin f68–f347, silhouette enveloped in a swirling sparkle field). The 24–36f above is a SHORT ACCENT swirl (Ferngully estimate, NOT footage-verified). Do not conflate them: do not use 279f for an accent swirl, do not use 24–36f for a transformation swirl. Our Y swirl (12 cells = 24f) is the short accent kind. |
| **Page turn** | 12–24f | 6–12 | Analogue (no source counts a page turn directly): a small deliberate hand motion, same class as the thumb stroke / head turn (12–24f). **NOT measured from footage** (timing lane f807c5ce — no clip found; all book/hand tags empty on sakugabooru, YouTube blocked). Scenes to measure: Death Note notebook, Your Name diary, Violet Evergarden letters. Do not invent a number. |
| **Thumb stroke** | 12–24f total | 6–12 | See §2. The fix is SPACING, not duration (T-01/T-02/T-03 extend the stroke to ~22f; each frame moves the thumb ~1/3 of the remaining edge). **NOT measured from footage** (timing lane f807c5ce — no clip found). |
| **Transformation** | 16–40 SECONDS of screen time (384–960f) | Bank shots + held cels + effects (NOT unique drawings per frame) | Sailor Moon, timed: original anime Usagi 40s, Ami 16s, Rei 16s, Makoto 17s, Minako 20s; Crystal Usagi 57s, others 37–39s. JSTOR/Saito: Momo ~23s, Sailor Moon S1 ~40s. Structure: invocation → light activation → clothing dissolution → gradual reassembly (boots → skirt → gloves → collar → accessories, each with a sparkle) → final pose. Transformations are LONG and mostly reused bank shots / held cels — that is why they can be 40 seconds. **MEASURED (timing lane f807c5ce):** TV henshin — Prism Nana 738f / 30.78s (invocation 41f, flash 27f, swirl 279f, costume 113f, face/tiara 125f, reveal pose 65f, weapon+final pose 87f), Black Clover 608f / 25.36s; Sailor Moon game FMVs 12.27–14.03s (Chibiusa 12.27s, Usagi 12.53s, Mercury 14.03s). **Measured range: 12.27–30.78s. The 16s floor above is too high — the shortest measured transformation is 12.27s.** Scope the 16–40s range to TV-anime henshin; short/game transformations run ~12–14s. **For Ozzie's transformation (do-rag → #BEAUWAY → #DEADBEAU):** plan it as a multi-second sequence; the research floor is ~16s for a full transformation, and a shorter "quick" transformation is still several seconds. The exact length is an owner call per cut. |
| **Camera pan (slow)** | 48–120f (2–5s) | BG plate (no character drawings) | X-sheet example: camera fixed for 2s, then pans for 4.5s (108f). A slow pan runs several seconds — it is a background-layer move, not character drawings. **NOT verified from footage** (timing lane f807c5ce — no sustained pan found in 7 clips; all static locked-off shots + cuts, confirmed by phase-correlation motion analysis). The 48–120f is an estimate. Canonical scene to measure: the Forest panorama pan in Princess Mononoke (Scene 316). |
| **Zoom-in / track up (T.U.)** | 24–72f (1–3s) | BG plate + held character | Track up/back is a percentage change in frame size (e.g. 100 → 90) over the cut's length, with fairing (slow in/out) at the ends. A quick track back (Q.T.B.) is <9 frames with fairing at the end. **MEASURED zoom-punch (timing lane f807c5ce):** 3f @15fps / 0.20s (≈5f @24fps) — the moon scales from ~9px to full-frame (~240px) in 3 frames (Sailor Moon game FMV MK_01, Usagi transformation). A rapid scale-up punch, not a slow zoom. A *slow* zoom-in was NOT found in footage — the 24–72f above remains an unverified estimate. |
| **Fade / dissolve** | 24–48f (1–2s) standard; dip 8–16f; short dissolve 6–12f | Compositing (satsuei), not drawings | Wikipedia (Dissolve): fades and dissolves typically 1–2 seconds (24–48f); short dissolves 6–12f soften hard cuts. Flashboards: dip to black 8–16f; scene ending 1–2s; end of a film 3–6s. Boris FX: standard dissolve 24–48f. |
| **Logo appearing** | 2–4f pop + hold ≥12f | 1–2 (pop) + hold | Analogue: the pop is an impact-frame-class event (1–2f); the hold follows the ≥12f hold rule so the logo reads. The title card is a held shot. |

**How this changes the timesheet:** every effect/motion in a cut now carries its own frame budget from this table (or a labelled analogue), recorded per beat. A cut's timing is a *mix* — the sparkle is on ones, the swirl is on twos for a full second, the transformation is bank shots + holds, the pan is a BG-layer move. Framerate modulation *within* a single cut is the norm in real anime (a thrown weapon snaps on ones, a lumbering giant crawls on threes or fours, an impact holds a single drawing for several frames; a fast foreground effect can run on ones while a large slow object runs on twos).
