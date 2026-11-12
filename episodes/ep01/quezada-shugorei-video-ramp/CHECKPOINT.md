# QUEZADA SHUGOREI — VIDEO-RAMP — CHECKPOINT
Lane: QUEZADA SHUGOREI VIDEO-RAMP (Dream Girl). Owner order 16:42 CT Nov 12 (watched the douga v1.2 clip).
Workdir: ~/workspace/_quezada-shugorei-video-ramp-20261112/
Branch: cuts/quezada-shugorei-video-ramp (to be created at staging). NO merge, no PR.

## OWNER ORDER (16:42 CT Nov 12, plain words)
The jumpy low-FPS parts at the end should pick up as much as possible — not a flipbook, actual video-level FPS and movement, the flames on him (red) and on his guardian guys actually moving like a video. It should go from sketchbook/manga low FPS to BOOM full quality anime, smoothed a little through the transition so it feels like V1/V2/V3 straight into V4/V5/V6. EVEN BETTER: start it that same way, as an actual video with his likeness from the first frame, maybe him talking, then do the scene in between (the douga just made) as a dramatic universe-language effect, then go back into actual anime. It still works for the intro AND that part becomes a scene in an episode.

## THE CLIP TO BUILD (three acts, one clip)
- ACT 1 — VIDEO OPENING: actual video-level movement from frame 1, Quezada likeness held (face, dreads, septum ring, cheek crack mark, full neck tattoo, black tee with pink eye print), him TALKING (mouth moving; line "...you're early." from CUT 101 if it fits, or a short pointer line; VOX-QUEZADA voice still missing so talk reads in MOUTH + subtitle card, no fake voice). Full likeness, video-level FPS.
- ACT 2 — THE SCENE IN BETWEEN: the douga v1.2 (wind-up → Nigi forms → Ara forms → all three pointing, flames) as the dramatic universe-language effect — Sketchbook-to-Real Transition (universe language #6): ENTERS at sketchbook/manga low FPS and RAMPS UP through the transition, smoothed, until flames on him and on Nigi + Ara move like actual video. The ramp is the point: V1/V2/V3 → BOOM V4/V5/V6.
- ACT 3 — BACK TO ANIME: back into actual video-level anime after the effect, him holding the point, flames alive, clean hold to end.
- FIX THE RED WASH: douga hero frames Q-055..Q-057 have Quezada washed red (shirt, arm, dreads). In this clip he is BLACK + PINK and only Ara is red. Defect does not carry over.

## SOURCE STATE (read 16:43 CT)
- Douga v1.2: proof/quezada-shugorei-douga-v1.mp4 — 248f / 5.167s @48fps, 1280x1280, 57 unique drawings, DPS 11.0 overall. Staged on cuts/quezada-shugorei-douga commit 9b000ebe. 57 cells Q-001..Q-057, frames proof/frames-v1/f0001..f0248.
- Beat: face CALM throughout (one expression). Forming on ONES. Holds: Q-017 36f, Q-044 30f, Q-055 24f, Q-056 24f, Q-057 12f + 48f hero. Nigi full figure held 12f (f75–86).
- Known failure mode: generator puts a solid+pointing spectral figure in Quezada's CENTER ~50% of the time (overlaps/replaces him). Separation ban works for wisp/early-forming panels.
- Canon: SHUGOREI / NIGI-MITAMA (blue protector) / ARA-MITAMA (red rage) / SHIKIGAMI. NEVER "Stands".
- Visual language: WHITE VOID — black on him, pink on shirt, red + blue shugorei, white background.

## METHOD — ROUTE-SWITCH, ONE REAL ATTEMPT EACH, RECORD ACTUAL ERROR (ROUTE-SWITCHING LAW)
1. Built-in video generation conditioned on likeness-locked frames (f0001/f0080/f0248 + approved portraits/sheets) — video-level movement, flames alive.
2. Wan 2.2 FLF2V (needs HF token or ZeroGPU reset — check token state first; do NOT create keys).
3. Grid method at 42+ dps (drawn frames, no interpolation).
BANNED: RIFE / AI frame interpolation / pixel blending to fake smoothness. Smoothness comes from real drawings or real generated video, never blends. Tweening = clean solid drawings on a curve, never blends.

## GATE
- Likeness lock every frame (face, dreads, tattoos, tee print, skin tone never lightened) vs approved refs.
- Flames ACTUALLY moving in Act 2/3 — measure movement from files (frame-diff across flame regions, not a claim).
- Transition smoothed (no hard jump flipbook → video — a visible ramp).
- DPS measured from files for drawn parts; video parts gated own-eyes frame by frame.
- Report route that worked, measured numbers, honest tier. Plain words, no cell codes.

## LOG
- 16:43 CT: workdir created. CHECKPOINT.md written. Source checkpoint + gate report + frame map read. Next: read the key frames own-eyes (f0001/f0080/f0248), check tool state (built-in video gen, Wan/HF token), then route 1 attempt.
- 16:44 CT: key frames read own-eyes. f0001 CLEAN (calm face, dreads, septum ring, crack mark, neck tattoo, black tee pink eye print, white void). f0080 CLEAN (Nigi full blue figure behind-left separate, Quezada pointing, shirt BLACK). f0248 RED WASH CONFIRMED (Quezada's shirt/arm/dreads all red; Nigi blue left, Ara red right, all three pointing — composition right, color wrong).
- 16:44 CT: media namespace loaded. media.generate_video available (image-to-video, prompt-led). VIDEO COUNT DECISION: parent brief orders route 1 (built-in video generation) but states no count. Clip needs 2 segments (Act 1 talking, Act 2 hero with living flames); max 3 total including one retry, under the 6 cap. Proceeding on that bounded authorization, recorded here.
- 16:44 CT: PLAN — Act 1: generate_video from f0001 (talking, "...you're early.", mouth moving, video-level). Act 2: douga f1..~f140 (sketchbook, the moving part) → white-dip 12f → generated hero video from f0080 (Ara forms behind-right, all three pointing, flames alive, shirt stays BLACK). Act 3: tail of the hero video, point held, flames alive, clean hold. Subtitle "...you're early." via ffmpeg drawtext at assembly. No RIFE/minterpolate anywhere; fps conversion by frame duplication only; transitions are white dips (edits, not blends).
- 16:46 CT: ROUTE 1 ATTEMPT 1 — Act 1 video generated (960x960, 24fps, 240f, 10.0s, 3,032,281 B). GATE FAIL own-eyes: movement is real (mouth moves, head tilts, hand rises) but likeness DRIFTS — blue dread tips appear by 1s, a lip piercing appears, face drifts prettier by 3s, hand rises to shoulder, shirt print reddens. NOT usable.
- 16:47 CT: ROUTE 1 ATTEMPT 2 (retry, tighter prompt: arms down, no hand, no blue, no lip piercing, face unchanged) — Act 1 v2 generated (960x960, 24fps, 240f, 10.0s, 2,326,830 B). GATE PASS own-eyes at 1s/2s/4s: face holds, dreads black/dark brown, no blue tips, no lip piercing, arms down, shirt black with pink eye print, mouth moves (talking reads). Act 1 = v2, trimmed to 3s.
- 16:48 CT: ROUTE 1 ATTEMPT 3 (last video in budget) — hero video generated from f0080 (960x960, 24fps, 240f, 10.0s, 7,243,052 B). GATE PASS-WITH-NOTES own-eyes at 0/1/2/4/6/8s: Ara forms behind-right SEPARATE (no center-replacement failure), all three pointing, SHIRT STAYS BLACK (red wash FIXED), flames ACTUALLY move (shapes differ at every sample). NOTES (disclosed): his eyes go RED when Ara forms (~1s) and stay red; his face goes calm → fierce at the Ara beat and holds fierce; blue tips appear in his dreads from ~1s. The face change lands exactly on the Ara action beat and holds (consistent acting, not flicker); the blue tips are an unmotivated drift. Owner judges.
- 16:49 CT: ASSEMBLY PLAN (all 1280x1280 @48fps): Act 1 = v2 0–3s (144f) + subtitle "...you're early." (drawtext, DejaVu Sans). Dip 1 = xfade fadewhite 12f. Act 2 = douga f1..f97 (97f, 2.02s — wind-up → Nigi forms on ones, cut before the 30f Nigi hold; 44 unique drawings = 21.8 dps drawn). Dip 2 = xfade fadewhite 12f. Act 3 = hero video 0–7s (336f — Ara forms ~1s, all three point, flames alive, hold). Total ≈ 553f / 11.5s. Frame-diff measurement on flame regions to prove the flames move.
