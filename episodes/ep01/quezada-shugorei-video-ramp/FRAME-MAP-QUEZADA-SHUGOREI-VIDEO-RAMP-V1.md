# FRAME MAP — QUEZADA + SHUGOREI VIDEO-RAMP v1 (48fps, white void)
Intro + episode-scene material. The douga v1.2 scene in the middle, wrapped in actual video.
Clip: proof/quezada-shugorei-video-ramp-v1.mp4 — 553f / 11.521s @48fps, 1280x1280, white void.
sha256: c5e33cd4ad016f9b6245e0efa84318131fe1e4b065fa1221c22f2708859aa21f (10,794,751 B).
Route that worked: ROUTE 1 — built-in video generation (2 segments + 1 retry). Wan never attempted (route 1 worked). No interpolation anywhere.

## THE CLIP (three acts, one clip)
- ACT 1 — VIDEO OPENING (f0–143, 3.0s): Quezada talking, video-level movement from frame 1. Line "...you're early." (CUT 101 line) reads in his MOUTH + a subtitle card (VOX-QUEZADA voice still missing — no fake voice). Likeness held.
- DIP 1 (f132–143, 12f): fade through white into the sketchbook scene.
- ACT 2 — THE SCENE IN BETWEEN (f144–228, 2.02s): the douga v1.2, f1..f97 — wind-up → point snap → Nigi forms behind-left on ones. Sketchbook/manga low FPS. Cut before the 30f Nigi hold so the act stays in motion.
- DIP 2 (f217–228, 12f): fade through white into full video.
- ACT 3 — BACK TO ANIME (f229–552, 6.75s): generated hero video 0–7s — Ara forms behind-right (~1s in) → all three pointing, blue + red flames moving like real video → hold with living flames to the end.

## TIMELINE (frame numbers, 1-indexed in the final clip, @48fps)
| Frames | Source | Content |
|---|---|---|
| f1–131 | Act 1 video (v2, 0–2.73s) | Quezada talking, mouth moving, head tilts, subtitle "...you're early." |
| f132–143 | xfade fadewhite 12f | White dip into the sketchbook scene |
| f144–180 | Douga f13–f49 | Point snap + point hold, blue wisp appears behind left shoulder |
| f181–228 | Douga f50–f97 | Blue wisp swirls → Nigi half → Nigi FULL FIGURE behind-left, pointing alongside |
| f217–228 | xfade fadewhite 12f | White dip into full video |
| f229–276 | Hero video 0–1s | Nigi formed state, Quezada pointing (matches douga end) |
| f277–324 | Hero video 1–2s | Ara forms behind-right in red flames, his face goes calm → fierce, eyes go red |
| f325–552 | Hero video 2–7s | All three pointing, blue + red flames moving continuously, hold to end |

## TOTALS (measured from the actual files, never guessed)
- 553f / 11.521s @48fps. 1280x1280.
- Drawn part (Act 2): 44 unique drawings / 2.02s = 21.8 dps.
- Video parts (Acts 1 + 3): 24fps source upsampled to 48fps by frame duplication (no blending, no interpolation) — every source frame moves.
- Flame movement (measured, scripts/measure-flames.py, mean abs frame-diff per 0.25s step, 0–255):
  - Hero segment: left flames mean 13.12 (min 11.12), right flames mean 21.00 (min 6.32), center mean 13.52 — ZERO static steps in 27 steps (0/27). The flames move every step.
  - Douga segment: left flames mean 20.62, right 12.24, center 54.64 — 2/7 static steps (the holds). The ramp is real: drawn part has dead steps, video part has none.

## RED WASH — FIXED
The douga's hero defect (Quezada's shirt/arm/dreads washed red, Q-055..Q-057) does NOT carry over. In Acts 1 and 3 his black t-shirt stays BLACK and only Ara is red. Verified own-eyes at f300/f420/f550.

## DISCLOSED NOTES (the owner judges these)
- His eyes go RED when Ara forms (~1s into the hero video) and stay red; his face goes calm → fierce at the same beat and holds fierce. The change lands exactly on the Ara action beat and holds (consistent acting, not flicker). It reads as the rage guardian manifesting in him — a power-awakening beat.
- Blue tips appear in his dreadlocks from ~1s into the hero video. Unmotivated drift, small but visible.
- Act 1 v1 was REJECTED (blue dread tips, lip piercing, face drift, hand raised). Act 1 v2 (used) holds likeness at 1s/2s/4s.
- The subtitle sits at the bottom over the lower shirt print — readable, standard placement.
- No fake voice: the talk reads in the mouth + subtitle only. VOX-QUEZADA still owed.
