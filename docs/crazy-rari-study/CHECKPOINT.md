# CRAZY RARI STUDY — CHECKPOINT

Owner order 2026-11-13 01:25 CT: watch the Crazy Rari video for real, study every part of it (FPS, dps, background movement, camera work, quality, angles, everything), and map it to Dream Girl's quality bar in our universe language.

Video: https://www.facebook.com/share/v/1AEKi6QE6Y/ (Showrunner TV ad, "Crazy Rari" series — duck in red coat with guns, fridge scene).
Pipeline hint from comments: creator does rough Blender animation then feeds it into Seedance 2.5 (ByteDance video gen).

## Steps
- [ ] 1. Get the video (Facebook link → YouTube search → download). Record every route tried + exact errors.
- [ ] 2. Watch it frame by frame; measure FPS, dps (count unique drawings), background movement, camera moves w/ timestamps, quality.
- [ ] 3. Own-eyes observations (what I actually saw).
- [ ] 4. Dream Girl mapping (how we hit this bar our way, in our universe language).
- [ ] 5. Pipeline research (Seedance 2.5 + other tools, free tiers only, sources).
- [ ] 6. REPORT.md + stage to branch docs/crazy-rari-study (parent main 36ab7d9f), no merge, no PR.

## Progress log
- 01:25 CT — task spawned. Workdir created. Starting video acquisition.

## Progress log (continued)
- 01:25 CT — task spawned. Workdir created. Starting video acquisition.
- 07:25 CT — Facebook reel DOWNLOADED (fb-crazy-rari.mp4, 24,451,281 B). YouTube Act 1 FAILED (429 + bot sign-in wall) — Facebook video is the exact one the owner sent, so it is the primary source.
- 07:26 CT — ffprobe: 1280x720, 24fps, 97.387s, 2,337 frames, AV1 + AAC, ~2.0 Mbps.
- 07:27 CT — 49 thumbnails (1 per 2s) + contact sheets read own-eyes. Scene cuts ~46 (a cut every ~2.1s avg).
- 07:29 CT — Transcoded to H.264 (OpenCV cannot decode AV1). DPS measured.
- 07:30 CT — Background movement measured (edge vs center). Key frames extracted (23) + read own-eyes.
- 07:35 CT — Seedance 2.5 + Sora 2 researched (sources in REPORT.md).

## MEASURED NUMBERS (from the files, never guessed)
- FPS: 24.0 (ffprobe r_frame_rate + avg_frame_rate, 2,337 frames / 97.387s)
- Resolution: 1280x720 (720p), AV1, ~2.0 Mbps
- Duration: 97.387s
- Scene cuts: ~46 (scene detect threshold 0.4) = a cut every ~2.1s on average
- DPS (effective, mean-abs-diff on 160x90 grayscale):
  - T=0.5 (any change): 14.97/s
  - T=1.0: 13.56/s
  - T=2.0 (moderate, visible change): 12.48/s
  - T=3.0: 11.28/s
  - T=5.0 (big changes only): 9.14/s
  - Mean frame diff: 8.03; median: 2.34; max: 146.50 (hard cut); min: 0.00 (frozen hold)
- Rhythm: action bursts 20-24 changed frames/s (mean diff 15-28) ALTERNATING with still holds 0-5 changed frames/s (mean diff 0.02-1.0). The holds are deliberate (reaction shots, dramatic pauses). True frozen holds at s23, s40, s54, s55, s81 (black frame), s94, s95 (mean diff 0.02-0.58, 0 changed frames).
- BACKGROUND MOVEMENT (edge band vs center):
  - Overall edge diff 6.82 vs center diff 9.46 → ratio 0.72. The background/edges change at 72% the rate of the characters.
  - Background/camera moving (edge diff >3) in 87 of 98 seconds (~89%).
  - Truly static background + moving character: only a handful of seconds; the only truly frozen seconds are the holds (s40, s54, s55, s81, s94, s95) where NOTHING moves.
  - CONCLUSION: the background IS moving — intentionally, via camera moves + animated environment (steam, smoke, feathers, city lights, muzzle flash light). This is the opposite of Dream Girl's "background never rests" defect (which was UNINTENTIONAL jitter/wobble).

## OWN-EYES OBSERVATIONS (what I actually saw)
- Opening: camera INSIDE the fridge looking out (POV shot). Rari peers in. Fridge fully dressed (eggs, HAPDINE box, cans, bottles, containers). Cool blue fridge light + warm skin.
- t=2s: a gun barrel enters from bottom center, aimed at Rari. Her eyes go wide. Classic "gun in foreground, victim in background" composition.
- t=3.5s: hard cut to tight profile close-up, gun pressed to her cheek, sweat drop, eyes wide with fear. Fridge cans behind her (fake brands "Mler", "AVAN" — AI tells).
- t=7s: bullet hole in the wall, smoke curling out, cracks radiating. A pure "aftermath" hold shot. The smoke is ANIMATED (living background).
- t=13s: the duck revealed in full (high angle) — white duck head, orange beak, red overcoat, teal vest, white belly, black pants, pink webbed feet, TWO revolvers. CAUTION tape on the doorway. Character introduction shot.
- t=19.5s: wide standoff — duck left aiming, Rari right in fighting stance, blue couch between them, TV glowing, NEON CITY SKYLINE through the window (pink/blue/cyan). Warm amber interior vs cool blue/pink city. The room is a real, lived-in place.
- t=40s: overhead "God's eye view" — Rari + duck tangled on the kitchen floor, both holding guns. Geography shot + comedy beat.
- t=48.5s: the grapple — Rari has grabbed the duck's gun arm, close two-shot, the gun is the center of the frame. Physical, intimate fight choreography.
- t=62.5s: EXTREME close-up of the duck's open beak screaming, shot from below, white feathers EXPLODING outward. The feathers are the show's signature damage effect (like blood, but feathers).
- t=65s: low-angle Dutch tilt, revolver firing, huge muzzle flash (a light source that changes the lighting). Kitchen ceiling + pendant light + cabinets at a tilt.
- t=84s: the aftermath — the duck LYING ON THE FLOOR defeated, Rari's teddy-bear-pants leg standing over it, the floor COVERED in white feathers. The environment tells the story (feathers everywhere = the fight happened here).
- t=90s: Rari leans over the fallen duck, hand on its chest (checking if it's alive). A quiet, human moment after the violence.
- t=94.5s: the bounty phone — a holographic transparent phone showing Rari's own bounty poster ($1,500,000, 懸賞金 = bounty). The twist: the duck was a bounty hunter, and Rari herself has a $1.5M bounty. (Small text on the phone is garbled AI text — a tell.)
- t=96.5s: EXTREME close-up of Rari's eyes (green/teal, detailed, furrowed brows, sweat drop, a feather at the edge). The classic anime "determination" close-up. The episode ends on her eyes.
- Camera work seen: POV (fridge), high angle, low angle, Dutch tilt, overhead/God's eye, extreme close-up (eyes, beak), close two-shot, wide establishing, POV (Rari's hands holding guns), push-in. ~46 cuts in 97s.
- Lighting: warm amber pendant lights + cool blue night + neon pink/cyan city. Strong warm/cool contrast in every shot. Muzzle flash as a light source. Rim light on characters.
- Character design: Rari is distinct and memorable (big curly afro, yellow-green eyes, choker, white tank, colorful teddy-bear pants). The duck is a serious gunman in a red coat — the comedy comes from the contrast.
- AI tells (honest): fake brand labels ("Mler", "AVAN", "HAPDINE"), garbled small text on the phone, slight morphing/shimmer in holds, the duck's anatomy shifts subtly between shots. The audience knows it's AI ("AI as hell but very very dope") and loves it anyway because the SHOTS are good.

## PIPELINE RESEARCH (sources in REPORT.md)
- Seedance 2.5 (ByteDance, launched July 31 2026): up to 30s per generation (180s beta), up to 4K, up to 50 references (30 images + 10 videos + 10 audio), sound generated with video, editing by timestamp. FREE TIER: barely — Dreamina gives 120 credits/day (US), Seedance 2.5 costs 37 credits/s at 720p = ~3.2s/day free, watermarked, no commercial use. Paid: Dreamina Basic $15/mo (1,575 credits, ~42s of 720p 2.5). API ~$0.23/s at 720p, needs >$30 balance. LIMIT: real human faces cannot be uploaded as references.
- Sora 2 (OpenAI): SHUT DOWN September 24 2026. Videos API no longer available. No one-to-one replacement. The Crazy Rari creator used Sora 2 for Act 1 / Ep 1, but that door is CLOSED. (Blender → Sora 2 workflow was real: feed a rendered frame + prompt, Sora continues the animation.)
- Creator pipeline (from comments + video descriptions): rough Blender animation → Sora 2 (Act 1/Ep 1) and/or Seedance 2/2.5 (later work, Ending). Edited in Premiere Pro + After Effects.
- Dream Girl already has Wan 2.2 (open-source video pipeline, paused) — the separate tool for clips/intro, does NOT replace the drawn method.

## Progress log (continued)
- 07:40 CT — REPORT.md written (22,127 B). All 6 steps done. Staging to branch docs/crazy-rari-study.

## Steps (final)
- [x] 1. Get the video (Facebook reel downloaded; YouTube blocked 429 + bot wall — recorded).
- [x] 2. Watch it frame by frame; measure FPS (24.0), dps (~12.5/s effective, bursts 20-24 + holds 0-5), background movement (edge/center ratio 0.72, moving 89% of video), camera moves w/ timestamps, quality.
- [x] 3. Own-eyes observations (23 key frames read; shot-by-shot in REPORT.md §2).
- [x] 4. Dream Girl mapping (REPORT.md §3 — the bar + the gaps + the specific cuts).
- [x] 5. Pipeline research (Seedance 2.5 + Sora 2 [DEAD Sept 24 2026], sources in REPORT.md §4-5).
- [x] 6. REPORT.md + stage to branch docs/crazy-rari-study (parent main 36ab7d9f), no merge, no PR.
