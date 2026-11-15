# Dream Girl dark feminine song — "dream girl (not enough)"

A NEW original song in the style of Ellisar "NOT ENOUGH" — very dark
feminine and seductive, high energy, with the Dream Girl vocaloid mixed
like the reference, in the feminine range, very sexy and powerful, Dream
Girl style. Lots of bass and energy.

**Status: DONE — mixed + mastered, EN + JP versions (see PROOF below).
Owner's verdict owed when he hears it.**

Owner order 2026-11-14 ~22:48 CT. Song lane: dark feminine successor
(session 5dbd423e). Branch: `music/dream-girl-dark-feminine`, NO MERGE.

## The song

- 150 BPM, Ab major, 112 bars, ~179 s (3:00). Hard stop at the end.
- Structure: intro (bars 0-8, tag at bars 6-8) / verse 1 (9-24) /
  pre-chorus (25-32) / chorus 1 (33-48) / verse 2 (49-64) /
  pre-chorus (65-72) / chorus 2 (73-88) / bridge (89-96) /
  final chorus (97-112, chorus + tag, hard stop).
- "Not enough" is the engine — she wants MORE, never satisfied.
  Seductive, confident, powerful. Canon language: diary pink, B&W manga,
  Tammy, the pink world, the book, the mirror, the night.
- Lyrics: EN + JP drafts (`LYRICS-draft.md`), 112-bar timing map.
  Original lines only — NO line, phrase, or image from the reference is
  reused (including its "loaded gun" image, noted in `STUDY.md` only).
- Voice: **Female Singer 1 (Hoshino Hanami)** — soprano, darker timbre
  than LIEE. See `../studio-presets/singers/DG-Female-Singer-01-RAW/` +
  `../studio-presets/singers/DG-Female-Singer-01-MIXED/` (shelf branch
  `music/studio-presets`).
- Reference (for style only, never copied): Ellisar "NOT ENOUGH"
  (released 2026-04-03, producers l.ucas + Jiida, label LISTEN TO THE
  KIDS). 150 BPM, Ab major, 187.2 s, dark bass-heavy + vocal-up-front mix.

## The beat

- `dream-girl-dark-feminine-beat-RAW.wav` — 31,619,744 B, 179.25 s,
  44.1 kHz stereo, peak 0.891, RMS 0.1855. Built by `build_beat.py`
  (re-runnable, system python3 numpy+scipy).
- Topline: 443 notes C4 (60)–Eb5 (75) (`topline.mid` + `topline.txt`).
- Vocals score: `dream-girl-dark-feminine-vocals.json` (EN 443 notes /
  JP 443 notes, 415 sung + 28 melisma each) +
  `dream-girl-dark-feminine-vocals-jp-romaji.json` (JP with per-note
  romaji — the working JP score; see the romaji fix note below and in
  `build_jp_romaji.py`).
- Beat build: `build_beat.py`. Lyrics: `LYRICS-draft.md`.
  Study: `STUDY.md`. Beat notes: `BEAT-README.md`.

## The voice (Female Singer 1 — Hoshino Hanami)

- Bank: **Hoshino Hanami -LoveSong- AI For DiffSinger [Beta2]**
  (lottev1991), 535,986,796 B zip, EN-primary, custom titaniagan vocoder,
  3 speakers (Root/Fragrance/Nectar). Free download from the public
  GitHub release (see `BANKS.md`).
- Picked 2026-11-15 ~10:12 UTC by measurement (S05 chorus test):
  median f0 B4 (498 Hz), robust range G#4–E5, median spectral centroid
  2298 Hz raw / 1871 Hz shaped — DARKER timbre than LIEE (3023 Hz),
  which fits the dark feminine song. Healthy level (sung RMS 0.0901,
  peak 0.498). Different bank from LIEE (owner's rule).
- Rejected: **Miyo v110** — literal-mode render is broken-quiet
  (sung RMS 0.0028, 36x quieter than LIEE, non-periodic; +31 dB gain
  does NOT fix it). Do NOT pick Miyo on that evidence. Full note in
  `BANKS.md`.
- Shaping (Avanna-style, `shape_female1.py`): pitch x1.0, formant x1.2,
  Ab major autotune snap (55 ms glide), breathiness x0.5. ONE formant
  stage only.
- Measured range (S05 chorus, Hanami raw): median B4, robust G#4–E5,
  middle 50% A4–D5. Soprano, feminine range matching the chorus
  topline (Ab4–Eb5).

## The JP romaji fix (read this before re-rendering JP)

- The shared pipeline has NO working kana path: `phonemes.py`
  `lookup()` strips every non-ASCII letter, so a kana word becomes ""
  and returns None before any dictionary/G2P is tried. `phonemize()`
  then assigns a placeholder — the bank's first symbol. For Hanami
  that is near-silence: the first JP --all render (kana JSON) measured
  S05 sung RMS 0.0002 (EN: 0.0908, ~450x quieter). The broken wavs are
  kept as evidence in `sections/jp-broken/` (local workdir only).
- FIX (data-level, this song's JSON only — NEVER modify the shared
  pipeline): convert JP line-2 syllables/words to romaji so WORD_CLEAN
  keeps them and Hanami's EN phonemizer/G2P maps them to EN phonemes
  (English-accented Japanese, audible, Hanami voice).
  `build_jp_romaji.py` (pykakasi + draft-romaji ground truth):
  per-note romaji chunks, 24 kanji overrides + context readings,
  geminate handling, particle ha=wa / he=e / wo=o.
- VERIFIED: all 52 JP word-groups match their draft line exactly
  (chunk romaji concatenated == draft romaji, 0 mismatches,
  0 no-draft-line). Output: `dream-girl-dark-feminine-vocals-jp-romaji.json`
  (443 line-2 notes, 410 romaji notes, 28 melisma untouched, line 1
  unchanged, original JSON NOT modified).
- Re-render proof: JP S02 with romaji measures sung RMS 0.0691 /
  peak 0.288 (EN S02: 0.0609 / 0.307) — EN ballpark. 0 placeholder
  warnings in any JP section log. Full JP re-render (14/14 sections)
  + stitch done with the romaji JSON.
- `render_sections.py` takes `--vocals <json>` (use the romaji JSON
  for line 2) and `--line 1|2`. The out_wav filename now includes the
  language tag (-en-/-jp-) so EN and JP section wavs never collide.

## The mix (owner direction 2026-11-14 ~23:13/23:15 CT)

- Beat-to-vocal ratio: theme song (Producer Pack 1) is the baseline.
  This song has more bass/energy, so the beat may run a LITTLE louder
  than the theme — but the vocals must be AT LEAST as loud as the
  first song's vocals, at minimum in the intro. Full verification in
  `MIX-REPORT.md`.
- Vocal chain: dark-tuned (`mix_vocal_darkfem.sh`) — restrained highs
  (8k/12k +1), 3k presence +3, 5k +2, de-esser 6.5k -2, comp -20 dB/4:1,
  chorus, 300 ms dotted-eighth delay lowpassed at 3.5k (dark echoes),
  Haas, limiter 0.89, two-pass loudnorm stem-level I=-18 LUFS / TP=-1.
- Final mix: vocal-up +8.0 dB + intro-tag fader ride x1.5 on bars 6-8
  (the "dream girl" hook), beat at unity, limiter 0.95, two-pass
  loudnorm master to the house spine -14 LUFS / -1 dBTP.
- Measured finals (see `MIX-REPORT.md` for the full method):
  EN -14.00 LUFS / -3.86 dBTP; JP -13.99 LUFS / -4.02 dBTP.
  Intro tag vocal-in-mix: EN 0.1027 / JP 0.1162 (target >= 0.097).
  Chorus vocal-in-mix: EN 0.1110 / JP 0.1089 (target >= 0.072).
  Verse: EN 0.0789 / JP 0.0760 (target >= 0.072). ALL PASS.
- Mixer: `mix_final.py` (mix + two-pass loudnorm + mp3 320k).
  Re-runnable: `python3 mix_final.py --lang en|jp --vocal-up 8.0 --tag-boost 1.5`.

## PROOF (the deliverables)

- `dream-girl-dark-feminine-en.wav` (31,994,978 B, 181.4 s, 44.1 kHz
  stereo) + `dream-girl-dark-feminine-en.mp3` (7,257,905 B, 320k).
- `dream-girl-dark-feminine-jp.wav` (31,994,978 B, 181.4 s) +
  `dream-girl-dark-feminine-jp.mp3` (7,257,905 B, 320k).
- The vocal is 181.2 s vs the beat's 179.25 s — the final mix carries
  the ~2 s vocal release tail (the mix runs `duration=longest`).
- Owner's verdict owed when he hears it. No literal playback was
  available to this lane; the owner is the final ear.

## Files in this folder

- `STUDY.md` — reference study (Ellisar "NOT ENOUGH").
- `LYRICS-draft.md` — EN + JP lyrics, 112-bar timing map.
- `BEAT-README.md` — beat build notes.
- `BANKS.md` — voice bank notes (Hanami picked, Miyo rejected, LIEE baseline).
- `MIX-REPORT.md` — full mix verification (targets, measurements, fixes).
- `CHECKPOINT.md` — lane checkpoint (full work log).
- `build_beat.py` / `build_vocals_json.py` — beat + vocals score builders.
- `build_jp_romaji.py` — JP kana -> per-note romaji converter + verifier.
- `render_sections.py` — section renderer + stitcher (`--line`, `--vocals`).
- `shape_female1.py` — Avanna-style shaper (formant x1.2, Ab snap).
- `mix_vocal_darkfem.sh` — dark-tuned vocal chain (two-pass loudnorm).
- `mix_final.py` — final mix + two-pass loudnorm master + mp3.
- `measure_voice.py` — YIN voice measurement (range, centroid, RMS).
- `topline.mid` / `topline.txt` — the 443-note topline.
- `dream-girl-dark-feminine-beat-RAW.wav` — the beat.
- `dream-girl-dark-feminine-vocals.json` — EN + JP scores (kana JP).
- `dream-girl-dark-feminine-vocals-jp-romaji.json` — JP score (romaji, the working JP score).
- `dream-girl-dark-feminine-en.wav` / `.mp3` — final EN mix.
- `dream-girl-dark-feminine-jp.wav` / `.mp3` — final JP mix.

## License flags (flag the owner before any commercial release)

- Hanami (Hoshino Hanami -LoveSong- AI): license NOT yet recorded —
  check before any commercial release.
- Miyo: free personal use; commercial use needs a purchased license.
- The song itself is original (style borrowed, nothing copied).
