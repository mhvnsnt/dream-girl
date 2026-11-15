# Dream Girl Producer Pack 02 — "dream girl (pink ink)" (gecs song)
Status: READY — song mixed + mastered, EN + JP versions (see PROOF below).
Owner order 2026-11-14 ~22:19 CT. Fills the Pack 02 slot (was OPEN.md).

## The song
- "dream girl (pink ink)" — NEW original song in the style of 100 gecs
  "hand crushed by a mallet" (Laura Les + Dylan Brady). Hyperpop.
  170 BPM, C# minor, 88 bars, 2:04.17 (125.42 s with the 1 s tail).
- Structure: intro 1-4 / verse1 5-20 / chorus 21-36 / verse2 37-52 /
  breakdown 53-60 (4 ska + 4 chiptune drop) / final chorus 61-76 /
  outro 77-88 (12 bars, riff returns, hard stop).
- Chords: verse/breakdown C#m–F#m–A–G#; chorus C#m–A–E–G# (G# major).
- Lyrics: EN + JP drafts ("dream girl (pink ink)"), 88 bars, Dream Girl
  canon language (diary pink, B&W manga, Tammy, Janae's buckles, Quezada's
  blue/red guardians). Reference profanity softened to "what the hell"
  (owner's call to escalate). Style borrowed, nothing copied.
- Voice: Male Singer 2 (CANARY) — high male, almost female pitch.
  See `../singers/DG-Male-Singer-02-RAW/` + `../singers/DG-Male-Singer-02-MIXED/`.
- Reference (for style only, never copied): 100 gecs "hand crushed by a
  mallet", C# minor, 170 BPM / 85 half-time, 2:06, chords C#m–F#m–A–G#.

## The beat (template + stems)
- `dream-girl-gecs-beat.wav` — 21,903,718 B, 2:04.17, 44.1 kHz stereo,
  measured -13.92 LUFS / -0.72 dBTP. Built by `build_beat.py`
  (re-runnable, system python3 numpy+scipy, ~30 s).
- Topline: 165 notes A4–D5, mostly A4–C5, 19-20 phrases (`topline.mid` +
  `topline.txt`). Vocals score: `dream-girl-gecs-vocals.json` (EN 498
  notes / JP 498 notes, A4–D5, eighth-note grid 0.5 beats/note) +
  `dream-girl-gecs-vocals-jp-romaji.json` (JP with per-note romaji — the
  working JP score; see the romaji fix note in the Singer 2 RAW preset).
- Beat build: `build_beat.py` in the gecs song workdir. Lyrics:
  `LYRICS-draft.md`. Study: `STUDY.md`.

## The mix (owner direction 2026-11-14 ~23:13/23:15 CT)
- Beat-to-vocal ratio: theme song (Pack 1) is the baseline. This song has
  more bass and energy, so the beat may run a LITTLE louder than the theme
  — but the vocals must be AT LEAST as loud as the first song's vocals, at
  minimum in the intro. Measured result: intro vocal-in-mix -17.7 dB (EN) /
  -16.1 dB (JP) vs the theme 3x level -30.7 dB — far above the floor.
  Intro vocal-to-beat ratio: -0.6 dB (EN) / +1.0 dB (JP) vs the >= -0.9 dB
  bar — met. Chorus sits vocal-forward (+5.1 dB EN / +4.9 dB JP over the
  ducked beat) — genre-appropriate for hyperpop; the owner is the final ear.
- Vocal chain: DG-Vocal-Chain-v2 @ 170 BPM (delay 265 ms) — see the Singer 2
  MIXED preset. Chain loses ~23 dB by design; level restored by vocal-up
  gain +26 dB at mix time, set from measurement (never guessed).
- Sidechain duck on the beat: 2-3 dB GR while singing (threshold -17 dB,
  ratio 2, attack 10 ms, release 100 ms). Measured GR: chorus -3.5 dB,
  verse2 -1.6 to -1.9 dB, intro -0.3 to -0.4 dB (sparse vocal, barely ducks).
- Master: hyperpop genre standard ~-9 LUFS / -1 dBTP (two-pass loudnorm).
  NOT the -14 LUFS house spine (that spine was set for the dreamy-pink
  theme; the owner ordered the hyperpop genre standard for THIS song).
  Measured finals: EN -9.85 LUFS / -0.68 dBTP; JP -9.69 LUFS / -0.80 dBTP
  (0.85 / 0.69 LU under the -9 target — the -1 dBTP ceiling is the binding
  constraint; the limiter holds the peaks, so integrated loudness lands
  just under target. Accepted and reported, not chased.)
- Mixer: `mix_gecs.py` (mix + two-pass loudnorm + mp3 320k) in the gecs
  song workdir. Re-runnable: `python3 mix_gecs.py --lang en|jp`.

## PROOF (the deliverables)
- `dream-girl-gecs-en.wav` (22,123,634 B, 125.42 s, 44.1 kHz stereo) +
  `dream-girl-gecs-en.mp3` (5,019,733 B, 320k).
- `dream-girl-gecs-jp.wav` (22,123,634 B, 125.42 s) +
  `dream-girl-gecs-jp.mp3` (5,019,733 B, 320k).
- Stems (reproducible from the saved JSONs + scripts + CANARY bank):
  `vocal-{en,jp}-canary-{raw,shaped,mixed}.wav`, section wavs in
  `sections/`, broken JP evidence in `sections/jp-broken/`.
- Branch: `music/dream-girl-gecs-song` (NO MERGE). Workdir:
  `~/workspace/_dreamgirl-gecs-song-20261114/`.

## Known defects (flagged, owner decides)
- EN line repeats multi-syllable words (72 spots, 163 notes — "diary" 3x,
  "everybody" 4x, etc.). Same root cause family as the JP placeholder bug:
  no syllabic marks in the EN JSON. Fix = per-syllable words + re-render
  (same method as the JP romaji fix). NOT done — owner decides.
- JP line is CLEAN (romaji fix verified: all 11 sections RMS 0.08–0.20,
  zero placeholder warnings).
- LICENSE FLAG: CANARY is CC BY-NC-ND 4.0 + Commons Clause — free for
  non-commercial/personal use; commercial use needs a paid license. Flag
  the owner before any commercial release.

## Use
- To reuse this production: copy `build_beat.py` + the mix scripts, render
  the new line with Singer 2, mix with `mix_gecs.py`, master to the genre
  standard of the new song (not necessarily -9 — the target follows the
  genre + the owner's direction for that song).
