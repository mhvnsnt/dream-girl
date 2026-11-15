# DG-Female-Singer-01-RAW — Dream Girl Female Singer 1 (dry voice, NO plugins, NO effects)
Status: READY — rendered and proven (see PROOF below). Owner order 2026-11-13 ~21:17 CT.
Voice picked 2026-11-15 ~10:12 UTC by measurement. Fills the OPEN slot
(this file was the OPEN placeholder).

## Preset metadata — what this voice IS (by measured data, not by label)
- Voicebank: DiffSinger **Hoshino Hanami -LoveSong- AI For DiffSinger
  [Beta2]** (lottev1991) — a DIFFERENT bank from Male Singer 1 (LIEE).
  EN-primary, custom titaniagan vocoder, 3 speakers
  (Root/Fragrance/Nectar). Source:
  https://github.com/lottev1991/LotteV-Voicebank-Update-Repo/releases/download/v0.0.2b/Hoshino.Hanami.-LoveSong-.AI.For.DiffSinger.Beta2.zip
  (public repo, no auth needed). Zip 535,986,796 B.
- Classification (MEASURED): SOPRANO — feminine range, darker timbre
  than LIEE. (Measured on the RAW stem; the chain does not change the
  range — shaping is formant x1.2 with NO pitch shift — so the range
  holds through the mix.)
- EN (measured, YIN pitch tracking on the S05 chorus raw vocal stem,
  51-64 s sung window): median f0 498.3 Hz = B4; mean 513.5 Hz; robust
  range G#4 (406.5 Hz) – E5 (673.3 Hz); middle 50% A4–D5; octave split
  0% below C4 / 63.1% C4-C5 / 36.9% above C5; most-sung G#4, B4, A#4,
  D5, E5; median spectral centroid 2298 Hz; voiced 9.8 s (840 frames);
  sung RMS 0.0901; loudest 3 s 0.0995 @51.5 s; peak 0.498;
  overall RMS 0.0400.
- JP (measured, full JP raw stem): overall RMS 0.0834, peak 0.673,
  chorus 51.2-76.8 s RMS 0.1037 — same soprano family, same ballpark
  as EN. The JP line is rendered from the romaji score (see the romaji
  fix note below) — English-accented Japanese, audible, Hanami voice.
- Composed melody (what was written): C4 (60) – Eb5 (75), 443 notes,
  chorus topline Ab4–Eb5.
- Standing rule: a voice's gender/range is decided by MEASURED pitch
  data, never by the voicebank's label or the synthesizer's default.
  See the library README.

## What this is
The RAW voice of Dream Girl Female Singer 1: the vocal exactly as the
synthesizer rendered it — dry, no shaping, no EQ, no compression, no
delay, no reverb, no limiter. This is the voice BEFORE any engineering
touches it. The MIXED preset (`../DG-Female-Singer-01-MIXED/`) is the
same voice WITH the full chain on it. Keep the two side by side; never
mix them up.

## The voicebank
- DiffSinger Hoshino Hanami -LoveSong- AI For DiffSinger [Beta2] —
  neural singing voicebank, EN/JA, 3 speakers, custom titaniagan
  vocoder. Chosen for the dark feminine song as the soprano feminine
  voice with the DARKEST timbre of the candidates (centroid 2298 Hz
  raw vs LIEE 3023 Hz) — the dark feminine song needs a dark voice.
- `banks/hanami/Hoshino Hanami -LoveSong- AI For DiffSinger [Beta2]/`
  — 64 files, 553M. acoustic.onnx 327,695,599 B, dur.onnx
  14,341,673 B, pitch.onnx 74,861,784 B, titaniagan.onnx 56,772,414 B.
  dsconfig: diffsinger, 44.1 kHz, 128 mel bins, slaney. EN dict 926
  entries, JA 1285, phonemes.txt 71 phonemes.
- `--inspect` CLEAN (all models load). Renders in the same lilypond
  `sing.py` pipeline as Male Singer 1 (same engine, same 20-step
  render, same section driver) so both singers live in one studio.
- **License: NOT yet recorded — check before any commercial release.**

## Rejected candidate (recorded so it is not re-tried)
- **Miyo v110** — literal-mode render is broken-quiet (sung RMS
  0.0028, 36x quieter than LIEE, non-periodic; +31 dB gain does NOT
  fix it). Do NOT pick Miyo on that evidence. Full note in the dark
  feminine song's `BANKS.md` (branch `music/dream-girl-dark-feminine`).

## The JP romaji fix (this singer's JP line depends on it)
- The shared pipeline has NO working kana path: `phonemes.py`
  `lookup()` strips every non-ASCII letter, so a kana word becomes ""
  and returns None before any dictionary/G2P is tried. `phonemize()`
  then assigns a placeholder — the bank's first symbol. For Hanami
  that is near-silence (first JP render: S05 sung RMS 0.0002).
- FIX (data-level, this song's JSON only — NEVER modify the shared
  pipeline): `build_jp_romaji.py` converts JP line-2 syllables/words
  to per-note romaji (pykakasi + draft-romaji ground truth). Verified
  52/52 word-groups, 0 mismatches. The working JP score is
  `dream-girl-dark-feminine-vocals-jp-romaji.json`. Re-render proof:
  JP S02 sung RMS 0.0691 / peak 0.288 (EN S02: 0.0609 / 0.307),
  0 placeholder warnings in any JP section log.
- `render_sections.py` takes `--vocals <json>` (use the romaji JSON
  for line 2). The broken kana-render wavs are kept as evidence in
  the song workdir's `sections/jp-broken/` (local only, not staged).

## PROOF
- `test-phrase-raw.wav` + `.mp3` — the intro tag ("dream girl",
  bars 6-8, 9.6-14.4 s), cut from the raw EN stem. The hook, dry.
- `vocal-en-hoshino-raw.wav` (15,981,882 B, 181.2 s) — full EN raw
  vocal, stitched from 14 sections (steps=20, Hanami).
- `vocal-jp-hoshino-raw.wav` (15,981,882 B, 181.2 s) — full JP raw
  vocal (romaji score), stitched from 14 sections.
- Render driver: `render_sections.py` (in this folder; `--line 1|2`,
  `--vocals <json>`, `--stitch`). Vocals scores:
  `dream-girl-dark-feminine-vocals.json` +
  `dream-girl-dark-feminine-vocals-jp-romaji.json` (in the song folder,
  branch `music/dream-girl-dark-feminine`).
- Song: "dream girl (not enough)" — dark feminine song, 150 BPM,
  Ab major, 112 bars. Full song + mix report on branch
  `music/dream-girl-dark-feminine`.
