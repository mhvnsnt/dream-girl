# Dream Girl Producer Pack 03 — "dream girl (not enough)" (dark feminine song)
Status: READY — song mixed + mastered, EN + JP versions (see PROOF below).
Owner order 2026-11-14 ~22:48 CT. Fills the Pack 03 slot (was OPEN.md).

## The song
- "dream girl (not enough)" — NEW original song in the style of Ellisar
  "NOT ENOUGH" (producers l.ucas + Jiida, label LISTEN TO THE KIDS).
  Dark feminine, seductive, high energy, lots of bass. 150 BPM,
  Ab major, 112 bars, ~179 s (3:00), hard stop.
- Structure: intro (bars 0-8, tag at bars 6-8) / verse 1 (9-24) /
  pre-chorus (25-32) / chorus 1 (33-48) / verse 2 (49-64) /
  pre-chorus (65-72) / chorus 2 (73-88) / bridge (89-96) /
  final chorus (97-112, chorus + tag, hard stop).
- "Not enough" is the engine — she wants MORE, never satisfied.
  Seductive, confident, powerful. Canon language: diary pink, B&W manga,
  Tammy, the pink world, the book, the mirror, the night.
- Lyrics: EN + JP drafts ("dream girl (not enough)"), 112 bars, Dream Girl
  canon language. Original lines only — NO line, phrase, or image from the
  reference is reused (including its "loaded gun" image, noted in
  `STUDY.md` only). Style borrowed, nothing copied.
- Voice: Female Singer 1 (Hoshino Hanami) — soprano, darker timbre
  than LIEE. See `../singers/DG-Female-Singer-01-RAW/` +
  `../singers/DG-Female-Singer-01-MIXED/`.
- Reference (for style only, never copied): Ellisar "NOT ENOUGH",
  150 BPM, Ab major, 187.2 s, dark bass-heavy + vocal-up-front mix.

## The beat (template + stems)
- `dream-girl-dark-feminine-beat-RAW.wav` — 31,619,744 B, 179.25 s,
  44.1 kHz stereo, peak 0.891, RMS 0.1855. Built by `build_beat.py`
  (re-runnable, system python3 numpy+scipy).
- Topline: 443 notes C4 (60)–Eb5 (75) (`topline.mid` + `topline.txt`).
  Vocals score: `dream-girl-dark-feminine-vocals.json` (EN 443 notes /
  JP 443 notes, 415 sung + 28 melisma each) +
  `dream-girl-dark-feminine-vocals-jp-romaji.json` (JP with per-note
  romaji — the working JP score; see the romaji fix note in the
  Female Singer 1 RAW preset).
- Beat build: `build_beat.py` in the dark feminine song workdir.
  Lyrics: `LYRICS-draft.md`. Study: `STUDY.md`.

## The mix (owner direction 2026-11-14 ~23:13/23:15 CT)
- Beat-to-vocal ratio: theme song (Pack 1) is the baseline. This song has
  more bass and energy, so the beat may run a LITTLE louder than the theme
  — but the vocals must be AT LEAST as loud as the first song's vocals, at
  minimum in the intro. Measured result (vocal-in-mix, loudnorm-gain
  corrected — see MIX-REPORT.md for the method): intro tag EN 0.1027 /
  JP 0.1162 (target >= 0.097); chorus EN 0.1110 / JP 0.1089 (target
  >= 0.072); verse EN 0.0789 / JP 0.0760 (target >= 0.072). ALL PASS.
- Vocal chain: dark-tuned (`mix_vocal_darkfem.sh`) — restrained highs
  (8k/12k +1), 3k presence +3, 5k +2, de-esser 6.5k -2, comp -20 dB/4:1,
  chorus, 300 ms dotted-eighth delay lowpassed at 3.5k (dark echoes),
  Haas, limiter 0.89, two-pass loudnorm stem-level I=-18 LUFS / TP=-1.
  See the Female Singer 1 MIXED preset.
- Final mix: vocal-up +8.0 dB + intro-tag fader ride x1.5 on bars 6-8
  (the "dream girl" hook), beat at unity, limiter 0.95. Mixer:
  `mix_final.py` (mix + two-pass loudnorm + mp3 320k) in the song
  workdir. Re-runnable:
  `python3 mix_final.py --lang en|jp --vocal-up 8.0 --tag-boost 1.5`.
- Master: house spine -14 LUFS / -1 dBTP (two-pass loudnorm). NOT the
  reference's ~-7 LUFS (the reference's loudness is a mix-balance
  lesson — bass forward, vocal up front — not a mastering target).
  Measured finals: EN -14.00 LUFS / -3.86 dBTP; JP -13.99 LUFS /
  -4.02 dBTP.
- Three mix bugs found by measurement and fixed (documented in
  MIX-REPORT.md so they are not re-introduced): (1) single-pass
  loudnorm crushes the quiet tag (use two-pass, linear gain);
  (2) ffmpeg amix normalize=1 halves each input (use normalize=0);
  (3) single-pass loudnorm on the master undershoots -14 LUFS
  (use two-pass). The vocal-in-mix estimate must use the loudnorm
  gain from a vocal-free window — the naive sqrt(mix^2-beat^2) is
  invalid after mastering.

## PROOF (the deliverables)
- `dream-girl-dark-feminine-en.wav` (31,994,978 B, 181.4 s, 44.1 kHz stereo) +
  `dream-girl-dark-feminine-en.mp3` (7,257,905 B, 320k).
- `dream-girl-dark-feminine-jp.wav` (31,994,978 B, 181.4 s) +
  `dream-girl-dark-feminine-jp.mp3` (7,257,905 B, 320k).
- The vocal is 181.2 s vs the beat's 179.25 s — the final mix carries
  the ~2 s vocal release tail (the mix runs `duration=longest`).
- Stems (reproducible from the saved JSONs + scripts + Hanami bank):
  `vocal-{en,jp}-hoshino-{raw,shaped}.wav`,
  `vocal-{en,jp}-female1-mixed.wav`, section wavs in `sections/`,
  broken JP evidence in `sections/jp-broken/` (local workdir only).
- Branch: `music/dream-girl-dark-feminine` (NO MERGE). Workdir:
  `~/workspace/_dreamgirl-dark-feminine-20261114/`.

## Known defects / flags (owner decides)
- EN line repeats multi-syllable words on multi-syllable notes (same
  root cause family as the JP placeholder bug: no syllabic marks in the
  EN JSON — every syllable-note is its own word, so a full-word romaji/
  word is sung in full on EVERY note of the word). Same finding as the
  gecs lane. Fix = per-syllable words + re-render. NOT done — owner
  decides. (EN is DONE and delivered; the owner is the final ear.)
- LICENSE FLAG: Hanami's license was NOT yet recorded — check before
  any commercial release. Miyo: free personal use; commercial use needs
  a purchased license. Flag the owner before any commercial release.
- No literal playback was available to this lane; the owner is the
  final ear on the full song.

## Use
- To reuse this production: copy `build_beat.py` + the mix scripts,
  render the new line with Female Singer 1, mix with `mix_final.py`,
  master to the genre standard of the new song (not necessarily -14 —
  the target follows the genre + the owner's direction for that song).
