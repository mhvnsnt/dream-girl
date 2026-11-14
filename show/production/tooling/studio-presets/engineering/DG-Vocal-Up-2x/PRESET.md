# DG-Vocal-Up-2x — vocal-forward mix, 2x level (the middle)
Status: READY — proven on "dream girl (diary in pink)" v2.2 (2x EN + JP).
Owner order 2026-11-13 ~21:17 CT.

## What this is
The same industry-standard vocal-forward stack as `../DG-Vocal-Up-3x/`,
run gentler. 2x sits between v2 (1x) and 3x as designed — a real audible
difference for A/B comparison, ~4–5 dB below 3x, ~7–8 dB above v2 (EN).

## Settings (`mix_v22_en.txt`, in this folder — ffmpeg filter graph)
Same stack as 3x, gentler numbers:
- Vocal gain +4 dB (not +6 dB).
- Parallel compression 4:1, threshold 0.01, attack 5 ms, release 100 ms,
  makeup ×2, blended 0.35 under dry (not 0.5).
- Presence lift +1.5 dB @ 3 kHz (not +2 dB).
- Instrumental broadband sidechain duck: threshold 0.02 (not 0.015),
  ratio 2, attack 5 ms, release 150 ms, RMS detection — ~2 dB gain
  reduction while singing.
- Final loudnorm dual-pass −14 LUFS / −1 dBTP (house spine).

## Proven on (gate — measured)
- v2.2 EN: vocal −5.4 dB hook / −8.6 dB chorus 1 / −8.4 dB final chorus
  vs the ducked beat. Presence band −1.1 dB. −15.18 LUFS / −1.09 dBTP.
- v2.2 JP: vocal −7.6 dB hook / −9.5 dB chorus 1 / −6.5 dB final chorus.
  Presence band −0.4 dB. −14.99 LUFS / −1.04 dBTP. Tails clean.
- JP note: the 2x gain is 2 dB gentler, so the attacks are quieter in
  absolute terms — but the crest factor is UNCHANGED between 2x and 3x
  (~21.4 dB). If 2x JP still sounds like fight noises to the owner, it
  is the rendering, not the mix level.
- Files: branch `music/theme-song-v2-vocal`, release `theme-song-v2-vocal`.

## Use
- The middle level. Pick 2x when 3x is too loud and 1x is too quiet.
- Do not re-tune this preset's numbers per song. The levels are the preset.
