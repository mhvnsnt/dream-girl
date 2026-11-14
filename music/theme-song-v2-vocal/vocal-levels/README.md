# DREAM GIRL THEME — VOCAL LEVELS (pick any version, any time)
"dream girl (diary in pink)" — 150 BPM, F minor, 99.6s. All versions are the
same song on the locked v1 instrumental, same LIEE/DiffSinger vocal, only the
vocal level differs. Pick by level + language from the filename. No
re-rendering needed — every version is saved here (mp3 for listening, wav for
future work) and in Release theme-song-v2-vocal.

## THE SIX MIXES (+ fade-in variant)

| File | Level | Language | Vocal vs beat (hook / chorus1 / finchorus) | Presence band 2–5kHz (chorus1) | LUFS / true peak |
|---|---|---|---|---|---|
| dream-girl-theme-vocal-1x-en | 1x (original v2) | EN | -14.7 / -16.1 / -15.8 dB | — | -14 / -1 dBTP |
| dream-girl-theme-vocal-1x-jp | 1x (original v2) | JP | -33.5 / -46.3 / -49.6 dB | — | -14 / -1 dBTP |
| dream-girl-theme-vocal-2x-en | 2x (v2.2) | EN | -5.4 / -8.6 / -8.4 dB | -1.1 dB | -15.18 / -1.09 dBTP |
| dream-girl-theme-vocal-2x-jp | 2x (v2.2) | JP | -7.6 / -9.5 / -6.5 dB | -0.4 dB | -14.99 / -1.04 dBTP |
| dream-girl-theme-vocal-3x-en-ORIGINAL | 3x (v2.1) ORIGINAL | EN | -0.9 / -4.2 / -4.2 dB | +3.5 dB | -14.50 / -1.09 dBTP |
| dream-girl-theme-vocal-3x-en-FADEIN | 3x + fade-in | EN | same as 3x EN after 1.6s | same as 3x EN | -14.51 / -1.09 dBTP |
| dream-girl-theme-vocal-3x-jp-OWNER-ONLY | 3x (v2.1) | JP | -4.5 / -6.4 / -2.5 dB | +3.1 dB | -14.64 / -1.08 dBTP |

Pop target (measured from 3,054 hits): vocal ~0 dB vs the track overall,
~+4 dB in the 2–5 kHz presence band. 3x EN is the closest to that window.

## HOW EACH WAS BUILT
- **1x (v2):** LIEE/DiffSinger vocal + Avanna shape + v2 mix chain, loudnorm
  -14 LUFS / -1 dBTP. Full build in the v2 checkpoint
  (music/theme-song-v2-vocal/CHECKPOINT.md). The JP line in v2 rendered
  17–42 dB quieter per section than EN — that is why the 1x JP vocal is
  essentially missing in the choruses.
- **2x (v2.2):** vocal +4 dB (EN) / +10 dB (JP, after JP normalization),
  parallel compression blend 0.35, presence lift +1.5 dB @ 3 kHz, broadband
  sidechain duck on the beat (threshold 0.02, ratio 2, ~2 dB GR while
  singing), loudnorm -14 LUFS / -1 dBTP. Gentler lift than 3x.
- **3x (v2.1):** JP normalized first (per-section gains +17 to +42 dB),
  vocal +6 dB (EN) / +12 dB (JP), parallel compression blend 0.5, presence
  lift +2 dB @ 3 kHz, broadband sidechain duck (threshold 0.015, ratio 2,
  ~3–4 dB GR while singing), loudnorm -14 LUFS / -1 dBTP. Stronger lift.
- **3x EN FADEIN:** the 3x EN mix + a 1-bar (4 beats = 1.6s at 150 BPM)
  equal-power (quarter-sine) fade-in on the VOCAL BUS ONLY, from silence to
  full at beat 5. The beat is untouched. See FADEIN-RESEARCH.md — the
  owner's "count 1-2-3-4 then on 5 it hits 100%" is exactly the standard:
  phrase-matched fade, logarithmic/equal-power curve.
- Method for all: sidechain duck + presence carve + parallel compression,
  NOT just turning the vocal fader up. See RESEARCH.md for the full
  industry-standard research (sources cited).

## VERDICTS (owner)
## 3x ENGLISH — ORIGINAL vs FADE-IN (both kept, owner order 2026-11-13)
- **dream-girl-theme-vocal-3x-en-ORIGINAL** — the original 3x EN mix, vocal
  comes in with a real strong loud note right at the start (harsher entrance).
  This is the version the owner first heard and chose for the intro.
- **dream-girl-theme-vocal-3x-en-FADEIN** — the SAME 3x EN mix with a 1-bar
  (1.6s) equal-power fade-in on the vocal only, so it comes in smooth.
  This is the CURRENT intro version.
- The fade-in does NOT replace the original. Both stay, clearly labeled, so
  the owner can choose between the hard entrance and the smooth fade-in
  anytime. Same for the videos: dream-girl-intro-3x-en-ORIGINAL.mp4 vs
  dream-girl-intro-3x-en-FADEIN.mp4 (both 2391f).
- **3x ENGLISH FADE-IN is the current intro version.** The intro video uses
  it: dream-girl-intro-3x-en-FADEIN.mp4 (2391f).
- **3x JP — OWNER ONLY, use only when owner says.** Owner verdict
  (2026-11-13): too loud, sounds like "Japanese fight noises" /
  "expressions of a fight" rather than singing. Do NOT use as the default
  JP mix. The file is labeled OWNER-ONLY in its filename for this reason.
- **2x JP — measured flag:** the JP vocal's crest factor (peak − RMS) is
  ~21.4 dB in the chorus vs ~15 dB for EN — its consonant attacks stick out
  ~6 dB more. The 2x gain is 2 dB gentler than 3x, so the attacks are
  quieter in absolute terms, but the shouty character is unchanged (crest
  factor is the same at 2x and 3x — it is inherent to the JP DiffSinger
  rendering, not the gain). The owner said 2x JP "will probably be
  bearable" — that is his call by ear. If it still sounds like fight noises
  to him, it is the rendering, not the mix level.
- 1x JP is kept for the record only — the vocal is essentially missing in
  the choruses (a render-level defect, fixed in 2x/3x by normalization).

## VIDEOS (Release theme-song-v2-vocal; all 2391f / 99.625s, verified)
- dream-girl-intro-3x-en-FADEIN.mp4 — CURRENT INTRO (3x EN + fade-in)
- dream-girl-intro-3x-en-ORIGINAL.mp4 — 3x EN, no fade-in (original, harsher start)
- dream-girl-intro-v2.2-with-vocal.mp4 — 2x EN
- dream-girl-intro-v2.2-with-vocal-jp.mp4 — 2x JP
- dream-girl-intro-v2.1-with-vocal-jp-OWNER-ONLY.mp4 — 3x JP, OWNER ONLY
- (v2 videos dream-girl-intro-v2-with-vocal.mp4 / -jp.mp4 are the 1x versions,
  untouched.)

## FILES HERE
- RESEARCH.md — industry-standard vocal-up research (v2.1/v2.2 method).
- FADEIN-RESEARCH.md — industry-standard vocal fade-in research (3x EN).
- The v2 build (1x) is documented in music/theme-song-v2-vocal/CHECKPOINT.md.
- The v2.1/v2.2 build (2x/3x + fade-in) is documented in
  music/theme-song-v2-vocal/vocal-up-v21/CHECKPOINT.md.
