# DG-Male-Singer-01-MIXED — Dream Girl Male Singer 1 (full vocal chain ON)
Status: READY — rendered and proven (see PROOF below). Owner order 2026-11-13 ~21:17 CT.

## Preset metadata — what this voice IS (by measured data, not by label)
- Voicebank: DiffSinger LIEE Immortal Idol MM 2.8 (JubiLIEE 2025) — the SAME
  voice as `../DG-Male-Singer-01-RAW/`. The bank's label is
  "female-presenting" — the label is NOT what this voice is. The data below is.
- Classification (MEASURED): TENOR — low tenor, baritone warmth at the bottom.
  (Measured on the RAW stem; the chain does not change the range — shaping is
  formant ×1.2 with NO pitch shift — so the range holds through the mix.)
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
The SAME voice as `../DG-Male-Singer-01-RAW/` (LIEE MM 2.8, the theme-song
vocal — the owner hears it as male, his ear rules) WITH the full vocal chain
on it: Avanna shaping + the v2 mix chain + the v2.1 vocal-up stack. This is
the finished singer — the voice as it sounds on the record. The RAW preset
is the dry voice; this one is the voice, engineered.

## Chain (in order — exact settings, all verified on the theme song)
### Stage 1 — Avanna shaping (`avanna_shape_liee.py`, in this folder)
WORLD-vocoder shaping, adapted from the owner's `avanna_style_autotune_v7.py`
for a vocal ALREADY singing at the right pitch. ONE formant stage only.
- Pitch: NO shift (×1.0). The vocal is already on-pitch.
- Formant: ×1.2 gentle brightening toward Avanna's clear, bright, slightly
  nasal character. (v7 used ×1.5 on a low male voice; ×1.2 here keeps it
  from going chipmunk.)
- Autotune: snap to F NATURAL MINOR (the song's key), 11-frame (~55 ms)
  glide on log-F0 — Antares retune-speed equivalent, not a hard 0 ms snap.
- Breathiness: aperiodicity ×0.5 (crisper, more synthetic consonants —
  Avanna trait).
- Unvoiced gaps <200 ms interpolated (no silent dropouts inside phrases).
- Output: `vocal-en-liee-avanna.wav` (100.6 s, peak 0.607).
- RULE (owner's 20-DSP doc §C): never add a second formant stage downstream
  of this one. Double-formant = back to chipmunk.

### Stage 2 — Mix chain (`mix_vocal_v2.sh`, in this folder)
ffmpeg chain adapted from the owner's vocal-mix v19, retuned for a vocal
already Avanna-shaped. What v19 did for a raw voice that is REMOVED here:
rubberband autotune, pitch ×2.8 / formants ×1.4 (already done upstream).
What is KEPT (the mix / engineer work):
- HP 150 Hz; mud cut 300 Hz −3 dB; EQ +3 dB @ 3 kHz, +2 @ 5 kHz,
  +2 @ 8 kHz, +3 @ 12 kHz; de-esser 6.5 kHz −2 dB.
- Compressor −18 dB threshold, 3:1, attack 10 ms, release 100 ms.
- Chorus; dotted-eighth delay 300 ms @ 150 BPM, 18% wet send;
  aecho space 60|120 ms; Haas widening (side gain 0.9).
- Limiter 0.89.
- Output: `vocal-en-mixed.wav` (100.78 s stereo, 17,778,018 B).

### Stage 3 — Vocal-up (3x, the current intro level) (`mix_v21_en.txt`, in this folder)
The industry-standard vocal-forward stack — NOT just turning the fader up
(research: `RESEARCH.md` in the vocal-up workdir; 7 sources + the owner's
20-DSP doc §D sidechain ducking EQ). Applied on the vocal bus inside the
full mix:
- Vocal gain +6 dB (2.0× amplitude — NOT 3×).
- Parallel compression 4:1, threshold 0.01, attack 5 ms, release 100 ms,
  makeup ×2, blended 0.5 under dry.
- Presence lift +2 dB @ 3 kHz (wide).
- Instrumental broadband sidechain duck keyed by the vocal bus: threshold
  0.015, ratio 2, attack 5 ms, release 150 ms, RMS detection — ~2–3 dB gain
  reduction while singing, full in the gaps. (Band-split ducking was measured
  and REJECTED: ffmpeg cannot pass the 2–5 kHz split transparently —
  reconstruction diff RMS −30.2 dB — it would color the locked instrumental.)
- Final loudnorm dual-pass −14 LUFS / −1 dBTP (house spine, locked).
- The 2x variant (`mix_v22_en.txt`, in `../../engineering/DG-Vocal-Up-2x/`):
  gain +4 dB, parallel comp blended 0.35, presence +1.5 dB @ 3 kHz, duck
  threshold 0.02 — sits between v2 and 3x as designed.

## PROOF (rendered, verified)
- Full shaped vocal: `vocal-en-liee-avanna.wav` equivalent in the v2 workdir
  (100.6 s, peak 0.607).
- Full mixed vocal: `vocal-en-mixed.wav` in this folder — 100.78 s stereo,
  17,778,018 B.
- Test phrase: `test-phrase-mixed.wav` (6.4 s, hook bars 0–4) +
  `test-phrase-mixed.mp3` (320k). A/B it against the RAW test phrase —
  same voice, same line, engineered.
- Full-mix proof: `dream-girl-theme-v2.1-vocal.mp3` / `.wav` (3x EN mix,
  branch `music/theme-song-v2-vocal`, release `theme-song-v2-vocal`).
  Gate (measured, v2.1): EN vocal −0.9 dB hook / −4.2 dB choruses vs the
  ducked beat (v2 was −14.7 / −16.1 dB) — +12 to +14 dB. Presence band
  +3.5 dB (pop target +4 dB). −14.50 LUFS / −1.09 dBTP. No clipping.
- JP note: the JP mixed vocal exists (`vocal-jp-mixed.wav`, v2 workdir).
  3x JP is OWNER-ONLY — the owner hears it as "Japanese fight noises";
  measured crest factor ~21.4 dB vs EN ~15 dB (consonant attacks punch
  ~6–7 dB harder). That is the rendering, not the mix level.

## Use
- This is the finished Singer 1 sound. New songs: render RAW, run this
  chain, done — do not re-invent the chain per song.
- The chain's home for engineering reference is
  `show/production/tooling/music-wave/VOCAL-CHAIN-DIGITAL-FAIRY-YAMEII-DEKO-20DSP.md`
  (§D Deko dual bus, §F YAMEII BUS routing). The free-stack mapping there
  (§G) is what this ffmpeg chain stands in for.
- Branching: Singer 2 / 3 get their OWN RAW + MIXED folders with their OWN
  voicebank + proof renders. Never overwrite this one.

## VOCAL RANGE — MEASURED (parent, 2026-11-13 ~21:21 CT)
Method: YIN pitch tracking on the raw vocal-only stems (numpy/scipy, no FX,
no mix). Full report:
`~/workspace/_dg-vocal-range-20261113/VOCAL-RANGE.md`.
- CLASSIFICATION: TENOR (low tenor, baritone warmth at the bottom).
  EN median C4, 58% of notes above C4, top F#4 — that is tenor, not
  baritone (baritone sits mostly below C4) and not any female fach (those
  sit an octave higher).
- Composed melody (what was written): F3–F4, median C4 (MIDI 60). Notes
  used: F3, G#3, A#3, C4, D#4, F4 — the F natural minor scale.
- EN vocal: robust range F3 (174 Hz) – F#4 (378 Hz). Median C4 (268 Hz),
  mean 277 Hz. Tessitura (middle 50%): A#3 (236 Hz) – E4 (325 Hz).
  Octave split: 41.5% below C4 | 58.4% C4–C5 | 0.1% above C5.
  Most-sung notes: E4, C#4, C4, B3, A#3. Median spectral centroid 2210 Hz.
- JP vocal: same tenor family. Only ~6 s trackable (JP level problem).
  Median D#4 (318 Hz) on the loudest frames only, middle 50% C#4–F4,
  centroid ~1707–1748 Hz. True full-song median probably closer to EN's
  C4 (chorus bias). High-end max values (up to G5) are tracker artifacts.
- Why JP sounds MORE masculine: darker tone (centroid ~1750 Hz vs EN
  2210 Hz) + buried consonants (only vowel tone comes through) — NOT
  lower pitch. Same range family, darker tone.
- Use: write new Singer 1 lines inside F3–F#4 with the tessitura
  A#3–E4 as home. The shaping (formant ×1.2, F-minor snap) and mix chain
  above were tuned for THIS range — a singer in a different range needs
  its own numbers.
