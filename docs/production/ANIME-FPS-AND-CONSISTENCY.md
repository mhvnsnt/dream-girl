# Anime FPS + Consistency — Research, Grounded in Real Production

**Status: v1.0 — 2026-11-11 ~22:13 CT. Owner order 22:11 CT (FPS + consistency research) + 22:12 CT (thumb-stroke action timing).**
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
| **Head turn (casual)** | 10–16 frames | 5–8 | animatedvideos.co. Range and attitude decide. |
| **Head turn (slow)** | ~24 frames | 12 | fantasticcartoon.com: "a slow head turn twenty-four." |
| **Head turn (front → profile)** | 16 frames total, 5 drawings | 5 | sakuga.fandom.com/wiki/Head_Rotation: frame 3 is the centre (drawn first), then frame 2 from frames 1+3, then frame 4 from frames 3+5. Most head turns only get two inbetweens (start + end). A character usually drops their head and blinks as they turn — a slight head drop is almost always better than a robotic turn. Blinks and turns are usually both done on 3s. |
| **Eye dart** | 2–3 frames | 1–2 | manar-tawam.com. Very quick and narrow. |
| **Quick reach (hand)** | 6–10 frames | 3–5 | animatedvideos.co. |
| **Walk step (natural)** | 12 frames per step (24-frame cycle = 2 steps/sec) | 6 per step / 12 per cycle | Richard Williams, *The Animator's Survival Kit* (via animationexplainers.com, brianlemay.com, rebusfarm.net, cursa.app): "walk on twelve." Fast walk 8 frames/step; relaxed stroll 16; slow deliberate step 24 (one step per second). On twos a 24-frame cycle needs 12 drawings. |
| **Anticipation** | 4 frames the other way | 2 | html-anime-timing: anticipation is a small opposite move, 4–8 frames, on the silhouette. |
| **Impact** | 2–4 frames | 1–2 | animatedvideos.co: the impact lands within 2–4 frames; let the settle carry the feel. |
| **Facial take** | 5 anticipation (squash) + 3 stretch (action) + 2 settle | 5 | navone.org tutorial breakdown. |
| **Settle (after an action)** | 10–20+ frames | 5–10 | animatedvideos.co. After an action settles, hold at least 12 frames; inside a hold, a 2-frame blink or hair follow-through is allowed — do not keep tweening the pose. |
| **Thumb stroke (small deliberate hand motion)** | 12–24 frames total | 6–12 | **First application — owner correction 22:12 CT.** No source counts a thumb stroke directly; the grounded analogue is a small deliberate hand motion: a slow head turn is ~24 frames, a quick reach is 6–10. The current CUT 000A stroke (S-03→S-10) is 16 frames — inside the range. **The problem is SPACING, not duration:** the thumb barely moves per drawing. The fix (T-01/T-02/T-03, inserted after S-10) extends the stroke by 6 frames (to ~22 total) AND each new drawing moves the thumb roughly 1/3 of the remaining page edge further along, so the travel is visible. Each T frame must show a visibly different thumb position — if it is in (nearly) the same place as the previous frame, it is a hold, not an inbetween, and it is redrawn, not passed. |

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
| **Douga (inbetweens)** | Our generated inbetweens | Each its own generated drawing from the neighbouring keys, same method, same eye-gate. No interpolation, no sliding, no hold-with-camera-move, no RIFE as a drawing substitute. |
| **Taimu shīto (timing sheet)** | TIMESHEET-000A.md (+ per-cut timesheets) | Records per beat: frames, twos/threes/ones, hold lengths, and the grounded frame budget for each action (from §2 above). No beat without a stated rate. |
| **Exposure sheet / frame map** | FRAME-MAP-000A.md | The single source of truth for play order, insertions, replacements, and the resume point. The parent owns it. |
| **Layout (genzu)** | The panel + the cut's staging notes | The panel defines the staging; the timesheet records the camera/layer moves. |

**What changed in the pipeline (improvements only — nothing replaced):**
- The timesheet + contact sheet now state the twos/threes/ones **per beat** (was: a single global "on twos" note).
- Every action's frame count now comes from the §2 table (grounded research), not from a guess. When a new action appears, look it up here first; if it is not in the table, research it before drawing it — do not invent a count.
- The own-eyes gate is now a named three-check sakkan pass (likeness / movement / palette) instead of an ad-hoc look.
- The thumb-stroke fix (T-01/T-02/T-03) is the first application: spacing, not just count, is the gate.

**What did NOT change:** built-in gen → grids → split cells → own-eyes gate → couple-at-a-time delivery → frame map. No new tool. No restart. The couples keep flowing.
