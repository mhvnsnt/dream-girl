# Male DiffSinger Banks — Dream Girl "gecs" song (Male Singer 2 raw material)

Workdir: `~/workspace/_dreamgirl-gecs-song-20261114/` — banks live in `banks/`.
Purpose: raw material for option (a) — a MALE bank shifted UP with the owner's WORLD
pitch+formant transform, to be judged by ear against option (b) LIEE shaped higher.
Proven pipeline: lilypond `sing.py` (Python + onnxruntime) driving DiffSinger ONNX banks.
Venv: `~/workspace/_dreamgirl-theme-vocal-avanna-20261113/venv`
sing.py: `~/workspace/_dreamgirl-theme-vocal-avanna-20261113/lilypond-skill/lilypond-music/scripts/sing.py`

## License note (both banks)
TIGER and CANARY DiffSinger models are **CC BY-NC-ND 4.0 + Commons Clause** —
free for non-commercial/personal use; a paid license is required for commercial/profit
use (TIGER commercial license: $35 on tigermeat's Ko-fi); redistribution and derivatives
are not permitted. **Flag for the owner before any commercial release of a song using
either voice.** Neither bank is a copy of a commercial Vocaloid bank.

## 1. CANARY — VERIFIED ✔
- **Name/version:** Canary DS v106 (`character.yaml`: name "Canary DS v106", author
  tigermeat, voice provider MinaMoonrise, DiffSinger dev tigermeat, character design
  assistance Crusher, illustration Angela M Chong).
- **Character:** JAE-03, male, baritone vocal with a sharp voice (JAE VOCAL PROJECT).
  Voice provider Mina Moonrise. Character page: http://jaevocalproject.weebly.com/canary.html
- **Voice modes (3 subbanks):** 01 Arc, 02 Spark, 03 Voltage.
- **Languages:** English (primary, arpabet phonemes; EN dict 10,973 entries), Japanese,
  Spanish, Mandarin Chinese, French, Italian, Portuguese, Korean XLS (v106: retrained
  with the "Reflow" backend, added Korean XLS support).
- **Documented pitch range:** none published in the bank docs / README. Described only
  as a baritone vocal. (Measured range to be determined by a test render, as was done
  for Singer 1.)
- **Download URL (official GitHub release):**
  https://github.com/spicytigermeat/canary_diffsinger/releases/download/v106/CANARY_DS_v106_PACK.zip
  (repo: https://github.com/spicytigermeat/canary_diffsinger)
- **Pack size:** 545,141,676 bytes (520 MiB) — matches the lilypond pipeline-notes figure.
  Zip integrity test: clean, no errors.
- **Bank on disk:** `banks/canary/` — 559 MB, 51 files.
  - `dsconfig.yaml` (use_continuous_acceleration: true, use_variable_depth: true,
    max_depth 0.6, hidden_size 256, 128 mel bins, speakers arc/spark/voltage)
  - `dsacoustic/acoustic.onnx` — 327,741,679 bytes (exact match to zip listing)
  - `dsdur/` (dur.onnx 14.3 MB + linguistic.onnx 51.5 MB, dicts incl. dsdict-en.yaml)
  - `dspitch/` (pitch.onnx 74.9 MB + linguistic.onnx 51.5 MB)
  - `dsvocoder/tgm_hifigan_v105.onnx` — 56,772,318 bytes (bundled vocoder, vocoder.yaml)
  - No `dsvariance` model in this bank.
- **Pack extras saved:** `banks/canary-plugins/` — OpenUTAU Plugins
  (`diffs_en_tgm_alpha.dll`, `MillefeuillePhonemizer.dll`, credit file) + readme.txt.
  The 520 MB pack zip itself was deleted after extraction to free disk (re-downloadable
  from the official release URL above).
- **Inspect result — LOADS ✔** (`sing.py --inspect --voice banks/canary`, exit 0):
  all models load and declare ONNX interfaces — acoustic (tokens/durations/f0/gender/
  velocity/spk_embed/depth/steps → mel 128), dsdur, dspitch, vocoder (mel+f0 → waveform).
  EN dict 10,973 entries / 114 symbols; phonemes.txt 116 phonemes; 3 speaker embeds
  (256 floats each).
- **Status:** downloaded, extracted, verified, inspect-clean. Ready for test renders.

## 2. TIGER — VERIFIED ✔
- **Name/version:** TIGER DS v106 (`character.yaml`: name "TIGER DS v106", author
  tigermeat, voice tigermeat, web https://tigermeat.xyz/#tiger-ds).
- **Character:** male singer, DiffSinger engine on OpenUtau. Voice provider tigermeat.
- **Voice modes (7 subbanks):** 01 Fresh (pitch: standard), 02 Disco (soft),
  03 Electric (power), 04 Vinyl (standard), 05 Mystic (soft), 06 Glam (power),
  07 Royal (standard). (v102 had 7 modes incl. Falsetto→renamed Royal in v103,
  Cetera removed in v103.)
- **Languages:** English (primary; EN dict 10,973 entries), Spanish, Japanese,
  PT-BR, French (v103+; French 100% supported, others partial), Korean XLS (v106:
  retrained with the "Reflow" backend, better pitch models).
- **Documented pitch range:** none published in the bank docs / README.
  (Measured range to be determined by a test render, as was done for Singer 1.)
- **Download URL (official GitHub release):**
  https://github.com/spicytigermeat/tiger_diffsinger/releases/download/v106/TIGER_DS_v106_PACK.zip
  (repo: https://github.com/spicytigermeat/tiger_diffsinger)
- **Pack size:** 555,302,285 bytes (529.6 MiB) — inner zip 550,048,303 bytes.
  Zip integrity test: clean, no errors.
- **Bank on disk:** `banks/tiger/` — 569 MB, 69 files.
  - `dsconfig.yaml` (v106, use_continuous_acceleration: true, use_variable_depth:
    true, max_depth 0.6, hidden_size 256, 128 mel bins, speakers = 7 modes above)
  - `dsacoustic/acoustic.onnx` — 327,741,679 bytes (same size as CANARY's)
  - `dsdur/` (dur.onnx 14.3 MB + linguistic.onnx 51.5 MB, dicts incl. dsdict-en.yaml)
  - `dspitch/` (pitch.onnx 74.9 MB + linguistic.onnx 51.5 MB)
  - `dsvocoder/tgm_hifigan.onnx` — 56,772,318 bytes (bundled vocoder, vocoder.yaml)
  - No `dsvariance` model in this bank. Note: dsconfig lists
    `dictionary: dsacoustic/dictionary.txt` but that file does not exist in the
    bank — the dictionaries live per-predictor in dsdur/dspitch (stale reference;
    `--inspect` reads them fine from there).
- **Pack extras saved:** `banks/tiger-plugins/` — OpenUTAU Plugins
  (`diffs_en_tgm_alpha.dll`, `MillefeuillePhonemizer.dll`, credit file) + readme.txt.
  The 530 MB pack zip itself was deleted after extraction to free disk (re-downloadable
  from the official release URL above).
- **Inspect result — LOADS ✔** (`sing.py --inspect --voice banks/tiger`, exit 0):
  all models load and declare ONNX interfaces — acoustic (tokens/durations/f0/gender/
  velocity/spk_embed/depth/steps → mel 128), dsdur, dspitch, vocoder (mel+f0 → waveform).
  EN dict 10,973 entries / 114 symbols; phonemes.txt; 7 speaker embeds (256 floats each).
- **Download history:** fought the quota-wall flicker the whole way — 108 resume tries
  over ~50 min (curl -C -, exit 23 each time, windows of 40–106 MB between dry spells);
  completed 2026-11-15 05:45 UTC at 555,302,285 bytes.
- **Status:** downloaded, extracted, verified, inspect-clean. Ready for test renders.

## Disk / quota notes (2026-11-15)
- Disk: 150G total, ~122G used, ~28G filesystem-free — but a user quota wall sits
  near current usage, so large writes fail episodically with "Disk quota exceeded"
  (the known quota-wall flicker, see TOOLS.md). Tiny writes also failed for ~5 min
  at 04:56–05:01 UTC, then cleared after 520M was freed.
- Workaround that works: `banks/extract_retry.py` (per-file in-memory write +
  40×5s retries, skips members already present at full size) — extracted CANARY
  cleanly after plain `unzip` failed twice on the same file. Downloads resume with
  `curl -C -`.
- Freed 520M by deleting the redundant CANARY pack zip (bank extracted + verified;
  plugins saved separately). No other lane's files touched; no game files touched.
