# DG-Male-Singer-02-RAW — Dream Girl Male Singer 2 (dry voice, NO plugins, NO effects)
Status: READY — rendered and proven (see PROOF below). Owner order 2026-11-14 ~22:19 CT (the gecs song).

## Preset metadata — what this voice IS (by measured data, not by label)
- Voicebank: DiffSinger CANARY v106 (spicytigermeat, JAE-03, male baritone,
  sharp voice). The bank's label is "male baritone" — the data below is what
  this voice actually does at the song's topline.
- Classification (MEASURED): HIGH MALE, almost female pitch — the Laura Les
  sound the owner asked for. Full-song median C5 (528–535 Hz); robust range
  A4–E5 (435–653 Hz); tessitura C5–D5 (510–584 Hz); 0% below C4, ~40%
  C4–C5, ~60% above C5; most-sung C5, D5, A#4; median spectral centroid
  ~1.9 kHz (EN 1933 Hz, JP 1848 Hz).
- Why it reads MALE at female pitch: the centroid is far darker than a
  soprano bank at the same pitch (LIEE shaped high: centroid 2425–2981 Hz;
  CANARY: 1848–1933 Hz). Same high pitch, male formants. That is the
  "high male, almost female pitch" the owner ordered.
- EN (measured, YIN pitch tracking on the shaped vocal stem, same method as
  Singer 1): median C5 (528.1 Hz), mean 537.9 Hz, robust range A4–E5,
  middle 50% C5–D5, most-sung C5 (3103 frames), D5 (2186), A#4 (1164).
  Voiced time 101.5 s.
- JP (measured, same method): median C5 (534.5 Hz), mean 539.7 Hz, robust
  range A4–E5, middle 50% C5–D5, most-sung C5 (3009), D5 (2411), A#4
  (1149). Voiced time 102.4 s. JP is NOT quieter than EN here — the romaji
  fix (see below) gave it full level.
- Composed melody (what was written): A4–D5 (69–74), 170 BPM, C# minor.
  The melody was written high from the start; CANARY sings it natively
  (no pitch shift needed).
- Standing rule: a voice's gender/range is decided by MEASURED pitch data,
  never by the voicebank's label or the synthesizer's default.

## What this is
The RAW voice of Dream Girl Male Singer 2: the vocal exactly as the
synthesizer rendered it — dry, no shaping, no EQ, no compression, no delay,
no reverb, no limiter. This is the voice BEFORE any engineering touches it.
The MIXED preset (`../DG-Male-Singer-02-MIXED/`) is the same voice WITH the
full chain on it. Keep the two side by side; never mix them up.

## The voicebank
- DiffSinger CANARY v106 (spicytigermeat/canary_diffsinger, GitHub release
  v106, Reflow backend). 3 voice modes: arc / spark / voltage (sings as
  canary_arc). EN dict 10,973 entries. Acoustic model 327,741,679 B.
- Bank files (NOT in the repo — 559 MB): `banks/canary/` in the gecs song
  workdir (`~/workspace/_dreamgirl-gecs-song-20261114/banks/canary/`).
  Re-downloadable from the official release:
  https://github.com/spicytigermeat/canary_diffsinger/releases/download/v106/CANARY_DS_v106_PACK.zip
- LICENSE FLAG: CANARY is CC BY-NC-ND 4.0 + Commons Clause — free for
  non-commercial/personal use; commercial use needs a paid license. Flag the
  owner before any commercial release. (TIGER, the other male candidate,
  was tested and NOT picked; its bank was removed from disk to clear the
  quota wall. Re-downloadable from its official release if ever needed.)
- Voice pick (measured, 2026-11-15): LIEE rendered high measures as a
  SOPRANO (median D5, centroid 2981 Hz raw) — too female. TIGER measures
  mid-male but brighter than CANARY (centroid 2286 Hz). CANARY is the
  DARKEST (most male) timbre at the same high pitch (centroid 2124 Hz raw
  / 1898 Hz snap-only on the S04 test). Picked on measurement, owner is
  the final ear.

## How it was rendered (reproduce it)
- Engine: lilypond-music-agents-skill `sing.py` (Python + onnxruntime,
  drives the DiffSinger ONNX directly). Path in the Avanna workdir:
  `lilypond-skill/lilypond-music/scripts/sing.py`. Venv:
  `~/workspace/_dreamgirl-theme-vocal-avanna-20261113/venv/` (numpy, mido,
  pyworld, onnxruntime, pyyaml). HELD — do not clear the Avanna workdir
  while song lanes are using it.
- Driver: `render_sections.py` in the gecs song workdir (11 sections,
  S01 intro … S11 outro, ≤8 bars each, 20 diffusion steps, resumable
  `--all` skips done ones; `--stitch` sums the bar-0-aligned section wavs).
- Scores: `dream-girl-gecs-vocals.json` (EN line 1 + JP line 2, 498 notes
  each, A4–D5) and `dream-girl-gecs-vocals-jp-romaji.json` (JP line 2 with
  per-note romaji words — REQUIRED, see below).
- THE JP ROMAJI FIX (proven 2026-11-15): the pipeline's `phonemes.py`
  strips every non-ASCII letter, so kana words become "" and the bank
  sings a silence placeholder — JP rendered ~30x too quiet (RMS 0.002–0.006).
  Fix is data-level: JP line-2 words converted to romaji, one romaji chunk
  PER NOTE (the JSON carries no syllabic marks, so every note is its own
  word). Converter + verifier: `build_jp_romaji.py` (pykakasi + the lyrics
  draft's romaji as ground truth; 63/63 words verified exact). After the
  fix: all 11 JP sections RMS 0.08–0.20, peaks 0.41–0.94, zero placeholder
  warnings. The same fix was applied to the dark feminine song's JP.
- Shaping (MIXED preset): `shape_singer2.py`, snap-only — pitch x1.0,
  formant x1.0, breath x0.5, C# minor autotune snap (55 ms glide). NO pitch
  shift: CANARY sings the topline natively.
- Pace (measured): JP `--all` (10 sections) took ~10 min on this VM.
  Render one section at a time; never two renders at once (RAM).

## PROOF (rendered, verified)
- Full renders: `vocal-en-canary-raw.wav` (11,045,796 B, 125.24 s) and
  `vocal-jp-canary-raw.wav` (11,045,796 B, 125.24 s), mono, 44.1 kHz,
  16-bit. Every section verified in its bar window (EN RMS 0.08–0.20;
  JP RMS 0.08–0.20, zero placeholder warnings).
- Shaped: `vocal-en-canary-shaped.wav` + `vocal-jp-canary-shaped.wav`
  (11,046,212 B each, snap-only).
- Proven on: "dream girl (pink ink)" EN + JP mixes (branch
  `music/dream-girl-gecs-song`). The EN line has a KNOWN DEFECT (see below)
  — the JP line is clean.

## KNOWN DEFECT — EN line repeats multi-syllable words (NOT fixed here)
- The EN vocals JSON carries NO syllabic marks, so `phonemize()` treats
  every note as its own word and `lookup()` sings the FULL hyphenated word
  on every note: "diary" 3x in a row (x4 spots), "diary's" 3x (x3),
  "everybody" 4x (x2), "Tammy's" 2x (x4), "pages" 2x (x4) — 72 spots,
  163 notes total. Proven from the pipeline code + the JSON (same code path
  as the JP placeholder bug). The EN mix ships with this defect FLAGGED;
  the owner decides whether to order the fix (same per-syllable-word
  method as the JP romaji fix — a JSON fix + re-render, no new research).
  Do NOT re-render EN without the owner's call.

## Use
- Start here for any new Dream Girl song needing a high male voice: render
  the new line with this preset, then shape + mix it with the MIXED preset.
- Never apply a second formant stage to this voice downstream — the MIXED
  preset's shaper is the ONE formant stage (owner's 20-DSP doc rule).
- A new singer gets its OWN folder with its OWN voicebank + its OWN proof
  renders. Never overwrite this one.
