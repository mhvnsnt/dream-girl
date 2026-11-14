# DG-Loudnorm-House — house loudness spine (−14 LUFS / −1 dBTP)
Status: READY — locked. Proven on every theme-song mix (v1, v2, v2.1, v2.2,
fade-in). Owner order 2026-11-13 ~21:17 CT.

## What this is
The house loudness target every Dream Girl mix is mastered to. It is a
SPINE, not a suggestion — do not move it per song.

## Settings
- Integrated loudness: −14 LUFS.
- True peak: −1 dBTP (max).
- Method: ffmpeg `loudnorm` dual-pass (two-pass loudnorm: first pass
  measures, second pass applies). Linear normalization to the target.
- Every theme-song mix measured on this spine:
  - v2 EN −14 / −1 dBTP (target), v2 JP same.
  - v2.1 EN −14.50 LUFS / −1.09 dBTP; v2.1 JP −14.64 / −1.08.
  - v2.2 EN −15.18 LUFS / −1.09 dBTP; v2.2 JP −14.99 / −1.04.
  - 3x EN fade-in −14.51 LUFS / −1.09 dBTP.
  (Small under-target variance is the loudnorm dual-pass landing, not a
  different target — the target is −14 / −1 every time.)

## Do not
- Do NOT master louder than −14 LUFS to compensate for a buried vocal.
  Streaming normalizes it away, and the house spine is locked. A buried
  vocal is fixed by the vocal-up preset (make room), never by mastering louder.
- Do NOT use the commercial mastering-module benchmark from the 20-DSP
  doc (−7 to −9 LUFS, §E.15) as the house target. That figure is the
  commercial benchmark in the teardown, NOT a change to this spine. The
  doc itself says so (§E.15 house lock note + §G).
- Reference: owner's 20-DSP doc
  `show/production/tooling/music-wave/VOCAL-CHAIN-DIGITAL-FAIRY-YAMEII-DEKO-20DSP.md`
  (§G: "FFmpeg loudnorm: -14 LUFS / -1 dBTP house spine (locked, do not
  move to -7/-9)").
