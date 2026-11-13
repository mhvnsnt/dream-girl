# GATE REPORT — VALERIE 007 CLIPS v1 (2026-11-12 ~19:40 CT)

Owner order 2026-11-12 ~19:26 CT. Three clips, 1280x1280, 24fps, 5.000s each, silent.
Method: built-in video generation, image-conditioned on the three APPROVED Valerie portraits only. NO text-to-image, NO AI Horde, NO hand-tooling. Finals normalized with ffmpeg only (scale 944x1280 + diary-pink 240,200,203 pillarbox, audio stripped, 24fps).

## Gate 1 — SAFETY (first, before showing/staging): PASS ALL THREE
tools/photosensitivity/check_flash.py on the final files (finals/safety.json):
- Clip 1 gun-barrel: 0 general / 0 red flashes, max 0/s — WCAG PASS, Japan PASS.
- Clip 2 casino: 0 general / 1 red flash total, max 1/s — WCAG PASS, Japan PASS.
- Clip 3 fangs: 0 general / 0 red flashes, max 0/s — WCAG PASS, Japan PASS.

## Gate 2 — LIKENESS (own-eyes vs the 3 approved portraits + nose/teeth/lips correction): PASS
- All three: hair over eyes in EVERY frame checked (no eyes drawn — the lock holds, including the clip-3 close-up where the generator most wanted to draw eyes).
- Deep warm brown skin holds (clip 1 has a pink-light cast from the diary background, not a lightening — disclosed).
- Thick build holds; corset + front lacing, pleated mini, sheer thigh-highs, lace-up platform boots, spiked choker present.
- Clip 3: broad nose with rounded tip PROMINENT, full plump glossy lips, defined white upper teeth + two long pointed YAEBa fangs clearly visible when the mouth opens, fang tips still showing when it closes. The fang beat lands.
- Disclosed drifts: polka-dot sheer sleeves (carried from the approved portrait's own drift, consistent, not new); clip 2 choker reads as a buckle collar for the first ~2s, spiked after; clip 1 v2's iris is a white spotlight circle, softer than v1's black manga gun-barrel (the 007 feel is weaker in the opening).

## Gate 3 — MOVEMENT (every drawing a different pose/position): PASS WITH NOTE
Measured changed-fps (OpenCV frame-diff, threshold 1.0, 160x160 gray): clip 1: 23.8 (119/120 frames change), clip 2: 23.8 (119/120), clip 3: 23.6 (118/120). Real motion in all three (iris + color bleed + walk + push-in + mouth opening). NOTE: these are video-generation clips, not discrete douga drawings — the figure's pose is largely one held pose per clip with camera + secondary motion (hair sway, color bleed, mouth). That matches the owner-graded V4 video-route precedent (video-ramp, talking shots), but it is not 12-drawings-per-second douga. Honest tier reflects this.

## Gate 4 — DPS (measured from files, never below 12): PASS
Changed-fps (above) 23.6–23.8 on all three — above the 12 floor. Note: this is continuous video motion, not counted douga drawings; the number is the measured frame-change rate, not a drawings-per-second count.

## Audio (talking-shots lesson — probed before claiming silent)
ALL generator outputs baked in loud audio (clip 1 v2 mean -20.5 dB / max -3.4 dB; clip 2 mean -23.1 / max -6.9 dB; clip 3 v1 mean -31.0 / max -5.3 dB; clip 3 v2 mean -23.0 / max -4.4 dB). Content of the audio was not listened to; the clips are silent by design, so all audio was STRIPPED in the finals (ffmpeg -an; finals have no audio stream). Raw generator files in the workdir keep their audio — do not ship those.

## Honest tier: V2 (intro / transition / surrounding)
Pre-pro + production are strong for the video route; no satsuei pass yet is the weakest phase, and the motion is video-generated (held pose + camera/secondary motion), not douga. Owner's grade stands.

## Rejected versions (UNUSED, in workdir only, never staged)
- Clip 1 v1: fake speech-bubble text ("James.. Vun-barie!") + eyes visible in late frames.
- Clip 3 v1: mouth never opens — no fangs, no teeth; the fang beat did not happen.
- Both superseded by v2 re-generations with explicit guards (no text anywhere; eyes fully hidden; mouth must open for fangs). The no-reword rule covers REFUSALS, not defect fixes — neither version was a refusal; no route refused Valerie content at any point.

## Staging
Branch cuts/valerie-007 (from main 74e92a51), NO merge, no PR. Files: finals/valerie-007-clip1-gunbarrel.mp4 (4,853,747 B, sha edcd0010…), finals/valerie-007-clip2-casino.mp4 (8,896,433 B, sha 6cf4e182…), finals/valerie-007-clip3-fangs.mp4 (3,275,045 B, sha f8b95bde…), FRAME-MAP-VALERIE-007.md, GATE-REPORT-valerie-007-v1.md, finals/safety.json.
