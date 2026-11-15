# BEAT README — Dream Girl dark feminine song (Ellisar "NOT ENOUGH" style)
## ORIGINAL composition. Ab major, 150 BPM, 112 bars, 179.25s (2:59). NOT a copy/remix of the reference or the theme.

## FILES
- `dream-girl-dark-feminine-beat-RAW.wav` — 31,619,744 B, 44.1kHz stereo, 179.25s, peak 0.891 (-1 dBFS), RMS 0.1855, sha256 b2a124f0986806c2f7c019d6a77259afb2e46a5f3c8e995b538bcce14c5756c8
- `build_beat.py` — 22,012 B, the builder (numpy/scipy synthesis; same proven method as the sibling gecs build_beat.py, song data entirely new)
- `topline.mid` — 37,708 B, 7 tracks (conductor 150 BPM, topline, chords, sub-bass, drums GM, pluck)
- `topline.txt` — 28,509 B, the topline note list with times + syllable slots

## STRUCTURE (canonical — follows LYRICS-draft.md timing map)
| Section | Bars (1-indexed) | Time | Chords | Character |
|---|---|---|---|---|
| intro | 1–8 | 0:00–0:12.8 | Fm–Db–Ab–Eb | quiet: pads + sub pulse only, hats enter bar 7, vocal tag "dream girl" bars 7–8 |
| verse1 | 9–24 | 0:12.8–0:38.4 | Fm–Db–Ab–Eb | four-on-the-floor kick, 8th hats, sub-bass locked to kick |
| pre-chorus 1 | 25–32 | 0:38.4–0:51.2 | Fm–Db–Ab–Eb | 16th hats, riser on last bar |
| chorus 1 | 33–48 | 0:51.2–1:16.8 | Ab–Fm–Db–Eb | full: kick + snare + clap + 16th hats + pluck lead, impact + crash at start |
| verse2 | 49–64 | 1:16.8–1:42.4 | Fm–Db–Ab–Eb | as verse 1, crash at start |
| pre-chorus 2 | 65–72 | 1:42.4–1:55.2 | Fm–Db–Ab–Eb | as pre 1, riser on last bar |
| chorus 2 | 73–88 | 1:55.2–2:20.8 | Ab–Fm–Db–Eb | as chorus 1 |
| bridge | 89–96 | 2:20.8–2:33.6 | Fm–Db–Ab–Eb | stripped: pads + sparse kick + sub, riser on last bar |
| final chorus | 97–112 | 2:33.6–2:59.2 | Ab–Fm–Db–Eb | fullest, ends on the peak, HARD STOP (no fade, no tail) |

## MEASURED (from the rendered WAV, per-section RMS)
- intro 0.084 (quiet) / verse1 0.194 / pre1 0.196 / chorus1 0.199 / verse2 0.194 / pre2 0.196 / chorus2 0.199 / bridge 0.104 (dip) / final 0.199 (ends loud)
- Last 0.5s RMS 0.181 — still loud at the end; last sample ~0 — the final note ends cleanly at the file edge. Hard stop confirmed.
- NOTE: verse RMS (0.194) sits close to chorus RMS (0.199) — the chorus lift comes from hats/clap/pluck density, not level. The reference has a bigger verse/chorus gap (0.14–0.16 vs 0.30–0.39). The final mix stage may duck the verse pads slightly to widen the gap once the vocal is in — recorded here, not fixed now.

## SOUND
- Sub-bass: clean round 808-style sine + light 2nd harmonic, gentle saturation — heavy but NOT gritty (dark pop, not hyperpop grit).
- Drums: four-on-the-floor kick (48Hz + pitch drop), snare (1.8kHz band), clap (1.3kHz), hats (7.8kHz HP).
- Pads: detuned saws, LOW cutoff (700–1200Hz) — dark warmth, no brightness.
- Pluck lead: saw + sine through 2.2kHz lowpass, 8th-note broken chords in pre/chorus only.
- Mix: drums 0.95, bass 1.00 (the floor), pads 0.45, pluck 0.35, fx 0.55; Haas stereo width on pads/pluck/fx; reverb sends on pads/pluck/drums/fx; master softclip + normalize to -1 dBFS peak (loudnorm pass comes at the final mix stage, house spine -14 LUFS / -1 dBTP).

## TOPLINE (for the vocal lane)
- 443 notes, range C4 (60) to Eb5 (75).
- Verses: base C4 (60), phrases A/B alternate, 9 syllable slots per 2-bar line.
- Pre-chorus: base Eb4 (63), 6 syllable slots per 2-bar line.
- Choruses: base Ab4 (68), phrases A/B alternate, 9 slots per line, peak Eb5 (75).
- Bridge: base C4 (60), 8 slots per line, intimate.
- Intro tag: "dream girl" on Ab4 (68) / Eb4 (63), bars 7–8.
- Final line: "give me more — dream girl", ends on Ab4 (68) at bar 111 beat 3, hard stop.
- See topline.txt for the full note list with times + syllable slots.
