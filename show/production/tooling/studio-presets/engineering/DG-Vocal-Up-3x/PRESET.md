# DG-Vocal-Up-3x — vocal-forward mix, 3x level (the current intro)
Status: READY — proven on "dream girl (diary in pink)" v2.1 (3x EN).
Owner order 2026-11-13 ~21:17 CT.

## What this is
The industry-standard vocal-forward stack that takes a vocal from buried
to cutting through WITHOUT just turning the fader up. 3x is the loudest
of the three levels (1x = v2, 2x = `../DG-Vocal-Up-2x/`, 3x = this one).
3x EN is the current intro vocal.

## Settings (`mix_v21_en.txt`, in this folder — ffmpeg filter graph)
Applied on the vocal bus inside the full mix, after the DG-Vocal-Chain-v2
shaping + mix:
- Vocal gain +6 dB (2.0× amplitude — NOT 3×).
- Parallel compression 4:1, threshold 0.01, attack 5 ms, release 100 ms,
  makeup ×2, blended 0.5 under dry.
- Presence lift +2 dB @ 3 kHz (wide).
- Instrumental broadband sidechain duck keyed by the vocal bus: threshold
  0.015, ratio 2, attack 5 ms, release 150 ms, RMS detection — ~2–3 dB
  gain reduction while singing, full in the gaps.
- Final loudnorm dual-pass −14 LUFS / −1 dBTP (house spine).

## Why this stack (research — 7 sources + owner's 20-DSP doc §D)
The answer is almost never more volume — it is making room. Measured pop
window (3,054 Billboard hits): vocal ~0 dB vs the instrumental while
singing, ~+4 dB in the 2–5 kHz presence band. This stack closes the gap
with gain + density + presence + ducking (~+13–15 dB presence-band
prominence), not with a tripled fader. Band-split ducking was measured
and REJECTED: ffmpeg cannot pass the 2–5 kHz split transparently
(reconstruction diff RMS −30.2 dB) — it would color the locked instrumental.

## Proven on (gate — measured)
- v2.1 EN: vocal −0.9 dB hook / −4.2 dB chorus 1 / −4.2 dB final chorus
  vs the ducked beat (v2 was −14.7 / −16.1 / −15.8 dB) — +12 to +14 dB.
  Presence band +3.5 dB (target +4 dB). −14.50 LUFS / −1.09 dBTP.
  No clipping. Tails clean.
- v2.1 JP: vocal back from missing (+29 to +47 dB in choruses), presence
  +3.1 dB. 3x JP is OWNER-ONLY (owner hears "fight noises"; measured crest
  factor ~21.4 dB vs EN ~15 dB — the rendering, not the mix level).
- Files: branch `music/theme-song-v2-vocal`, release `theme-song-v2-vocal`
  (3x EN ORIGINAL + FADEIN, 3x JP OWNER-ONLY).

## Use
- Apply AFTER the vocal-chain preset, on the vocal bus inside the full mix.
- If 3x is too loud for a song, step down to 2x — do not re-tune this
  preset's numbers per song. The levels are the preset.
