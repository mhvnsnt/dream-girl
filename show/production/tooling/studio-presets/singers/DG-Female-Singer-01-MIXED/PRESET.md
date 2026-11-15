# DG-Female-Singer-01-MIXED — Dream Girl Female Singer 1 (full vocal chain ON)
Status: READY — rendered and proven (see PROOF below). Owner order 2026-11-13 ~21:17 CT.
Voice picked 2026-11-15 ~10:12 UTC by measurement. Fills the OPEN slot
(this file was the OPEN placeholder).

## Preset metadata — what this voice IS (by measured data, not by label)
- Voicebank: DiffSinger Hoshino Hanami -LoveSong- AI For DiffSinger
  [Beta2] (lottev1991) — the SAME voice as
  `../DG-Female-Singer-01-RAW/`. See that preset for the bank, the
  measured soprano range (median B4, robust G#4–E5, centroid 2298 Hz
  raw), and the rejected Miyo candidate.
- Classification (MEASURED): SOPRANO — feminine range, darker timbre
  than LIEE. The chain does not change the range — shaping is formant
  x1.2 with NO pitch shift — so the range holds through the mix.
  (Shaped S05: median 482.0 Hz = B4; robust G#4–E5; centroid 1871 Hz;
  sung RMS 0.0840; peak 0.431.)
- Standing rule: a voice's gender/range is decided by MEASURED pitch
  data, never by the voicebank's label or the synthesizer's default.
  See the library README.

## What this is
The SAME voice as `../DG-Female-Singer-01-RAW/` (Hanami, the dark
feminine song vocal) WITH the full vocal chain on it: Avanna shaping +
the dark-tuned vocal chain. This is the finished singer — the voice as
it sounds on the record. The RAW preset is the dry voice; this one is
the voice, engineered.

## Chain (in order — exact settings, all verified on the dark feminine song)
### Stage 1 — Avanna shaping (`shape_female1.py`, in this folder)
Avanna-style WORLD-vocoder shaping for a vocal ALREADY singing at the
right pitch. ONE formant stage only.
- Pitch: NO shift (x1.0). The vocal is already on-pitch.
- Formant: x1.2 gentle darkening toward the dark feminine character.
  (Male Singer 1 used x1.2 brightening toward Avanna; here x1.2
  DARKENS — Hanami's centroid drops 2298 -> 1871 Hz without muffling.)
- Autotune: snap to Ab MAJOR (the song's key), 55 ms glide on log-F0.
- Breathiness: aperiodicity x0.5 (crisper consonants).
- Unvoiced gaps <200 ms interpolated (no silent dropouts inside phrases).
- Output: `vocal-en-hoshino-shaped.wav` / `vocal-jp-hoshino-shaped.wav`
  (181.20 s each).
- RULE (owner's 20-DSP doc §C): never add a second formant stage
  downstream of this one. Double-formant = back to chipmunk.

### Stage 2 — Mix chain (`mix_vocal_darkfem.sh`, in this folder)
ffmpeg chain adapted from the owner's vocal-mix v19, retuned for the
dark bass-heavy seductive high-energy pop genre (owner 23:15: engineer
everything toward THAT genre's standard).
- HP 150 Hz; mud cut 300 Hz -3 dB; EQ +3 dB @ 3 kHz (presence — the
  vocal must cut through a loud bass bed), +2 @ 5 kHz, +1 @ 8 kHz,
  +1 @ 12 kHz (restrained highs — DARK genre, not bright);
  de-esser 6.5 kHz -2 dB.
- Compressor -20 dB threshold, 4:1, attack 10 ms, release 100 ms
  (denser than the theme's -18 dB/3:1 — the reference vocal is
  compressed hard and sits ON TOP of the bass).
- Chorus; dotted-eighth delay 300 ms @ 150 BPM, 18% wet send,
  LOWPASSED at 3.5 kHz so the echoes sit DARK, not bright;
  aecho space 60|120 ms; Haas widening (side gain 0.9).
- Limiter 0.89.
- Two-pass loudnorm stem-level I=-18 LUFS / TP=-1 (a single LINEAR
  gain — single-pass loudnorm falls back to DYNAMIC gain, which
  crushed the quiet intro tag 0.0472 -> 0.0073; see the song's
  MIX-REPORT.md). The dry/wet amix runs normalize=0 (the default
  normalize=1 halves each input).
- Output: `vocal-en-female1-mixed.wav` / `vocal-jp-female1-mixed.wav`
  (31,994,978 B each, 181.38 s, stereo).
- Measured (EN MIXED): overall RMS 0.0741, peak 0.544; tag
  9.6-14.4 s 0.0567, verse 0.0759, chorus 0.0791.
  (JP MIXED: overall 0.0743, peak 0.544; tag 0.0711, verse 0.0756,
  chorus 0.0767.)

### Stage 3 — Vocal-up in the final mix (NOT in this preset)
The final mix sets the vocal level from measurement, not from this
preset: vocal-up +8.0 dB + intro-tag fader ride x1.5 on bars 6-8
(the "dream girl" hook), in `mix_final.py` (song folder). Measured
finals (see the song's MIX-REPORT.md): intro tag vocal-in-mix
EN 0.1027 / JP 0.1162 (target >= 0.097); chorus EN 0.1110 /
JP 0.1089 (target >= 0.072); verse EN 0.0789 / JP 0.0760
(target >= 0.072). Master: house spine -14 LUFS / -1 dBTP
(EN -14.00 / -3.86 dBTP; JP -13.99 / -4.02 dBTP).

## PROOF
- `test-phrase-mixed.wav` + `.mp3` — the intro tag ("dream girl",
  bars 6-8, 9.6-14.4 s), cut from the mixed EN stem. The hook, engineered.
- `vocal-en-female1-mixed.wav` (31,994,978 B, 181.38 s) — full EN
  mixed vocal. `vocal-jp-female1-mixed.wav` (same size) — full JP
  mixed vocal.
- Song: "dream girl (not enough)" — dark feminine song, 150 BPM,
  Ab major, 112 bars. Full song + mix report on branch
  `music/dream-girl-dark-feminine`.
