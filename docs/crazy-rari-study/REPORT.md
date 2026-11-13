# CRAZY RARI — THE QUALITY BAR FOR DREAM GIRL

**Study date:** 2026-11-13. **Owner order:** 2026-11-13 01:25 CT — "watch the video for real... study this so you can't understand what I mean, and every part of it."

**The video:** Showrunner TV ad for the "Crazy Rari" series (creator Abok / Abokalypsis, @abokalypsis). S1 E1 "Duck and Cover" — Rari (a Black woman with a big curly afro) fights a duck-headed intruder (white duck head, red coat, two revolvers) in her kitchen at night. Facebook reel 1496142425753181, posted 2026-10-30. Downloaded and watched frame by frame.

**This report is NOT "copy Crazy Rari."** It is the quality bar, measured, and how Dream Girl hits it OUR way — in our universe language (diary/pink Sailor Moon × Hello Kitty, B&W manga intro over pink → color, the show Bible's visual language, our characters, our style).

---

## 1. MEASURED NUMBERS (from the files, never guessed)

| Metric | Measured | Method |
|---|---|---|
| FPS | **24.0** | ffprobe r_frame_rate + avg_frame_rate |
| Resolution | **1280×720** (720p) | ffprobe |
| Duration | **97.387 s** | ffprobe |
| Frames | **2,337** | ffprobe count_frames |
| Codec | AV1 video + AAC audio, ~2.0 Mbps | ffprobe |
| Scene cuts | **~46** (a cut every ~2.1 s on average) | ffmpeg scene detect, threshold 0.4 |
| DPS (effective) | **~12.5/s** at moderate threshold | mean-abs-diff on 160×90 grayscale, all 2,336 frame pairs |
| DPS range | 9.1/s (big changes only, T=5.0) to 15.0/s (any change, T=0.5) | same measurement, 5 thresholds |
| Mean frame diff | 8.03 (median 2.34, max 146.50 = hard cut, min 0.00 = frozen hold) | same measurement |

### The dps rhythm (the important part)

The video does NOT run at a flat 12 dps. It alternates:

- **Action bursts: 20–24 changed frames/s** (mean diff 15–28). The fight, the gunfire, the feathers, the falls. Examples: s19 (24.23), s25 (27.16), s48 (28.67), s62 (22.53), s64 (18.31), s66 (17.55).
- **Still holds: 0–5 changed frames/s** (mean diff 0.02–1.0). Reaction shots, dramatic pauses, the aftermath. True frozen holds at s23, s40, s54, s55, s81 (black frame), s94, s95 (mean diff 0.02–0.58, 0 changed frames).

**The average is ~12.5 dps, but the SHAPE is bursts + holds.** That is the anime grammar: full motion when it matters, stillness when it matters. A flat 12 dps with no holds would feel like a slideshow; a flat 24 dps with no holds would feel frantic. The rhythm IS the quality.

### Background movement (the owner's specific ask: "I want the background moving")

Measured by comparing the frame EDGES (outer 10% band = background/camera proxy) against the CENTER (character proxy):

| Metric | Measured |
|---|---|
| Edge (background/camera) diff, overall | **6.82** |
| Center (character) diff, overall | **9.46** |
| Ratio (edge / center) | **0.72** |
| Seconds with background/camera moving (edge diff > 3) | **87 of 98 seconds (~89%)** |
| Truly frozen seconds (nothing moves) | **6** (s40, s54, s55, s81, s94, s95) |

**The background IS moving — at 72% the rate of the characters, in 89% of the video.** It moves because:
1. **The camera is constantly moving** — pans, tilts, push-ins, handheld shake. The whole frame moves, background included.
2. **The environment is alive** — steam curls from the bullet hole, smoke drifts, feathers fall and settle, city lights flicker through the window, muzzle flash lights the room.
3. **AI video regenerates the whole frame** — even "static" backgrounds shimmer slightly.

**This is NOT the same as Dream Girl's "background never rests" defect.** That defect was UNINTENTIONAL jitter/wobble — the background shaking when the camera was supposed to be still. Crazy Rari's background moves INTENTIONALLY (camera work + living environment) and is STABLE when the camera is still (the holds are truly frozen, mean diff 0.02). The rule for Dream Girl: **background moves on purpose (camera + living environment), never by accident (jitter).**

---

## 2. WHAT I SAW, SHOT BY SHOT (own-eyes)

### Opening (t=0–4s): the fridge POV
- The camera is INSIDE the fridge looking out. Rari peers in. The fridge is FULLY DRESSED: eggs in a carton (foreground, out of focus), a green "HAPDINE" box, a blue can, a red carton, bottles, cans, plastic containers, wine bottles.
- Cool blue fridge light + warm skin tones. Rari's expression: suspicious, annoyed.
- t=2s: a gun barrel enters from bottom center, aimed at Rari. Her eyes go WIDE. Classic "gun in foreground, victim in background."
- t=3.5s: hard cut to a tight profile close-up, gun pressed to her cheek, sweat drop, eyes wide with fear. Fridge cans behind her (fake brands "Mler", "AVAN" — AI tells, but the shot is so good nobody cares).

### The duck revealed (t=7–13s)
- t=7s: a bullet hole in the wall, smoke curling out, cracks radiating. A pure "aftermath" hold shot. The smoke is ANIMATED.
- t=13s: the duck in full, HIGH ANGLE looking down — white duck head, orange beak, red overcoat, teal vest, white belly, black pants, pink webbed feet, TWO revolvers. CAUTION tape on the doorway. A character-introduction shot: the camera shows us the WHOLE character so we understand who he is.

### The standoff (t=19.5s): the wide shot
- Duck left aiming, Rari right in a fighting stance, a blue couch between them, a TV glowing, a NEON CITY SKYLINE through the window (pink/blue/cyan). Warm amber interior vs cool blue/pink city.
- The room is a real, lived-in place. The couch is a barrier between the fighters (staging).

### The fight (t=40–66s)
- t=40s: OVERHEAD "God's eye view" — Rari + duck tangled on the kitchen floor, both holding guns. A geography shot + a comedy beat.
- t=48.5s: THE GRAPPLE — Rari has grabbed the duck's gun arm. Close two-shot, the gun is the center of the frame. Physical, intimate fight choreography.
- t=62.5s: EXTREME close-up of the duck's open beak SCREAMING, shot from below, white feathers EXPLODING outward. The feathers are the show's signature damage effect (like blood, but feathers).
- t=65s: LOW-ANGLE DUTCH TILT, revolver firing, a huge muzzle flash (a light source that changes the lighting). Kitchen ceiling + pendant light + cabinets at a tilt.

### The aftermath + the twist (t=84–97s)
- t=84s: the duck LYING ON THE FLOOR defeated, Rari's teddy-bear-pants leg standing over it, the floor COVERED in white feathers. The environment tells the story.
- t=90s: Rari leans over the fallen duck, hand on its chest (checking if it's alive). A quiet, human moment after the violence.
- t=94.5s: the bounty phone — a holographic transparent phone showing Rari's OWN bounty poster ($1,500,000, 懸賞金 = bounty). The twist: the duck was a bounty hunter, and Rari herself has a $1.5M bounty.
- t=96.5s: EXTREME close-up of Rari's eyes (green/teal, detailed, furrowed brows, sweat drop, a feather at the edge). The classic anime "determination" close-up. The episode ends on her eyes.

### Camera work (every type seen)
POV (fridge, Rari's hands holding guns), high angle, low angle, Dutch tilt, overhead/God's eye, extreme close-up (eyes, beak), close two-shot, wide establishing, push-in. ~46 cuts in 97s.

### Lighting
Warm amber pendant lights + cool blue night + neon pink/cyan city. Strong warm/cool contrast in EVERY shot. Muzzle flash as a light source. Rim light on characters. This is the same warm/cool contrast Dream Girl's nightlife lighting system is built on (hot pink + cyan house pair) — Crazy Rari proves the recipe works.

### Character design
Rari is distinct and memorable (big curly afro, yellow-green eyes, choker, white tank, colorful teddy-bear pants). The duck is a serious gunman in a red coat — the comedy comes from the contrast (a duck taking itself seriously). Both characters are readable in silhouette.

### AI tells (honest — the audience knows, and loves it anyway)
Fake brand labels ("Mler", "AVAN", "HAPDINE"), garbled small text on the bounty phone, slight morphing/shimmer in holds, the duck's anatomy shifts subtly between shots. The top comment says it plainly: "Ai as hell but very very dope." The audience knows it's AI and loves it because THE SHOTS ARE GOOD. The lesson: **audience forgiveness comes from shot quality, not from hiding the AI.**

---

## 3. HOW DREAM GIRL HITS THIS BAR — OUR WAY

### The bar, in one sentence
**A real place, a moving camera, a living background, bursts of full motion alternating with deliberate holds, and shots chosen for story — not a slideshow, not a puppet.**

### What Dream Girl already has (that matches)
- **The warm/cool lighting recipe:** our nightlife system (hot pink + cyan house pair, gold key + cyan dual rim, AO) is the same recipe Crazy Rari uses. The system is staged (branch tools/nightlife-lighting). We don't need to invent this — we need to USE it on the cuts.
- **The 12 dps standard:** our intro is built on twos (12 drawings/sec). Crazy Rari's effective dps is ~12.5/s. We are AT the bar on average. The gap is the SHAPE (bursts + holds), not the number.
- **The character likeness locks:** our characters are real people with locked likenesses (Tammy, Janae, Valerie, Quezada, Ozzie). Crazy Rari's Rari is a distinct, memorable character. Our cast is the same kind of distinct — we just need to keep them on-model.
- **The shot-plan discipline:** our flow diagnosis already named the fixes (shot plan first, locked head, locked framing, easing, holds). Crazy Rari IS the proof that those fixes work.

### What Dream Girl must change (the gaps, named)
1. **BACKGROUND MUST MOVE — INTENTIONALLY.** This is the owner's direct ask. Right now our cuts have static backgrounds (a flat room, a white void) with the character moving on top. Crazy Rari's background moves in 89% of the video. For Dream Girl this means:
   - **Camera moves in every cut:** a slow push-in, a pan, a tilt, a handheld drift — the camera is never locked off for a whole beat unless the hold is deliberate.
   - **Living environment:** steam, dust, light flicker, city lights through a window, feathers/debris that settle. Every location gets 1–2 animated background elements.
   - **Parallax:** foreground, midground, background move at different rates (the room camera-map lane already built the geometry for Tammy's room — use it).
   - **NEVER jitter:** the background moves on purpose (camera + living elements), never by accident (AI wobble, interpolation smear). When the camera is still, the background is STILL (like Crazy Rari's frozen holds, mean diff 0.02).
   - **Applies to:** 000B v2 (the kitchen/room scenes — the background must breathe), 000D v1 (the room pan — the camera map is the tool), Montray v3 (the skate scene — the street must move past him), the full intro assembly (every cut gets a camera move + a living background element).
2. **BURSTS + HOLDS, NOT FLAT DPS.** Our cuts run at a flat 12 dps (on twos throughout). Crazy Rari runs 20–24/s in action bursts and 0–5/s in holds. For Dream Girl this means:
   - **Action beats go on ONES (24 dps)** — the fight, the transformation, the gunfire, the impact. The Ozzie transformation (Z1/Z2/Z3) and the Quezada shugorei beats are the places to do this.
   - **Reaction beats HOLD (0–5 dps)** — the face holds while the body settles, the aftermath shot, the eyes close-up. Our face-hold research already says this (expression holds whole beat while body moves; full-expression holds 58–226f at 48fps). USE it.
   - **The average stays ~12 dps, but the SHAPE changes.** This is a timing-chart change, not a drawing-count change.
   - **Applies to:** Ozzie v3 (the Z1/Z2/Z3 transformation should burst on ones, then hold on the finished zombie), 000B v2 (the action beats), Montray v3 (the skate tricks burst, the landings hold), CUT 101 (the mirror point).
3. **SHOT VARIETY — THE CAMERA IS A CHARACTER.** Crazy Rari uses ~10 camera types in 97 seconds (POV, high, low, Dutch, overhead, extreme close-up, close two-shot, wide, push-in). Our cuts use mostly medium/wide shots with a locked frame. For Dream Girl this means:
   - **Every cut gets a shot list before drawing** (the shot-plan-first rule from the flow diagnosis — enforce it, don't skip it).
   - **At least one bold angle per cut:** a POV, an overhead, a Dutch tilt, an extreme close-up of the eyes. The owner's "angles" ask is this.
   - **The eyes close-up is a signature shot** — Crazy Rari ends on Rari's eyes. Dream Girl should end beats on the character's eyes (Tammy's diary eyes, Valerie's fangs + mouth, Quezada's septum + dreads).
   - **Applies to:** 000A (the diary open — needs a POV + an eyes close-up), 000B v2 (the room — needs an overhead + a low angle), 000D (the room pan — needs the orbit the owner already ordered), 000E (the eye scenes — already the strongest cut, keep it), the intro assembly (the poster finale is the wide, the beats are the close-ups).
4. **FULLY DRESSED ENVIRONMENTS.** Crazy Rari's kitchen is a real place (fridge contents, cans, caution tape, couch, TV, neon city). Our rooms are often sparse (a flat background, a few props). For Dream Girl this means:
   - **Every location gets a prop pass** — the room is dressed before the characters enter it. Tammy's room (the camera-map lane) is the template.
   - **The environment tells the story** — feathers on the floor = the fight happened here. For Dream Girl: diary pages, belt buckles, skateboard marks, the shugorei glow on the walls.
   - **Applies to:** 000D (Tammy's room — the camera-mapped room is the fix), 000B v2 (the kitchen/room), the intro assembly (each cut's location gets dressed).
5. **A SIGNATURE EFFECT (like the feathers).** Crazy Rari has feathers — when the duck gets hit, it sheds feathers. That's the show's visual language for damage. Dream Girl needs the same kind of signature:
   - **Already have:** the shugorei (Nigi blue + Ara red light-bodies), the buckle sparkle (Janae), the sketch transition (anime → sketch → anime), the selective color (pink/B&W).
   - **Use them as EFFECTS, not just decoration:** when Quezada calls Ara, the red light should FLOOD the room (like a muzzle flash lights the kitchen). When Janae's buckle pops, the sparkle should be the impact. When Ozzie transforms, the black ooze should DRIP and pool (like the feathers settle).
   - **Applies to:** CUT 101 (the mirror point — the shugorei manifestation is the effect), Ozzie v3 (the ooze), the AMV (the battle beats).

### The specific cuts that need to reach this bar
| Cut / scene | What must change to reach the bar |
|---|---|
| **000A v6** (approved, safe) | Add a camera move (slow push-in on the diary) + an eyes close-up. Do NOT re-cut the whole thing — one ordered change = one change. |
| **000B v2** (rendering) | The background must breathe (kitchen/room steam, light flicker, camera drift). The action beats burst on ones; the reaction beats hold. This is the cut where the background-movement bar matters most. |
| **000C v3** (merged) | Already strong. The shrug beat stays. Next pass (if any) adds a living background element. |
| **000D v1** (merged) | The room pan → orbit the owner ordered. The camera-mapped room is the tool. The room must be fully dressed. |
| **000E v1** (approved) | Already the strongest cut (the eye scenes). Keep it. It IS the eyes-close-up bar. |
| **000F v1** (approved) | The title card. Keep it. |
| **Ozzie v3** (approved, version of record) | The Z1/Z2/Z3 transformation should burst on ones (full motion), then HOLD on the finished zombie. The ooze should drip and pool (signature effect). |
| **Montray v3** (rendering) | The street must move past him (parallax + camera). The tricks burst; the landings hold. |
| **Janae / Valerie / Tammy beats** (approved) | The buckle sparkle (Janae) and the fang/mouth (Valerie) are the signature effects — use them as impacts, not decoration. |
| **Intro assembly** (after 000B v2 + Montray v3 land) | Every cut gets a camera move + a living background element. The assembly is where the bar is proven across the whole 90 seconds. |
| **CUT 101** (after Opening + 001R) | The mirror point — the shugorei manifestation floods the room like a muzzle flash. The camera moves. This is the show's V4+ proof. |

---

## 4. THE PIPELINE — WHAT THE CREATOR USES, AND WHAT IT MEANS FOR DREAM GIRL

### The Crazy Rari pipeline (from comments + video descriptions)
- **Rough Blender animation** → **Sora 2** (Act 1 / Episode 1) and/or **Seedance 2 / 2.5** (later work, including the Ending) → **Premiere Pro + After Effects** (edit + composite).
- The comment in the owner's screenshots: "He does everything roughly with blender then feeds his animation into seedance 2.5."
- The Instagram workflow post: feed a single rendered Blender frame + a detailed prompt into the video model, which extrapolates the motion and style.

### Seedance 2.5 (ByteDance)
- **Launched:** July 31, 2026 (ByteDance Seed team).
- **What it does:** text / image / video → video. Up to **30 seconds** in a single generation (up to 180s in long-video beta). Up to **4K** resolution (720p, 1080p, 2K, 4K). Up to **50 references** per clip (30 images + 10 videos + 10 audio clips). Sound generated with the video. Editing by timestamp.
- **Free tier: BARELY free.** The only official free route is Dreamina (dreamina.capcut.com, CapCut's AI studio). US free accounts get **120 credits/day**. Seedance 2.5 costs **37 credits/second at 720p** → **~3.2 seconds per day free**. Free downloads carry a Dreamina watermark; Dreamina's terms rule out commercial use on free.
- **Paid:** Dreamina Basic **$15/month** (1,575 credits, ~42 seconds of 720p Seedance 2.5). BytePlus ModelArk API ~**$0.23/second at 720p**, requires >$30 balance to activate.
- **Limits:** Real human faces CANNOT be uploaded directly as references. (Dream Girl's characters are anime versions of real people — anime reference images should be acceptable, but this needs a test, not an assumption.)
- **Verdict for Dream Girl:** Worth wiring up as a TEST (free tier, 3.2s/day, no card required) to see if it helps. NOT a production pipeline on the free tier (3.2s/day cannot make a show). The paid tier ($15/mo) is an OWNER DECISION ONLY (no card without his explicit say).
- **Sources:** aliteq.com/is-seedance-free (checked Nov 3, 2026); blog.paulbreit.com/seedance-ai-video-generator/; projedefteri.com/en/blog/seedance-2-5-free-price/; igeekphone.com Seedance 2.5 review.

### Sora 2 (OpenAI) — DEAD
- **The Sora 2 models and Videos API were SHUT DOWN on September 24, 2026 and are no longer available.** "No one-to-one replacement API is available." (OpenAI developer docs, developers.openai.com/api/docs/guides/video-generation, crawled <1 hour ago.)
- Sora 2 had: 16- and 20-second generations, reusable character uploads, video extensions, synchronized audio-video.
- **This door is CLOSED.** The Crazy Rari creator used Sora 2 for Act 1 / Episode 1, but that route no longer exists. Do NOT plan around Sora 2.
- Source: developers.openai.com/api/docs/guides/video-generation.

### What this means for Dream Girl's pipeline
- **Dream Girl's method is 2D douga (real drawings), NOT Blender → video.** The show's standard is drawn frames at industry fps/dps. Seedance (or any video model) does NOT replace the douga method. It is a TOOL for specific uses:
  - **Reference generation:** turn a rough Blender blocking pass (or a storyboard panel) into a motion reference, to guide the douga drawings.
  - **Background plates:** generate a living background plate (a street, a room, a sky) that the douga characters are composited over.
  - **Tests:** a 3-second Seedance clip (free tier) can test whether a camera move + lighting setup reads before the lane draws 12 grids for it.
- **Dream Girl already has Wan 2.2** (open-source video pipeline, currently paused) — the separate tool for clips/intro, does NOT replace the drawn method. Wan is the free, open-source counterpart to Seedance. The priority is to get Wan working (it is free and unlimited) before spending on Seedance.
- **Recommendation:** (1) Wire up Seedance 2.5's free tier as a TEST (Dreamina, no card, 3.2s/day) and prove it on one Dream Girl shot. (2) Resume the Wan 2.2 pipeline (free, open-source, unlimited) as the production video tool. (3) Do NOT buy Seedance paid ($15/mo) without the owner's explicit say.

---

## 5. SOURCES

- Facebook video (the exact video the owner sent): https://www.facebook.com/share/v/1AEKi6QE6Y/ (Showrunner TV, reel 1496142425753181, posted 2026-10-30). Downloaded as fb-crazy-rari.mp4 (24,451,281 B).
- Showrunner Studio, Crazy Rari show page: https://www.showrunnerstudio.com/app/show/41f8e085-bc41-4adf-8491-42562b928348 (1 season, 32 episodes; S1 E1 "Duck and Cover", 2:15).
- YouTube, "Crazy Rari | Act 1": https://youtube.com/watch?v=TpXRZZQChm4 (download blocked: 429 + bot sign-in wall; the Facebook video is the primary source).
- YouTube, "Crazy Rari Ep 1": https://www.youtube.com/watch?v=ymuEe8fqEx4.
- Seedance free-tier check: https://aliteq.com/is-seedance-free (checked Nov 3, 2026).
- Seedance how-to: https://blog.paulbreit.com/seedance-ai-video-generator/.
- Seedance pricing: https://projedefteri.com/en/blog/seedance-2-5-free-price/.
- Seedance 2.5 review: https://www.igeekphone.com/seedance-2-5-review-bytedances-30-second-4k-video-generator-puts-a-production-studio-in-your-browser/.
- Sora 2 shutdown (OpenAI docs): https://developers.openai.com/api/docs/guides/video-generation ("The Sora 2 models and Videos API were shut down on September 24, 2026 and are no longer available").

---

## 6. FILES

- Video: `fb-crazy-rari.mp4` (24,451,281 B, 1280×720, 24fps, 97.387s, 2,337 frames).
- Transcoded: `fb-crazy-rari-h264.mp4` (34,860,341 B, H.264 — OpenCV cannot decode AV1).
- Thumbnails: `frames/thumbs/` (49, 1 per 2s). Contact sheets: `frames/contact-2s.png`, `frames/contact-top.png`, `frames/contact-bot.png`.
- Key frames: `frames/key/` (23 full-size frames at the timestamps in §2).
- Measurements: `frames/diffs.npy` (per-frame mean-abs-diff array, 2,336 values).
- This report: `REPORT.md`. Checkpoint: `CHECKPOINT.md`.
