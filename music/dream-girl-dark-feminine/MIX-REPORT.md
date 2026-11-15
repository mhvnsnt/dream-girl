# MIX REPORT — Dream Girl dark feminine song ("dream girl (not enough)")

Lane: dark feminine successor (session 5dbd423e), 2026-11-15.
Owner direction 2026-11-14 ~23:13 + ~23:15 CT (both new songs).

## Owner direction (verbatim substance)

- 23:13: beat-to-vocal loudness ratio follows the theme song
  (Producer Pack 1) as baseline. Beat/instrumental may run a LITTLE
  louder than the theme (more bass/energy) — but vocals must be AT
  LEAST as loud as the first song's vocals, at minimum in the intro.
  Mix industry standard, professional, per the song's genre.
- 23:15: get the mixed vocals mixed and the track mixed and mastered,
  engineered in the style of the song it's inspired by, and in that
  genre and industry standard toward the genre standard — vocally and
  beat-wise and instrumentally, mix-wise and master-wise, all of it
  toward that genre's standard and the reference's sound.

## Measured baselines (theme song, recorded by the predecessor)

- Theme RAW vocal (vocal-en-liee-raw.wav): loudest 3 s RMS 0.1477
  @56.5 s, peak 0.642, integrated -19.35 LUFS.
- Theme FINAL mix (dream-girl-theme-v2-vocal.wav): intro 0-12.8 s
  RMS 0.1060, 30-45 s RMS 0.0923, peak 0.864, integrated -16.43 LUFS.
- Theme v1 INSTRUMENTAL: intro 0-12.8 s RMS 0.0435, 30-45 s RMS 0.0575.
- Vocal-in-mix (uncorrelated estimate sqrt(mix^2 - beat^2)):
  intro ≈ 0.0967 RMS; 30-45 s ≈ 0.0722 RMS.
- **TARGETS for this song: intro vocal >= 0.097 RMS (sung window),
  sung passages generally >= 0.07 RMS. Master: house spine
  -14 LUFS / -1 dBTP.**

## The vocal stems (measured)

| stem | overall RMS | peak | tag 9.6-14.4 s | verse 14.4-38.4 s | chorus 51.2-76.8 s |
|---|---|---|---|---|---|
| EN RAW (Hanami) | 0.0771 | 0.687 | 0.0526 | 0.0619 | 0.0960 |
| JP RAW (Hanami) | 0.0834 | 0.673 | — | — | 0.1037 |
| EN shaped | 0.0698 | 0.664 | 0.0472 | 0.0549 | 0.0881 |
| JP shaped | 0.0747 | 0.650 | — | — | — |
| EN MIXED | 0.0741 | 0.544 | 0.0567 | 0.0759 | 0.0791 |
| JP MIXED | 0.0743 | 0.544 | 0.0711 | 0.0756 | 0.0767 |
| beat RAW | 0.1849 | 0.890 | 0.1524 | 0.1943 | 0.1978 |

(The JP tag/verse cells are not separately tabulated; the JP stem
measures in the same ballpark as EN throughout — see the final-mix
table below.)

## The mix chain (what was fixed, and why)

Three real bugs were found by measurement and fixed in this session.
All three are documented here so a later lane does not re-introduce them.

### 1. Single-pass loudnorm crushes the quiet tag (vocal chain)

- Symptom: after `mix_vocal_darkfem.sh`, the intro tag measured
  0.0073 RMS (shaped stem: 0.0472) — crushed ~6.5x — while the chorus
  held at 0.0879. The tag is the song's hook ("dream girl").
- Cause: single-pass loudnorm falls back to DYNAMIC gain. Measured
  directly: it boosted the loud chorus ~7x but the quiet tag only
  ~1.1x. (A loudnorm-only test on the shaped stem boosted the tag
  0.0472 -> 0.0594 and the chorus 0.0881 -> 0.1659 — loudnorm alone
  is fine; the crush came from the interaction with the chain's
  static gains + dynamic loudnorm.)
- Fix: two-pass loudnorm in `mix_vocal_darkfem.sh` (measure, then a
  single LINEAR gain). Result: tag 0.0567, chorus 0.0791 — the
  tag/chorus ratio is preserved.

### 2. amix normalize=1 halves each input (vocal chain AND final mix)

- Symptom: the final mix measured quieter than the beat alone in
  every window (mix chorus 0.1735 vs beat 0.1978), so the
  vocal-in-mix estimate sqrt(mix^2 - beat^2) came out 0.0000.
- Cause: ffmpeg `amix` defaults to `normalize=1`, which scales EACH
  input by 1/inputs (halves them). The mix was beat/2 + vocal/2.
- Fix: `normalize=0` on every amix in `mix_vocal_darkfem.sh` (the
  dry/wet delay mix) and in `mix_final.py` (the beat+vocal mix).
  After the fix the pre-loudnorm mix matches the expected sum
  (chorus mixed 0.2199 vs expected sqrt(beat^2+vocal^2) = 0.2191).

### 3. Single-pass loudnorm on the master undershoots -14 LUFS

- Symptom: single-pass loudnorm (linear=true) produced -24.26 LUFS
  integrated (target -14) and broke the mix balance (chorus
  vocal-in-mix measured 0.0000).
- Fix: two-pass loudnorm in `mix_final.py` (measure, then apply with
  measured_I/TP/LRA/thresh + offset + linear=true). Result:
  EN -14.00 LUFS / -3.86 dBTP; JP -13.99 LUFS / -4.02 dBTP.

### 4. The vocal-in-mix estimate must use the loudnorm gain

- The naive estimate sqrt(final_mix^2 - raw_beat^2) is INVALID after
  mastering: the loudnorm changes the gain (here G = 0.59, -4.6 dB),
  so the final mix is quieter than the raw beat even with the vocal
  present. Correct method: get G from a vocal-free window
  (bars 0-5: final RMS / beat RMS), then
  vocal-in-final = vocal_stem_RMS x vocal_up_gain x G
  (x tag-boost where the ride applies). All numbers below use this method.

## Final mix settings

- Vocal-up: +8.0 dB (set from measurement; the default +2 dB left the
  tag at 0.0458 and the verse at 0.0527).
- Intro-tag fader ride: x1.5 (+3.5 dB) on bars 6-8 (9.6-14.4 s) with
  0.6 s smooth ramps. The tag renders softer than the chorus in the
  DiffSinger stem (raw tag 0.0526 vs raw chorus 0.0960); the ride is a
  standard vocal automation for the hook, not a fix for a broken render.
- Beat at unity. Limiter 0.95 on the mix. Two-pass loudnorm master.
- Re-runnable: `python3 mix_final.py --lang en|jp --vocal-up 8.0 --tag-boost 1.5`.

## Final-mix verification (measured, all PASS)

Loudnorm gain G from the vocal-free bars 0-5 window.

| window | EN vocal-in-final | JP vocal-in-final | target | verdict |
|---|---|---|---|---|
| intro tag 9.6-14.4 s | 0.1027 | 0.1162 | >= 0.097 | PASS |
| chorus 1, 51.2-76.8 s | 0.1110 | 0.1089 | >= 0.072 | PASS |
| verse 1, 14.4-38.4 s | 0.0789 | 0.0760 | >= 0.072 | PASS |
| final chorus 155.2-179.2 s | 0.1139 | 0.1084 | >= 0.072 | PASS |

| file | integrated LUFS | true peak | peak (sample) | overall RMS | verdict |
|---|---|---|---|---|---|
| EN final | -14.00 | -3.86 dBTP | 0.562 | 0.1480 | PASS (house spine) |
| JP final | -13.99 | -4.02 dBTP | 0.549 | 0.1463 | PASS (house spine) |

Notes:
- The reference master is much louder (~-7 LUFS, peak clipped). The
  house spine (-14 LUFS) is the standing rule for Dream Girl songs, so
  the master follows it; the reference's loudness is a mix-balance
  lesson (bass forward, vocal up front), not a mastering target to copy.
  If the owner wants it louder, that is his call.
- The vocal is 181.2 s vs the beat's 179.25 s — the final mix carries
  the ~2 s vocal release tail (the mix runs `duration=longest`).
- No literal playback was available to this lane; the owner is the
  final ear on the full song.
