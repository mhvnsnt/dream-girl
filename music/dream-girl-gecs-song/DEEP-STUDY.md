# DEEP STUDY — 100 gecs "hand crushed by a mallet" (v2 redo, measured from the audio)
Date: 2026-11-15. Source: the owner's reference link, pulled as audio
(https://music.youtube.com/watch?v=sdvNT8Kkc_M, yt-dlp format 251 Opus,
2.21 MiB, saved as `ref/hand-crushed-by-a-mallet-ref.webm`; clean 44.1 kHz WAV
re-conversion pending a quota-wall opening — the webm is intact and every
number below was measured from it via ffmpeg pipe, no disk writes).
Method: system python3 + numpy + scipy (`analyze_ref.py`, `compare_v2.py` —
re-created in workdir after the 2026-11-15 ~16:57 UTC restart wiped /dev/shm).
F0 by autocorrelation, two independent passes (full-mix + mid-channel
bandpassed 250–3500 Hz) agree. v1's study (STUDY.md) was metadata-only (web
sources, estimated timings) — that is the guesswork the owner heard. Every
number below is measured.

## 1. IDENTITY — confirmed by measurement
- Duration 126.62 s (2:06.6). Peak +0.94 dBFS (the master CLIPS — clipping as
  texture, per the album review). RMS -10.41 dBFS, crest 11.35 dB.
- Loudness (ffmpeg loudnorm): **-8.60 LUFS, true peak +1.56 dBTP, LRA 5.30**.
  v1 beat: -13.92 LUFS / -0.72 dBTP / LRA 7.00. v1 EN mix: -9.84 / +0.09 / 7.60.
  The reference is 5.3 dB louder than our beat, 1.2 dB louder than our mix,
  with a tighter dynamic range (LRA 5.3 vs 7.6).
- Tempo (onset autocorrelation): **85.0 half-time / 170 double-time** — top
  candidates 84.5/85.0 (0.4775), then 168.5–170.5 (0.4674). v1's 170 BPM is right.
- Key: C# minor. Vocal pitch classes: G# (1001 frames), E (702), F# (379),
  D# (375) — C# minor chord tones. (Chroma top is A 0.349 — the 808's A1 pedal
  + the A chord, not the key.)
- Stereo width (side/mid): 0.305 — moderately wide.

## 2. STRUCTURE — measured (v1 study's estimated timings were WRONG)
Bar = 1.4118 s at 170 BPM. Novelty boundaries (RMS change): after bar 7
(11.3 s, 0.93 — biggest), after bar 68 (97.4 s, 1.08), after bar 79 (112.9 s,
1.00). Measured section map (bars, 0-indexed):
- intro 0–7 (8 bars, 0–11.3 s): guitar riff, no vocal yet (voiced 5–7%).
- verse 1 bars 8–23 (16 bars, 11.3–33.9 s): Dylan, low deadpan.
- thin pre bars 24–31 (8 bars, 33.9–45.2 s): low end nearly DROPS OUT.
- build bars 32–39 (8 bars, 45.2–56.5 s): low end comes back.
- chorus bars 40–59 (20 bars, 56.5–84.7 s): the loudest part — bass stabs.
- post bars 60–63 (4 bars, 84.7–90.4 s): low end drops again.
- verse 2 bars 64–71 (8 bars, 90.4–101.6 s): Laura Les, low end HOT again.
- breakdown bars 72–79 (8 bars, 101.6–112.9 s): sub flat ~-28, moderate.
- final chorus bars 80–87 (8 bars, 112.9–124.2 s): starts thin (2 bars),
  then slams. Outro bar 88: hard stop, sub -67.7.
v1's study put the chorus at 0:40–1:02 — the real chorus (loudest low end) is
0:56–1:25. The v1 song kept the same 88-bar lyric structure, so v2 applies the
reference's DYNAMIC SHAPE to OUR section map (see §6), not its bar numbers.

## 3. BASS — the biggest v1 miss, quantified (sub band 20–60 Hz, dBFS)
| section | ref sub | v1 beat sub | v1 delta |
|---|---|---|---|
| intro | -38.7 | -19.4 | v1 +19 dB too loud |
| verse 1 | -38.9 | -19.5 | v1 +19 dB too loud |
| thin pre | -53.6 | -20.9 | v1 +33 dB too loud |
| build | -23.5 | -20.9 | ~right |
| chorus | **-9.6** | -21.5 | v1 **-12 dB too quiet** |
| post | -35.5 | -20.9 | v1 +15 dB too loud |
| verse 2 | **-10.2** | -21.1 | v1 **-11 dB too quiet** |
| breakdown | -29.1 | -23.4 | v1 +6 dB too loud |
| final chorus | **-10.2** | -25.5 | v1 **-15 dB too quiet** |
The reference's sub swings **44 dB** across sections (-53.6 to -9.6). v1's sub
swings **6 dB** (-19.4 to -25.5) — FLAT. v1's 808 drones at the same level in
every section; the reference's 808 is OUT in the verse and SLAMS in the chorus.
Bass band (60–250 Hz): ref verse -24.8 / chorus -12.8 / verse2 -13.0; v1 beat
verse -17.0 / chorus -19.4 / verse2 -16.2 — v1 bass is 8 dB too loud in the
verse and 7 dB too quiet in the chorus. Same flat-vs-pumping pattern.
- 808 ROOT: chorus 808s sit at **~46–59 Hz (A1–B1)**, NOT on the C# chord root.
  The 808 is a low sine pedal around 55 Hz (A1). Verse low end roots are
  88–183 Hz — a bass guitar / low synth, NOT a sub 808. Harmonic ratio 2f/f
  ~0.1–0.6 in chorus bars: moderate saturation (distorted, not a pure sine).
- v1's 808 roots track the chord roots (46–82 Hz) — the tuning overlaps the
  reference's chorus range, so tuning is NOT the problem. Level dynamics are.

## 4. ORCHESTRATION — other bands (dBFS, verse / chorus)
| band | ref verse | ref chorus | v1 beat verse | v1 beat chorus |
|---|---|---|---|---|
| lowmid 250–500 | -21.1 | -21.9 | -27.3 | -29.4 |
| mid 500–2000 | -15.1 | -19.3 | -30.8 | -33.5 |
| presence 2–6 kHz | -23.9 | -26.3 | -34.4 | -36.9 |
| air 6–20 kHz | -29.4 | -27.4 | -26.8 | -29.6 |
- Lowmid: v1 is 6–8 dB thin (guitar body / bass harmonics missing).
- Presence: v1's beat is ~11 dB duller than the reference (chiptune arp too
  quiet/dark — the reference's arp is bright and forward). In the v1 EN mix
  the vocal fills the presence (-24.2 verse) — the INSTRUMENTS should carry it.
- Mid: the reference's mid is loud (-15 to -19) because the vocal + guitar
  live there. v1's beat alone is mid-scooped (-31 to -34) — expected for a
  beat, but the guitar needs to be more present.
- Spectral centroid: intro 1087 Hz (dark riff) → verse 3670 → pre-chorus
  6590 (brightest — hats/arp forward when the low end drops) → chorus 6152 →
  verse2 3320 → breakdown 3370 → finchorus 3585. The pre-chorus is the
  BRIGHTEST section because the bass is gone, not because anything was added.

## 5. VOCALS — the chipmunk, measured (two methods agree)
Mid-channel, bandpassed 250–3500 Hz (vocal is centered; arp/guitar are
Haas-widened):
- **Reference vocal overall: median MIDI 64.1 (E4, ~330 Hz), p5–p95 D#3–C#5.**
  Per section: verse1 E4 (63.6), thin_pre F#4 (65.8), build F#4 (65.6),
  chorus F4 (65.4), post D#4 (63.5), verse2 F4 (65.4), breakdown F#4 (65.6),
  finchorus F#4 (65.9). The vocal center is **E4–F#4 (MIDI 64–66)** for the
  WHOLE song; peaks reach C#5 (73.5). The "high voice" (Laura Les) is the
  contrast that arrives late — it is NOT where the song lives.
- **v1 EN mix vocal (same method): median MIDI 71.0 (B4, ~494 Hz), p5–p95
  54.0–73.9.** Per section: verse1 B4 (71.0), chorus B4 (71.0), verse2 C#5
  (73.0), thin_pre C#5 (73.0). v1 sings **a perfect fifth (7 semitones)
  HIGHER than the reference, for the entire song.** That is the chipmunk.
- Full-mix F0 (unfiltered) agrees: ref median F4 (65.2), v1 would be C5 (72).
- Formant proxy (LPC on full mix, approximate): ref F1 808 Hz / F2 3663 Hz.
  v1 CANARY centroid ~1.9 kHz (darker than a soprano at the same pitch — the
  male formants are there; the problem is the PITCH, not the timbre).
- Delivery: one syllable per note, fast (0.5 beats/note), clipped, flat,
  autotune-snapped — v1's rhythm/lyrics already match this. The defect is
  pitch + legibility, not cadence.

## 6. v2 DESIGN DECISIONS (from the measurements above)
1. **Topline transposed DOWN 6 semitones.** v1 A4–D5 (69–74), median 71 (B4)
   → v2 F4–A#4 (63–68), median ~65 (F4). Same contour, same rhythm, same
   syllable slots — only the pitch changes. Matches the reference's measured
   center (64.1 overall, 65.4 chorus) and sits just above the theme song's
   tenor (~C4), not an octave above it. Peaks to A#4 (70), never chipmunk.
2. **Beat low-end dynamics rebuilt to the reference's shape** (sub targets):
   intro -39 / verse1 -39 (808 OUT, bass-guitar plucks at 90–140 Hz instead) /
   verse1 last 4 bars thin to -54 + riser / chorus -10 SLAM / verse2 -10 HOT
   (reference verse 2 keeps the 808 in) / bridge -29 / drop -29 (arp-only) /
   final chorus -10 (first 2 bars thin, then slam) / outro drops, hard stop.
   Chorus 808 root ~55 Hz (A1 pedal), moderate saturation (2f/f ~0.3).
3. **Beat presence +10 dB** (brighter, louder chiptune arp); **lowmid +6–8 dB**
   (fatter guitar/bass harmonics). Bass band: verse -25, chorus -13.
4. **EN syllabic marks** — the proven fix (phonemes.py groups syllables into
   words via `syllabic`: begin/middle/end/single; v1 JSON has NO `syllabic`
   field so every note sang the whole word — 72 spots / 163 notes). Derive
   from the existing `hyphen` flags. JP keeps the romaji per-note-word fix.
5. **Shaping stays snap-only** (pitch 1.0, formant 1.0, breath 0.5, C# minor
   snap) — the topline is now in range, so no shift is needed. One formant
   stage only, as before.
6. **Master target: -8.5 LUFS / -0.5 dBTP** (reference is -8.60 / +1.56 —
   it clips; v2 stays just under 0). v1's -9 LUFS target was close but the
   beat underneath was 5 dB too quiet.
7. Lyrics UNCHANGED (v1 draft). Theme v1 LOCKED, untouched. v1 finals stay
   on file as superseded. Branch music/dream-girl-gecs-song, NO MERGE.
