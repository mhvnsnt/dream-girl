# GATE REPORT — QUEZADA + SHUGOREI VIDEO-RAMP v1
Intro + episode-scene material. The douga scene wrapped in actual video, per the owner's 16:42 CT order.
Clip: proof/quezada-shugorei-video-ramp-v1.mp4 — 553f / 11.521s @48fps, 1280x1280, white void.
sha256: c5e33cd4ad016f9b6245e0efa84318131fe1e4b065fa1221c22f2708859aa21f (10,794,751 B).
Route: ROUTE 1 — built-in video generation (2 segments + 1 retry, 3 videos total, under the 6 cap). Wan never attempted. No interpolation, no RIFE, no pixel blending anywhere.

## CLIP GATE (own-eyes, 7 gate frames)
- g-01 (f48, Act 1 talking): PASS — Quezada talking, mouth moving, face holds, dreads black/dark brown, shirt black with pink eye print, subtitle "...you're early." readable at the bottom.
- g-02 (f138, dip 1 mid): PASS — fade through white, his pointing arm visible through the wash. The transition reads smooth.
- g-03 (f180, Act 2 douga): PASS — pointing, blue wisp behind left shoulder, black tee, calm face, dreads hold. The sketchbook/manga part.
- g-04 (f222, dip 2 mid): PASS — fade through white, Nigi + Quezada pointing visible through the wash.
- g-05 (f300, Act 3 hero): PASS-WITH-NOTES — Ara formed behind-right, all three pointing, shirt BLACK (red wash fixed), flames around them. NOTES: his eyes are red, blue tips in his dreads.
- g-06 (f420, Act 3 hold): PASS-WITH-NOTES — same composition, flame shapes DIFFERENT from f300 (flames moved). Red eyes + blue tips persist.
- g-07 (f550, end hold): PASS-WITH-NOTES — same composition, flame shapes different again from f420. Clean hold to end.

## FLAME MOVEMENT (measured from files, scripts/measure-flames.py)
Mean abs frame-diff per 0.25s step (0–255 scale), 320x320 samples:
- Hero segment: left flames 13.12 (min 11.12), right flames 21.00 (min 6.32), center 13.52 — ZERO static steps in 27 steps. The flames move every step, like video.
- Douga segment: left 20.62, right 12.24, center 54.64 — 2/7 static steps (the holds). The ramp is real: the drawn part has dead steps, the video part has none.

## WHAT THE ORDER ASKED FOR, CHECKED
- Jumpy low-FPS end picks up into video-level movement: YES — Acts 1 and 3 are video (24fps source, every frame moves); Act 2 is the drawn scene; the dips ramp between them.
- Flames on him and on his guardians actually moving like a video: YES — measured 0 static steps in the hero segment.
- Sketchbook/manga low FPS → BOOM full anime, smoothed through the transition: YES — douga (21.8 dps drawn) → 12f white dip → video.
- Starts as actual video with his likeness from the first frame, him talking: YES — Act 1 v2, mouth moving, subtitle "...you're early." (no fake voice; VOX-QUEZADA still owed).
- The scene in between as a dramatic universe-language effect, then back into anime: YES — Act 2 is the douga as the Sketchbook-to-Real Transition (language #6), Act 3 returns to video.
- Works for the intro AND as a scene in an episode: YES — same clip, both uses.
- Red wash fixed: YES — his shirt stays BLACK in Acts 1 and 3; only Ara is red.

## DISCLOSED NOTES (the owner judges these)
- His eyes go RED when Ara forms (~1s into the hero video) and stay red; his face goes calm → fierce at the same beat and holds fierce. Lands exactly on the Ara action beat and holds — consistent acting, not flicker. Reads as the rage guardian manifesting in him.
- Blue tips appear in his dreadlocks from ~1s into the hero video. Unmotivated drift, small but visible.
- Act 1 v1 was REJECTED and is NOT in the clip (blue dread tips, lip piercing, face drift, hand raised). Act 1 v2 is used.
- No fake voice: talk reads in the mouth + subtitle only.
- The douga's 30f Nigi hold was cut from Act 2 (Act 2 ends at douga f97) so the middle stays in motion.

## STAGING
Branch: cuts/quezada-shugorei-video-ramp. NOT merged — the owner judges the clip first. No PR opened.

## OWNER GRADE (2026-11-12 ~17:10 CT — supersedes the lane's V2 grade)
**FIRST OFFICIAL V4 CLIP.** The lane graded this V2; the owner graded it V4 — his grade stands. Use: eventually in an episode, or in an outro. Act 1 likeness = perfect; Act 3 drifted a little but he still likes it.
**Defect he caught:** his beaded bracelet disappeared in the douga frames, then came back in the video as a spiked leather wristband. Per the NO UNMOTIVATED DRIFT rule, that is a defect, not canon — it becomes canon (e.g. part of his power) ONLY if he says so. **NO AI TELLS:** the audience must not be able to tell the show was made with AI; drifting accessories are AI-slop tells.
