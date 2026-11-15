# MIX REPORT — "dream girl (pink ink)" (gecs song)
Rendered + mixed + mastered 2026-11-15 ~05:20–05:45 CT (lane d81a7f77).
Owner direction 2026-11-14 ~23:13/23:15 CT: hyperpop genre standard,
vocals at least as loud as the theme's vocals (intro binding).

## Finals (branch music/dream-girl-gecs-song, NO MERGE)
- dream-girl-gecs-en.wav — 22,123,634 B, 125.42 s, 44.1 kHz stereo
- dream-girl-gecs-en.mp3 — 5,019,733 B, 320k
- dream-girl-gecs-jp.wav — 22,123,634 B, 125.42 s
- dream-girl-gecs-jp.mp3 — 5,019,733 B, 320k

## Measured master (two-pass loudnorm, verified by re-measure)
| version | target | measured |
|---|---|---|
| EN | -9 LUFS / -1 dBTP | **-9.85 LUFS / -0.68 dBTP** |
| JP | -9 LUFS / -1 dBTP | **-9.69 LUFS / -0.80 dBTP** |
0.85 / 0.69 LU under target: the -1 dBTP ceiling binds (the limiter holds
the peaks, so integrated loudness lands just under). Accepted and reported.

## Mix measurements (window RMS, 170 BPM bar = 1.4118 s)
| window | beat | ducked beat (GR) | vocal-in-mix | ratio vs ducked beat |
|---|---|---|---|---|
| EN intro 0-4 | 0.1456 | 0.1387 (-0.4 dB) | 0.1300 (-17.7 dB) | **-0.6 dB** |
| EN chorus1 20-28 | 0.2008 | 0.1346 (-3.5 dB) | 0.2407 (-12.4 dB) | +5.1 dB |
| EN verse2 36-44 | 0.1604 | 0.1328 (-1.6 dB) | 0.1601 (-15.9 dB) | +1.6 dB |
| JP intro 0-4 | 0.1456 | 0.1402 (-0.3 dB) | 0.1566 (-16.1 dB) | **+1.0 dB** |
| JP chorus1 20-28 | 0.2008 | 0.1340 (-3.5 dB) | 0.2359 (-12.5 dB) | +4.9 dB |
| JP verse2 36-44 | 0.1604 | 0.1295 (-1.9 dB) | 0.1670 (-15.5 dB) | +2.2 dB |

Targets: intro vocal bus >= -30.7 dB (theme 3x level) — MET by ~13 dB
(-17.7 / -16.1 dB). Intro vocal-to-beat ratio >= -0.9 dB — MET (-0.6 / +1.0).
Chorus is vocal-forward (+5 dB over the ducked beat) — genre-appropriate
for hyperpop; the owner is the final ear. Duck GR 2-3 dB while singing
(chorus 3.5 dB is 0.5 dB over the method range — the duck doing its job).

## Chain (see DG-Male-Singer-02-MIXED preset + Producer Pack 2)
- Vocal chain: DG-Vocal-Chain-v2 @ 170 BPM (mix_vocal_gecs.sh, delay 265 ms).
  Chain loses ~23 dB by design (comp + amix normalize + aecho out-gain);
  level restored by vocal-up gain +26 dB at mix time, set from measurement.
- Mix: sidechain duck on the beat (threshold -17 dB, ratio 2, attack 10 ms,
  release 100 ms), vocal-up +26 dB, amix, limiter 0.95. (mix_gecs.py)
- Master: two-pass loudnorm I=-9:TP=-1:LRA=11.
- Voice: CANARY snap-only (shape_singer2.py pitch 1.0 / formant 1.0 /
  breath 0.5, C# minor autotune 55 ms glide). Full-song measured range:
  EN median C5 (528 Hz), JP median C5 (535 Hz), robust range A4–E5.

## Known defects (flagged, owner decides)
- EN line repeats multi-syllable words (72 spots, 163 notes). The JSON has
  no syllabic marks, so every note sings the full hyphenated word ("diary"
  3x, "everybody" 4x, "Tammy's" 2x, "pages" 2x...). Proven from the pipeline
  code + JSON. The EN mix ships with this defect flagged; the fix is the
  same per-syllable-word method as the JP romaji fix (JSON fix + re-render).
  Do NOT re-render EN without the owner's call.
- JP line is CLEAN (all 11 sections RMS 0.08–0.20, zero placeholder warnings).
- LICENSE FLAG: CANARY is CC BY-NC-ND 4.0 + Commons Clause — commercial
  use needs a paid license. Flag the owner before any commercial release.
