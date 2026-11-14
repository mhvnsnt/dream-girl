# DG-Fade-In-1Bar — vocal entrance fade (1 bar, equal-power)
Status: READY — proven on the 3x EN vocal (current intro). Owner order 2026-11-13 ~21:17 CT.

## What this is
The fade-in preset for a vocal that enters too loud on its first note.
One bar, equal-power curve, vocal bus only. The owner's own instinct
("count 1-2-3-4, then on 5 it hits 100%") IS the industry standard:
phrase-matched fade (4/8/16 beats), logarithmic/equal-power curve
(matches how the ear hears loudness), from silence. Research:
`FADEIN-RESEARCH.md` in the vocal-up workdir (7 sources).

## Settings (`mix_v21fi_en.txt`, in this folder — ffmpeg filter graph)
- Length: 1.6 s = 1 bar = 4 beats at 150 BPM. Full level reached at beat 5
  (t = 1.6 s). (Music intros: 1–3 s is the natural range; 1 bar landing on
  the downbeat of bar 2 is the textbook phrase-matched fade.)
- Curve: equal-power (quarter-sine) — ffmpeg `afade curve=qsin`. NOT linear:
  linear sounds like a volume cut at the start and drags at the end;
  logarithmic/equal-power tracks human loudness perception.
- Start level: from silence (−inf) to full (0 dB relative).
- What gets faded: VOCAL BUS ONLY, after parallel compression + presence
  lift (so the compressor doesn't fight the fade), before the sidechain
  split (so the duck follows the faded vocal). The instrumental is untouched
  — the beat is already playing at full level.
- Filter: `[voc0]afade=t=in:st=0:d=1.6:curve=qsin[voc]` inside the 3x stack
  (`mix_v21fi_en.txt` = the 3x graph + this fade line).

## Proven on (gate — measured)
- 3x EN fade-in vs unfaded, vocal bus 0.4 s bins: t=0: −13.8 dB below
  unfaded (emerging from silence); t=0.4: −5.1 dB; t=0.8: −2.0 dB;
  t=1.2: −0.2 dB; t=1.6: identical (fade complete at beat 5). 2.0 s
  onward identical to unfaded. Final −14.51 LUFS / −1.09 dBTP. PASS.
- The fade-in does NOT replace the original. Both are kept, explicitly
  labeled ORIGINAL vs FADEIN (owner order). FADEIN is the current intro
  version. Files: branch `music/theme-song-v2-vocal`, release
  `theme-song-v2-vocal` (3x EN FADEIN + ORIGINAL, audio + video).

## Use
- Apply to any vocal entrance that hits too loud on the first note.
- The fade length is in BARS, not seconds: at a different tempo, 1 bar =
  4 beats at that tempo (e.g. 120 BPM → 2.0 s). Keep the 1-bar rule,
  re-derive the seconds.
