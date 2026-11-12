# CONSOLIDATED PIPELINE — Dream Girl: The Immersion System

**Owner order (11:02 CT Nov 12):** keep researching (Family Guy / Disney principles and everything like it) and wire it ALL up into the repo, in the top industry-standard things for it, so we can make this actual show. COMBINE it with ALL the research from all the different YouTube videos and all the other open-source and full-stack and industry-standard stuff we have pulled in — Toon Boom, Tahoma2D, 3D, all the Studio Ghibli stuff, all the production full-stack network stuff — wired all up — and USE ALL OF IT.

**Scope correction (owner 11:04 CT Nov 12 — binding):** "It's not just about the Family Guy hand mouth motion and all that. It's way more than that, bro. It's everything we're missing. It's everything." The Family Guy example was ONE instance of a larger thing: our show does not yet feel like a real, smooth, immersive world. The smoothness/immersion system is ALL of this, researched and wired up together.

**The rule going forward (owner 11:04 CT):** when the owner names a thing (Family Guy smoothness, a camera orbit, a slow-mo punch), that thing is an EXAMPLE of a larger system, not a single technique to implement. Research the SYSTEM it belongs to. Never reduce his direction to one trick. If you catch yourself writing "the fix is X" for a direction he gave, stop — the fix is the system X belongs to.

## 0. The pipeline end to end (one page)

| Stage | What happens | Owning doc | Status |
|---|---|---|---|
| 0. Scene direction | Idea → shots → timestamps → camera → actions → dialogue → references → final prompt | `skills/dream-girl-scene-builder/SKILL.md` + `project-bible.md` | WRITTEN, staging now (PR #83) |
| 1. Pre-production (Arc standard) | Storyboard → e-konte → layout → animatic → picture lock → layout pass | `docs/production/PREPRODUCTION-PIPELINE.md` | Doc DONE; animatic + 26 panels + picture lock + layout pass OWED |
| 2. Production — 2D douga | Grid method, one thing per piece, 12 dps floor, ones for action | `docs/production/STUDIO-ARCHITECTURE.md` §10 | IN USE (000A v5, 000B v1, 000C v3) |
| 3. Production — 3D rig | Tammy rig (v4 fix in flight), guys' rigs, Grease Pencil overlay | `docs/production/VIDEO-TUTORIAL-METHODS.md` | IN USE; rig v4 face FIX in flight |
| 4. Movement system | 12 principles, mixed shooting rates, broken rhythm, tweening | §2–§3 below | PARTIAL (rules in use; per-principle demos OWED) |
| 5. Camera | Orbit, mapping, fisheye, Aeon Flux angles | `docs/production/INDUSTRY-PIPELINE.md` §6 + §7 below | METHOD logged; demos OWED (000D v2 is the start) |
| 6. Satsuei (compositing) | Shadow layer, lighting, DOF, LUT, grain — Natron | §4 below | **BIGGEST MISSING STAGE — OWED** |
| 7. Sound | Leitmotifs, SFX library, spotting, temp score | §8 below + `~/workspace/_music-sound-production-20261112/REPORT.md` | RESEARCH done; library + themes + temp score OWED |
| 8. QC + delivery | Frame-map gate, rejection list, full-tree verify, API read-back | `docs/production/STUDIO-ARCHITECTURE.md` + QC checklist | IN USE |
| 9. Consistency system | Sanji method: lock the still, identity block, element matrix | `docs/production/INDUSTRY-PIPELINE.md` §14 | METHOD mapped; DG template in the skill |

## 1. Why smooth feels real — the immersion mechanism

From `docs/production/FAMILY-GUY-SMOOTHNESS.md` (verified research, Nov 12):

1. **Perception threshold (10–12 images/sec).** The human visual system processes ~10–12 individual images per second as separate pictures. Beyond that, the brain perceives MOTION, not a slideshow. Below 24fps, motion reads stuttery.
2. **Persistence of vision (~1/10–1/16s retinal retention).** A new image arriving before the old one fades merges with it — the brain reads continuous movement.
3. **Beta movement.** Two similar objects in different positions read as ONE object moving between them. The brain invents the in-between.
4. **Consistent timing + squash-and-stretch.** Deliberate frame counts per movement (Family Guy's exposure sheets: 48f vs 12f). Choppy holds break the illusion because the brain notices the object STOP being a moving object and become a still picture again.

**Synthesis:** smoothness is not one number. It is (a) enough drawings per second that the brain never drops back to seeing stills (12 dps floor, 24 dps action — V2/V3/V4 standard), (b) deliberate timing per movement (exposure-sheet discipline), (c) squash-and-stretch + follow-through so motion has weight, and (d) the right language per moment. A flat 2D drawing feels like a real world when NOTHING in the motion reminds the brain it is looking at stills.

**The two languages (Family Guy vs anime — ONE piece of the system, not the whole thing):**

| Moment | Language | Why |
|---|---|---|
| Dialogue / drama / diary (Tammy at the desk, Quezada's mirror point) | Family Guy: hand + mouth motion | Acting lives in the hands (writing, pointing, holding things close) and the mouth (lip sync). Body mostly still. |
| Storytelling / character moments (Tammy walking, Terico's shrug, Ozzie's laugh) | Anime: full-body language | Posture, weight, whole-body movement tells the story. The shrug IS the body. |
| Action beats (Boochie sword, Montray trick, Quezada Stand) | Anime: full-body + action | Full-body movement, smear frames, impact frames, broken rhythm. Ones (24 dps). |
| Realization / shock (sketchbook-to-real transition) | Anime: full-body + fps ramp | World goes sketchbook (12fps) while the camera orbits, then ramps to full color real anime (24 → 40/48+ fps). FPS = character arc. |

**Family Guy's verified numbers:** delivery 24 fps (23.976 broadcast). Drawings-per-second NOT verified — never quote a dps number for Family Guy. Exposure-sheet timing (MacFarlane, Pardon My Take, Mar 2026): "Is this 48 frames? Or is this 12 frames?" 10 months–1 year per 22-min episode. Method: S1–5 traditional + digital ink-and-paint; S6–7 Wacom Cintiqs; S8–9 fully digital, hand-drawn layouts; S10+ vector-based, kept the traditional look. Toon Boom Harmony (frame-by-frame + puppet rig, built-in auto lip-sync, 3D camera). MacFarlane: "there's just no shortcut... it looks like a computer did it."

## 2. Disney's 12 principles IN FULL (each mapped to Dream Girl)

Every principle, how it applies to Dream Girl, and its demo status. A principle with no demo on a Dream Girl character is NOT wired up yet.

| # | Principle | What it is | Dream Girl application | Demo status |
|---|---|---|---|---|
| 1 | Squash and stretch | Deforming a form on acceleration/deceleration gives weight and flexibility; without it, motion is stiff and lifeless | Boochie sword arc-peak robe + body squash; Terico shrug peak; Montray land impact squash | OWED (spec: Terico shrug or Montray land) |
| 2 | Anticipation | A movement in the opposite direction before the main action, so the audience reads what is coming | Quezada point wind-up; Boochie draw wind-up; Ozzie laugh build | PARTIAL — Boochie sword v1 HAS wind-up (K-01..K-04, approved) |
| 3 | Staging | Present each idea clearly — silhouette, composition, camera — so the audience sees exactly what matters | Clear silhouettes; selective color (character in color, world B&W/pink); production grids on every piece | IN USE (grids + selective color in 000A/000B/000C) |
| 4 | Straight-ahead vs pose-to-pose | Straight-ahead = draw frame by frame forward (wild, organic); pose-to-pose = key poses first, then inbetweens (controlled) | Grid method = pose-to-pose; draw-on (pen line drawing the panel) = straight-ahead | IN USE (both, per beat) |
| 5 | Follow-through + overlapping action | Nothing stops all at once — hair, clothes, props keep moving after the body stops; parts move at different rates | Hair follow-through (Wiggle 2 chains in the rig), robe, dreads, Boochie's dragon jacket | PARTIAL — rig hair physics video shown (v3 wind test); douga follow-through OWED |
| 6 | Slow in / slow out | Ease in and out of poses — more drawings near the extremes, fewer in the middle (the tweening curve) | TikTok tweening rule: clean, solid, snappy, bouncy, easing, squash/stretch, overshoot | RULE IN USE; per-beat ease demo OWED |
| 7 | Arcs | Natural movement follows arcs, not straight lines — hands, swords, thrown objects | Sword arc (Boochie K-16 arc peak), hand paths, Montray board trick arc | IN USE (sword arc peak, approved) |
| 8 | Secondary action | A second action supporting the main one — it must not overwhelm it | Hair, clothes, props, background life (000D mobile turning, galaxy stars drifting, plush mobile) | PARTIAL — 000D has mobile/stars; systematic secondary action OWED |
| 9 | Timing + spacing | The number of frames (timing) and where drawings sit between poses (spacing) IS the acting | Exposure-sheet discipline; 48f vs 12f per movement; broken/glitchy rhythm for impact (hold → snap → unexpected beat) | IN USE (sword beat broken rhythm, approved) |
| 10 | Exaggeration | Push poses, expressions, and impacts past realism so they read — NOT distortion for its own sake | Impact frames, smear frames, slow-mo punch face displacement (face deforms on impact) | SPEC LOGGED (slow-mo punch + face displacement); demo OWED |
| 11 | Solid drawing | Volume, weight, balance, anatomy — a character must read as a solid form in 3D space, from any angle | Anatomy via MediaPipe measurements; Grease Pencil overlay trace; rig v4 fix (body shape, face, anatomy from the 9 owner portraits) | METHOD IN USE; rig v4 fix IN FLIGHT |
| 12 | Appeal | A character must be readable and charming at a glance — clear design, clear personality in the pose | Likeness lock (approved portraits/sheets only); character readability in every frame | IN USE (likeness lock, gate vs approved cells) |

## 3. Mixed shooting rates — different parts, different rates

ONE piece of the system, not the whole thing. Different parts of the character shot on different rates:

- **Dialogue:** mouths + hands on ONES (24 dps at 24fps) during dialogue — the acting is in the mouth and hands, so they get the most drawings. Body on TWOS (12 dps) — it mostly holds.
- **Drama / quiet moments:** body on twos (12 dps); slow beats on threes ONLY when labelled as a slow beat.
- **Action:** everything on ONES (24 dps at 24fps). Action test agreed with the owner: one action beat rendered at 48fps (every frame a real drawing, no interpolation) next to the 24fps version; he judges. At 48fps on ones = 48 dps; at 60fps on ones = 60 dps — both beat his 42 dps target.
- **Rule:** the rate is chosen PER BODY PART PER BEAT, recorded on the cut's timesheet — never a single rate for the whole cut, never a guess.

Demo status: OWED. The smoothness demo spec (FAMILY-GUY-SMOOTHNESS.md §4): same beat twice side by side — LEFT choppy (6 dps, long holds, no squash-and-stretch), RIGHT smooth (12 dps twos body, hand/mouth on ones, squash-and-stretch + follow-through). Terico shrug or Tammy writing. 4s each, 24fps. Owner judges which one feels like a real world.

## 4. Satsuei (compositing) — the biggest missing stage

**The gap:** CUT 000A v5 and CUT 000B v1 are ASSEMBLED, not composited. No depth, no atmosphere, no light integration. This is a huge part of why things feel flat instead of like a world. From the music/sound/production research (Nov 12): "Much of what viewers praise as beautiful animation is actually compositing work."

**The Dream Girl satsuei recipe (Natron — free, in the toolchain; the After Effects equivalent):**
1. Background + cels + FX layers stacked.
2. Shadow layer via magenta masks (Ghibli method).
3. Lighting gradient (soft-light / multiply).
4. Light shafts (radial blur) where the scene calls for them.
5. Dappled light (fractal noise + posterize).
6. Depth of field (background softens, character stays sharp).
7. LUT + film grain (the handmade finish — grain is what keeps it from reading as clean CG).

**Test:** run CUT 000B v1 through the satsuei stage, compare own-eyes against the assembled version. If the composited version does not read as a deeper, more atmospheric world, the stage is not working yet.

**Status: OWED.** Natron is wired as the AE equivalent (industry pull-in). No satsuei run has been done yet. Free AE plugins (OLM Smoother + F's plugins) are the alternative route.

## 5. The animatic — we skip it, and it shows

**The gap:** Dream Girl has NO animatic at all. The storyboard is 31 of 57 panels; the cuts are timed per cut, never felt as a whole. Timing and rhythm are guessed per cut instead of felt across the Opening.

**Build:** the Opening animatic + cue sheet — 31 panels + 20 pages → a timed story reel with a music/SFX cue column per cut. Konte counts + VOX lines timed to the reel. This is the step where the owner hears and feels the whole Opening before the next douga frame is drawn.

**Status: OWED.** (Top-5 action from both the video-study and the music research.)

## 6. Secondary action EVERYWHERE — the world keeps moving

Not just hands. Hair follow-through, clothes, props, background life. The world keeps moving even when the character holds — that is what makes it feel like a world instead of a stage with a puppet on it.

- **Hair:** follow-through on every head move (rig Wiggle 2 chains; douga hair drawn per frame on the beat's rate).
- **Clothes:** robe, jacket, dress — drape, wrinkle, and settle AFTER the body stops (Marvelous Designer method, Blender cloth sim as the free equivalent).
- **Props:** vinyl record spinning, diary pages settling, tablet glowing, phone lighting up.
- **Background life:** 000D's plush mobile turning slowly (twos), galaxy stars drifting (threes), string lights, projector stars. A room with NO moving background reads as a painting; a room with slow background motion reads as a place.

**Status: PARTIAL.** 000D has mobile + stars. Systematic secondary action across cuts is OWED.

## 7. Camera — a real camera in a real space

Moving/orbiting cameras, real camera feel, camera mapping, fisheye, Aeon Flux angles. CUT 000D v2 is the start (owner 10:52 CT Nov 12): pan across the room → orbit into the wigs → into the plushes → into the posters → into the art tablet; smooth, continuous, real-camera feel; LOTS OF DRAWINGS.

- **Camera mapping (Mononoke method):** 2D painted artwork projected onto 3D geometry — the camera moves through the scene with real parallax/depth while it still reads as a 2D painting. Areas to map: Tammy's room, the skate park, the school, the forest, the diary world.
- **Camera-O-Matic (Studio Orange):** camera-dependent deformation — shape keys driven by camera angle; the face reads perfectly from the director-controlled angle.
- **Orbit + reveal (Sanji method):** camera orbiting around a room, revealing the people around the subject — the reveal timing is the direction.
- **Perspective:** 1/2/3/5-point, fisheye, forced perspective, fight-scene foreshortening. Standing bar: NO bad or amateur perspective in any Dream Girl frame.
- **Slow-mo punch + face displacement:** a punch landing in slow-mo with the face deforming/distorting on impact (smear frames? impact frames? face warp? squash on the impact point?). Demo on a Dream Girl character. Slow-mo timing/frame counts (anime vs live action) researched alongside.

**Status: METHOD LOGGED** (`INDUSTRY-PIPELINE.md` §6, §9.2). Demos OWED: 000D v2 camera, camera-mapped room, slow-mo punch + face displacement, orbit method wiring.

## 8. Sound — half the immersion

Sound is half the immersion. A silent smooth clip still feels like a flipbook; a scored, Foley'd clip feels like a world.

- **Leitmotif map:** one theme per character that evolves (Your Name "Sparkle" model: delicate piano → full orchestra). Tammy = delicate piano; Quezada = "You Say Run" shape (quiet intro → drums flip a switch → main riff); Ozzie = jagged gear-shifts; Montray = rhythmic cells; Janae = bright chime.
- **Compose the Tammy theme first:** 30-second diary theme in MuseScore + BBCSO Discover (free, 34 instruments) as the test cue for CUT 000A.
- **Free sound library (`audio/SOURCE.md`):** Freesound CC0 (paper, pen scratch, footsteps, school, skate park, cicadas); Sonniss GDC bundles (royalty-free); Incompetech/FMA CC BY temp score. Licence rule: CC0 = gold, CC BY = credit, CC BY-NC = never, CC BY-ND = never. BBC Archive = reference only, NOT commercial.
- **Spotting:** composer + director + music editor watch the locked cut, log timecodes, emotional job, hit points. Most important call = where NOT to use music. Silence is rarely true silence (fluorescent buzz, wind, heartbeat). *Ma* = the meaningful pause.
- **Temp-score 000A + 000B to picture, then hold the spotting session.**

**Status: RESEARCH DONE** (`~/workspace/_music-sound-production-20261112/REPORT.md`, 63,904 B). Library + themes + temp score OWED. Voice refs 0/8 held — voice-weights lane owes them; visual clips do not block.

## 9. The research threads, consolidated

Every thread pulled in so far, in one place, each with its owning doc and demo status. Full detail lives in `docs/production/INDUSTRY-PIPELINE.md` (14 sections) — this table is the index.

| Thread | Owning doc | Free equivalent wired | Demo status |
|---|---|---|---|
| Sanji method (consistency as a system) | INDUSTRY-PIPELINE §14 + `skills/dream-girl-scene-builder/` | Method, not service (Higgsfield/Seedance/SeedAudio are credit/paid — NOT used) | SKILL WRITTEN, staging now; per-show skills in flight (9 child lanes) |
| Studio Orange (3D that reads 2D) | INDUSTRY-PIPELINE §3 | Blender cel shader, shape keys, hand-drawn face textures | Gemstone demos PARTIAL/FAIL (see §11); Orange lane running |
| Arc System Works (cel + limited animation) | INDUSTRY-PIPELINE §2 | Blender cel shader w/ vertex colors + handcrafted normals; UE base = NightSkyEngine / Lyra / SchwarzerblitzEngine | Scripts staged; Arc run 5 SOLO OWED (run 4 OOM-killed) |
| ufotable / Demon Slayer (layered effects) | INDUSTRY-PIPELINE §4 | Blender layered FX (aura, energy, speed lines, impact) | OWED |
| Disney Xerox + hand-cut effects | INDUSTRY-PIPELINE §9.3 | Pencil-line texture, hand-cut textures, multiplane depth | OWED (Xerox line demo + hand-cut rain demo) |
| Mononoke invisible CG + camera mapping | INDUSTRY-PIPELINE §6, §9.4 | Blender camera projection mapping | OWED (first mapped area: Tammy's room) |
| Rotoscoping (no credits, no caps) | INDUSTRY-PIPELINE §7 | Blender Movie Clip Editor + Grease Pencil, Natron Roto, RVM, SAM + OpenCV, DaVinci free Magic Mask, EBSynth, MODNet | OWED |
| Mocap done right | INDUSTRY-PIPELINE §13 | MediaPipe (local, free, no caps) + Mixamo + cleanup/retarget pipeline | CAPTURE DONE (72/72 frames); RENDER IN FLIGHT — DO NOT KILL |
| Marvelous Designer (cloth) | INDUSTRY-PIPELINE §9.6 | Blender cloth sim | OWED |
| Mielgo + owner's sketch-line style | INDUSTRY-PIPELINE §9.6 | Spider-Verse/Mielgo style BUT more line work, more sketch lines, less clean/CG | Direction logged; owner to SEND HIS OWN ART (pending) |
| Studio Ghibli methods | §4 + §6 above | Hand-painted backgrounds, Xerox line, hand-cut effects, Mononoke CG blending | OWED |
| Toon Boom Harmony | §1 above | Tahoma2D (carries the 2D role — OpenToonz blocked on no /dev/fuse), Krita, Grease Pencil | Harmony LICENCE activation OWED (owner decision); free equivalents wired |
| Family Guy smoothness | `docs/production/FAMILY-GUY-SMOOTHNESS.md` | — (research, not a tool) | Research DONE; choppy-vs-smooth demo OWED |
| Production pull-in batches | PRs #77–#81 (timing/xsheet, QC, Bible, staging, shot spec) | — | MERGED to main; gaps in §10 |
| AnimeInbet (clean inbetweening) | Video-study report | AnimeInbet (line-drawing inbetweening, no pixel blending) | TEST OWED (Quezada's point) |
| 48fps action test | FPS doc + §3 above | Blender render at 48fps, real drawings, no interpolation | OWED (Montray's trick) |

## 10. Full pipeline gaps — the closure list

From the pre-production audit (`PREPRODUCTION-PIPELINE.md` §2–§3) + the production pull-in gaps:

1. **Storyboard: 26 of 57 panels missing** (Act 1 P-017–P-033, Act 2 P-034–P-038, P-040, P-045–P-047).
2. **Frame maps not on main** (FRAME-MAP-000A.md, FRAME-MAP-000B.md — play-order source of truth only on cut branches + local workdirs).
3. **Cut specs 3 of 41 filled** (`episodes/ep01/cut-specs.json`).
4. **Voice references 0 of 8 held** (voice-weights lane; owner decision on donor clips).
5. **No picture lock.**
6. **No layout-pass artifact.**
7. **BGM/SE cues per cut missing; no cue sheet.**
8. **No animatic** (§5 above).
9. **No satsuei stage** (§4 above).
10. **Voice-route conflict (OWNER DECISION):** Cape Jones "never synthesized" rule vs konte §0.7 AI-voiceover slots + DELIVERY-SPEC Chatterbox.

## 11. Demo-status table (honest)

A technique with no demo on a Dream Girl character is NOT wired up. Statuses as of Nov 12, 11:05 CT:

| Demo | File | Status |
|---|---|---|
| Gemstone — Cycles diamond | `demo/industry-pullin/demo_gem_cycles_diamond.png` | PARTIAL PASS (material works, shape is a placeholder icosphere, noisy) |
| Gemstone — anime gem | `demo/industry-pullin/demo_gem_anime.png` | FAIL (reads as gray rock, needs KiraPaint gloss pass) |
| Gemstone — EL4CTEO toon sphere | `demo/industry-pullin/demo_toon_el4cteo.png` | PARTIAL PASS (2-band cel reads, no outline visible) |
| Stand glow orb | `demo/industry-pullin/demo_stand_glow.png` | FAIL (white blown-out disc, no bloom — Blender 5.2 moved Bloom to compositor) |
| Arc cel-shading demo | `demo/industry-pullin/build_arc_demo.py` | SCRIPTS STAGED; run 4 OOM-killed; run 5 SOLO OWED |
| Mocap capture | `demo/industry-pullin/mocap_scarlett_front_landmarks.json` (409,938 B) | DONE (72/72 frames, 0 gaps) |
| Mocap render | `demo/industry-pullin/mocap_run3` (proc) | IN FLIGHT since 15:43 CT Nov 12 (15/72 frames at 16:55 CT, ~4.8 min/frame) — DO NOT KILL |
| Framerate cheat demo | Camera-o-matic lane workdir | DONE but TEST-HEAD ONLY (beige egg — NOT a show deliverable, do not show the owner) |
| Camera-O-Matic demo v3 | Camera-o-matic lane workdir | IN PROGRESS (lattice fix) |
| Satsuei on 000B v1 | — | OWED |
| Opening animatic | — | OWED |
| Choppy-vs-smooth demo | — | OWED (spec in FAMILY-GUY-SMOOTHNESS.md §4) |
| Slow-mo punch + face displacement | — | OWED (spec logged) |
| Camera orbit (000D v2) | — | OWED (direction delivered to 000D lane) |
| Camera-mapped room | — | OWED |
| Xerox line + hand-cut rain | — | OWED |
| Per-principle demos (§2) | — | OWED (2 PARTIAL, rest OWED) |
| Tammy leitmotif (30s) | — | OWED |
| Free sound library | — | OWED |
| AnimeInbet test | — | OWED |

## 12. How to use this pipeline (make a cut, end to end)

1. **Direct the scene** with the skill: `skills/dream-girl-scene-builder/SKILL.md` — Idea → shots → timestamps → camera → actions → dialogue → references → final prompt. Bible: `project-bible.md`.
2. **Pre-production gate** (`PREPRODUCTION-PIPELINE.md` §4): storyboard panel exists, e-konte filled, layout done, animatic timed, picture lock, layout pass. NOTHING starts production on a cut that fails this gate.
3. **Produce the drawings** (grid method, one thing per piece, 12 dps floor, ones for action; or the rig, with Grease Pencil overlay + approved portraits as reference — never the model as its own reference).
4. **Move it with the 12 principles** (§2) at mixed rates (§3) — timing + spacing recorded on the timesheet per movement.
5. **Shoot it with a real camera** (§7) — orbit, mapping, perspective; never a flat slide.
6. **Composite it** (§4 satsuei) — shadow, light, DOF, LUT, grain. Assembled is not done; composited is done.
7. **Score it** (§8) — leitmotif, SFX, spotting; temp-score before the spotting session.
8. **Gate it** — frame-by-frame against the frame map + rejection list, own-eyes, hair/likeness checked against approved cells. Then stage (full-tree verify + API read-back), then show the owner.

## Sources + licence

- Sanji Nai-Chien, "AI Animation Pipeline: How I Make Cartoons 100% With AI" (YouTube JFTe5fbERGg) + free skill file (Drive, "Anyone with the link") — method adapted clean-room, not copied verbatim. His breakdown blog (higgsfield.ai/@sanjii/blogs/ai-cartoon-full-breakdown) is JS-rendered and returned no extractable text via fetch on Nov 12 — the video transcript + skill file already cover the pipeline; blog fetch is a browser-task item.
- Seth MacFarlane, Pardon My Take (Mar 2026) — exposure sheets, 10 months–1 year per episode.
- Family Guy production method: TV Tropes (Toon Boom / Media Notes), Simple Wikipedia (Toon Boom).
- Motion perception: garagefarm.net, journalism.university, studyguides.com, remnote.com (12 Principles).
- Studio Orange / Arc System / ufotable / Ghibli / Disney sources: see `INDUSTRY-PIPELINE.md` §12.
- Music/sound research: `~/workspace/_music-sound-production-20261112/REPORT.md`.
- Licence logged honestly, never gates. No purchase list. No card without the owner's say. Higgsfield / Seedance / Soul ID / SeedAudio / Midjourney / Nano Banana / 11 Labs / Epidemic Sound / Topaz / Substance Painter / V-Ray / Marvelous Designer are paid or credit-based — the METHOD is pulled in, the service is not, and the free equivalent is wired instead.
