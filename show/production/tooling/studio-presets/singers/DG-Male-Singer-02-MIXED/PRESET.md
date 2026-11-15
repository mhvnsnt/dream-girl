# DG-Male-Singer-02-MIXED — Dream Girl Male Singer 2 (full vocal chain on)
Status: READY — rendered and proven (see PROOF below). Owner order 2026-11-14 ~22:19 CT (the gecs song).

## What this is
Male Singer 2 (CANARY, snap-only shaped) WITH the full vocal chain on it:
the DG-Vocal-Chain-v2 base, tempo-adapted to 170 BPM (dotted-eighth delay
265 ms instead of the theme's 300 ms at 150 BPM). The RAW preset
(`../DG-Male-Singer-02-RAW/`) is the same voice dry. Keep the two side by
side; never mix them up.

## The chain (DG-Vocal-Chain-v2 @ 170 BPM — mix_vocal_gecs.sh)
ffmpeg filter chain, in order:
1. highpass f=150 (lead HP)
2. mud cut: equalizer f=300, g=-3
3. presence: EQ 3000 Hz +3, 5000 Hz +2, 8000 Hz +2, 12000 Hz +3
4. de-esser: equalizer f=6500, width 0.5, g=-2
5. compressor: threshold -18 dB, ratio 3:1, attack 10 ms, release 100 ms
6. chorus 0.7:0.9:55:0.4:0.25:2
7. dotted-eighth delay 265 ms, 18% wet (dry/wet split + amix)
8. space: aecho 0.9:0.5:60|120:0.2|0.1 (short multi-tap echo, stands in
   for the plate reverb)
9. Haas widening (side_gain 0.9) — mono in, stereo out
10. limiter 0.89
- Shaper (upstream, in the RAW preset): `shape_singer2.py`, snap-only —
  pitch x1.0, formant x1.0, breath x0.5, C# minor autotune snap, 55 ms glide.
  The shaper is the ONE formant stage. Never apply a second formant shift
  downstream (owner's 20-DSP doc rule: double-formant = back to chipmunk).
- LEVEL NOTE (measured 2026-11-15): this chain loses ~23 dB by design
  (comp GR ~7 dB + amix normalize -6 dB + aecho out-gain -6 dB + chorus).
  Shaped vocal chorus RMS -12.4 dB -> mixed vocal chorus RMS -35.8 dB.
  That is EXPECTED, not a bug. Level is restored by vocal-up gain at mix
  time (see Producer Pack 2): +26 dB for this song, set from measurement
  so the intro vocal sits essentially equal to the beat (ratio -0.6 dB EN /
  +1.0 dB JP) and never below the theme's vocal level. Do NOT "fix" the
  chain's level loss by changing the chain — the chain is the tone; the
  mix sets the level.

## PROOF (rendered, verified)
- `vocal-en-canary-mixed.wav` (22,123,634 B, 125.42 s, stereo) and
  `vocal-jp-canary-mixed.wav` (22,123,634 B, 125.42 s, stereo) — the full
  shaped vocals through this chain. Chorus-window RMS -35.8 dB (EN) /
  -35.8 dB (JP) pre-gain — the -23 dB chain loss above, as designed.
- Proven on: "dream girl (pink ink)" EN + JP final mixes (branch
  `music/dream-girl-gecs-song`): EN master -9.85 LUFS / -0.68 dBTP,
  JP master -9.69 LUFS / -0.80 dBTP. Intro vocal ratio vs ducked beat:
  -0.6 dB (EN) / +1.0 dB (JP) — meets the owner's >= -0.9 dB bar.
- Files live in the gecs song workdir
  (`~/workspace/_dreamgirl-gecs-song-20261114/`); the scripts in this
  folder (`shape_singer2.py`, `mix_vocal_gecs.sh`) are the reproducible
  chain. (Script copies: see below.)

## Use
- To mix a new Singer 2 line: shape it snap-only, run it through
  `mix_vocal_gecs.sh`, then set vocal-up gain from MEASUREMENT at mix
  time (never guess the gain — measure the intro vocal vs the beat and
  the intro ratio, same method as Producer Pack 2).
- The delay time is tempo-derived (dotted-eighth = 0.75 beat): 265 ms at
  170 BPM. For another tempo, recompute: delay_ms = 0.75 * 60000 / BPM.
