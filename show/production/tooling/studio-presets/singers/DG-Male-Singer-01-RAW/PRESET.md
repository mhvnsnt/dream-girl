# DG-Male-Singer-01-RAW — Dream Girl Male Singer 1 (dry voice, NO plugins, NO effects)
Status: READY — rendered and proven (see PROOF below). Owner order 2026-11-13 ~21:17 CT.

## Preset metadata — what this voice IS (by measured data, not by label)
- Voicebank: DiffSinger LIEE Immortal Idol MM 2.8 (JubiLIEE 2025). The bank's
  label is "female-presenting" — the label is NOT what this voice is. The
  data below is.
- Classification (MEASURED): TENOR — low tenor, baritone warmth at the bottom.
- EN (measured, YIN pitch tracking on the raw vocal stem): range F3–F#4
  (174–378 Hz); median C4 (268 Hz); tessitura A#3–E4 (236–325 Hz);
  41.5% below C4 / 58.4% C4–C5 / ~0% above C5; most-sung E4, C#4, C4, B3,
  A#3; median spectral centroid 2210 Hz.
- JP (measured): same tenor family; median D#4 on the loudest frames;
  darker tone (centroid ~1750 Hz vs EN 2210 Hz) — that is why JP sounds
  more masculine, not lower pitch.
- Composed melody (what was written): F3–F4, median C4.
- Full report: `~/workspace/_dg-vocal-range-20261113/VOCAL-RANGE.md`
  (also see the VOCAL RANGE section at the end of this file).
- Standing rule: a voice's gender/range is decided by MEASURED pitch data,
  never by the voicebank's label or the synthesizer's default. See the
  library README.

## What this is
The RAW voice of Dream Girl Male Singer 1: the vocal exactly as the synthesizer
rendered it — dry, no shaping, no EQ, no compression, no delay, no reverb, no
limiter. This is the voice BEFORE any engineering touches it. The MIXED preset
(`../DG-Male-Singer-01-MIXED/`) is the same voice WITH the full chain on it.
Keep the two side by side; never mix them up.

## Owner ruling (2026-11-13 ~21:19 CT — overrides the voicebank label)
The theme-song vocal IS Male Singer 1. The owner hears it as a male voice.
His ear rules — the voicebank's "female-presenting" label does not. Do NOT
swap this voice for another bank. The more-feminine voice comes LATER as
Female Singer 1 (a different voicebank, chosen when that time comes).

## The voicebank
- DiffSinger LIEE Immortal Idol MM 2.8 (JubiLIEE 2025) — neural singing
  voicebank, EN/JA/Tagalog/Spanish, 2+ hours of data, "slightly nasal,
  operatic, powerful" — chosen for the theme song as the closest free match
  to Avanna's clear/powerful character.
- Bank files (NOT in the repo — 640 MB): `mm_ac_2.8.liee.onnx` + dsdur /
  dspitch / dsvariance + dsvocoder (nsf_hifigan) + Phonemizers + 18 language
  dicts. Working copy on this machine:
  `~/workspace/_dreamgirl-theme-vocal-avanna-20261113/liee-bank/`.
  Source: JubiLIEE 2025 GitHub release, LIEE MM 2.8. (Exact release URL was
  not recorded in the v2 checkpoint — do not invent one. The local bank is
  the working copy.)
- Character: LIEE is the voice. Avanna (Zero-G Vocaloid 3, Irish singer
  "Rachel", optimum range D2–G4) is the STYLE REFERENCE the voice is shaped
  toward in the MIXED preset — she did NOT sing this. Never claim Avanna
  sang it. The official Avanna path (Vocaloid 5 Editor + Avanna V3,
  official Authorizer only) remains OPEN if the owner ever wants her
  actual voice.

## How it was rendered (reproduce it — see render.sh)
- Engine: lilypond-music-agents-skill `sing.py` (Python + onnxruntime 1.32.0
  CPU, drives the DiffSinger ONNX directly, no .NET build).
  Path in the v2 workdir:
  `lilypond-skill/lilypond-music/scripts/sing.py`.
- Driver: `render_sections.py` in this folder (copy of the v2 driver).
  The line is split into 13 sections (S01 hook … S13 outro, ≤7 bars each),
  rendered one at a time at 20 diffusion steps, then summed into the stem.
  Section renders are checkpointed and resumable (`--all` skips done ones).
- Score: `dream-girl-theme-v2-vocals.json` in this folder (copy of the v2
  score — 150 BPM, F minor, EN line 1 + JP line 2, note/lyric/syllable data
  for all 13 sections).
- Venv (v2 workdir `venv/`): numpy 2.5.4, mido 1.3.3, pyworld 0.3.5,
  onnxruntime 1.32.0, pyyaml 6.0.3.
- Pace (measured): ~1.3 min per second of audio at 20 steps on this VM.
  Full 97 s line ≈ 2 hours via 13 sections. Render one section at a time;
  never two renders at once (RAM).
- The JP line (line 2) renders the same way (`--line 2`): the JP raw vocal
  exists in the v2 workdir (`vocal-jp-liee-raw.wav`, 100.6 s). JP note: its
  crest factor is ~21.4 dB in the chorus vs ~15 dB for EN — consonant
  attacks punch ~6–7 dB harder. That is the rendering, not the mix level.

## PROOF (rendered, verified — a preset never rendered is a claim, not a preset)
- Full render: `vocal-en-liee-raw.wav` — 100.6 s, 8,872,964 B, mono,
  44.1 kHz, 16-bit, peak 0.642. Audio in every 10 s window. Stitched from
  all 13 sections (v2 lane, 2026-11-13).
- Test phrase: `test-phrase-raw.wav` (6.4 s, hook bars 0–4, "Dream girl,
  write it in pink") + `test-phrase-raw.mp3` (320k). The quick A/B check
  against the MIXED test phrase.
- Proven on: "dream girl (diary in pink)" v2 / v2.1 / v2.2 mixes
  (branch `music/theme-song-v2-vocal`). The v2 vocal guide this replaced
  was a formant synth lead — this is the real DiffSinger vocal.

## Use
- Start here for any new Dream Girl song: render the new line with this
  preset (render.sh), then shape + mix it with the MIXED preset.
- Never apply a second formant stage to this voice downstream — the MIXED
  preset's shaper is the ONE formant stage (owner's 20-DSP doc §C rule:
  double-formant = back to chipmunk).
- Branching: a new male singer (Singer 2 / 3) gets its OWN folder with its
  OWN voicebank + its OWN proof renders. Never overwrite this one.

## VOCAL RANGE — MEASURED (parent, 2026-11-13 ~21:21 CT)
Method: YIN pitch tracking on the raw vocal-only stems (numpy/scipy, no FX,
no mix). Full report:
`~/workspace/_dg-vocal-range-20261113/VOCAL-RANGE.md`.
- CLASSIFICATION: TENOR (low tenor, baritone warmth at the bottom).
  EN median C4, 58% of notes above C4, top F#4 — that is tenor, not
  baritone (baritone sits mostly below C4) and not any female fach (those
  sit an octave higher: soprano C4–C6, mezzo A3–A5, contralto F3–F5).
- Composed melody (what was written): F3–F4, median C4 (MIDI 60). Notes
  used: F3, G#3, A#3, C4, D#4, F4 — the F natural minor scale. The melody
  was written in male range from the start.
- EN vocal: robust range F3 (174 Hz) – F#4 (378 Hz). Median C4 (268 Hz),
  mean 277 Hz. Tessitura (middle 50%): A#3 (236 Hz) – E4 (325 Hz).
  Octave split: 41.5% below C4 | 58.4% C4–C5 | 0.1% above C5.
  Most-sung notes: E4, C#4, C4, B3, A#3. Median spectral centroid 2210 Hz.
  Tracker validated: measured range matches the composed F3–F4 almost
  exactly, so no octave error.
- JP vocal: same tenor family. Only ~6 s of 99 s is trackable (the known
  JP level problem — rendered 17–42 dB quiet). Median D#4 (318 Hz) on the
  loudest/clearest frames only, middle 50% C#4–F4, centroid ~1707–1748 Hz.
  Caveat: that median is chorus-biased (choruses sit higher); the true
  full-song median is probably closer to EN's C4. High-end max values
  (up to G5) are tracker artifacts on weak frames, not real notes.
- Why JP sounds MORE masculine: its tone is DARKER (centroid ~1750 Hz vs
  EN 2210 Hz) and its consonants are buried, so only vowel tone comes
  through — NOT because it sings lower. Same range family, darker tone.
- Use: write new Singer 1 lines inside F3–F#4 with the tessitura
  A#3–E4 as home. Notes outside that range need the owner's ear, not a
  guess.
