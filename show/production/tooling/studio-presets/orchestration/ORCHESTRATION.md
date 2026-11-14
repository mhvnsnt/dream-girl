# Dream Girl Orchestration — the instrument language
Status: READY — proven on "dream girl (diary in pink)" (theme song v1).
Owner order 2026-11-13 ~21:17 CT.

## What this is
The instrument palette and per-section orchestration of Producer Pack 1.
Everything here is real synthesis from `build_theme.py` (pure-Python DSP,
numpy/scipy, no samples) — the same code that rendered the theme song.
When a new song branches from Pack 1, it orchestrates from this palette
unless its producer pack says otherwise.

## The palette (from build_theme.py — function names are the instruments)
- Drums / bass: `kick` (0.5 s), `snare` (0.25 s), `clap` (0.3 s),
  `hat` (0.06 s, open/closed), `bass808` (sub, 0.4 s).
- Melodic: `saw` (detuned saw, cents detune), `pad_chord` (detuned-saw
  pads, cutoff 1400 Hz, attack 0.5 s), `pluck` (cutoff 3800 Hz, 0.3 s),
  `piano_note` (1.2 s), `arp` (arpeggio lines built on pluck/piano).
- Vocal: `vocal_note` (formant lead, vibrato 5.5 Hz, 0.35 amt) — the v1
  GUIDE only. Replaced by Singer 1 in v2. Never present the guide as a singer.
- Effects: `riser` (1.6 s), `impact` (0.8 s), `sparkle` (0.4 s).
- Space: generated reverb IR (1.6 s, decay 3.0), wet 0.18.
- Chords: named voicings in `build_theme.py` (root midi + pad voicing midis).
  Drum patterns: 16th steps 0–15 per bar.

## Per-section orchestration (theme song — the reference arrangement)
- Hook (bars 0–4): pads + sparkle + vocal enters on frame 0. Light, diary-page turn.
- Verse A (4–12): trap groove enters — 808 sub + hats, pads hold, piano accents.
- Verse B (12–16): same groove + plucks, buckles line ("Janae got the buckles").
- Pre-chorus (16–20): drums pull to half-time, riser from bar 19, dark pole → pink return.
- Chorus (20–28): full width — four-on-the-floor + trap hats + claps, impact hit at 32.0,
  doubled vocal harmony (+7 in choruses).
- Break (28–32): drums drop out, ad-libs ("ooh… ah…"), cast entrances.
- Bridge (32–40): dreamy, stripped back — pads + piano, Neptune blue + guardians.
- Final chorus (40–54): biggest section — everything + doubled harmony, tag at bar 52.
- Outro (54–62): pads + sparkle, lands on the title card, final chord 99.2 + 0.4 tail.
- Full bar/time map: `../producers/Dream-Girl-Producer-Pack-01/SYNC-MAP.md`.
- Stems (7 mono WAVs, mix level, peak-limited — in the Producer Pack 1 folder):
  drums, bass, pads, piano, arp, vocal_guide, fx.

## Rules
- New songs keep the palette unless their producer pack redefines it.
- A new instrument is added to `build_theme.py` (or its successor) as a
  named voice with its own function — never as a one-off inline hack.
- The vocal guide is NEVER a singer. Singer 1 (or a later singer) sings.
