# Dream Girl — hyperpop beat (100 gecs "hand crushed by a mallet" style)

ORIGINAL composition in that style — NOT a copy, NOT a remix of the reference,
NOT a remix of the Dream Girl theme v1/v2 (locked, untouched).

## Specs

- **Key:** C# minor
- **Tempo:** 170 BPM (85 BPM half-time feel) — bar = 1.4118 s, beat = 0.3529 s
- **Length:** 88 bars, 2:04.17 (124.24 s at the bar line; file trimmed exactly there)
- **Format:** 44.1 kHz stereo 16-bit PCM WAV
- **File:** `dream-girl-gecs-beat.wav` (21,903,718 bytes)
- **Master:** measured integrated **-13.92 LUFS**, true peak **-0.72 dBTP**
  (house spine target ~-14 LUFS / -1 dBTP; ffmpeg `loudnorm` linear pass)

## Structure map (canonical — matches LYRICS-draft.md bar-for-bar, NO pre-chorus)

| Section | Bars (1-idx) | Time | Chords | What's in it |
|---|---|---|---|---|
| Intro | 1–4 | 0:00–0:06 | C#m–F#m–A–G# | guitar riff + chiptune arp + 808, vocal tag "dream girl, dream girl" |
| Verse 1 | 5–20 | 0:06–0:28 | C#m–F#m–A–G# | verse drums, pluck, square arp 8ths, distorted 808 |
| Chorus | 21–36 | 0:28–0:51 | C#m–A–E–G# | four-on-floor kick, 16th hats, claps, 16th chiptune arp, crash+impact in |
| Verse 2 | 37–52 | 0:51–1:14 | C#m–F#m–A–G# | same as verse 1, crash in |
| Breakdown / bridge | 53–60 | 1:14–1:25 | C#m–F#m–A–G# | bars 53–56 ska-punk guitar break (offbeat stabs); bars 57–60 chiptune-only drop (arp + 808, no drums) |
| Final chorus | 61–76 | 1:25–1:48 | C#m–A–E–G# | full chorus + **glitch stutter** in last bar (bar 76: dropout, then same square note chopped 8×, slam back in) |
| Outro | 77–88 | 1:48–2:04 | C#m–F#m–A–G# … ends C#m | riff returns (guitar + arp + 808), vocal tag, **hard stop** — trimmed exactly at bar 88, no tail |

Chord voicings (MIDI): C#m root 37 [61,64,68]; F#m root 30 [57,61,66];
A root 33 [57,61,64]; E root 40 [52,56,59]; G# (major dominant) root 32 [56,60,63].

## Instruments (all synthesized, no samples)

- **Distorted 808:** pitch-drop sine + 3rd harmonic, heavy tanh saturation (k≈2.2)
- **Chiptune arp:** detuned square waves, 16ths in chorus/drop/intro, 8ths in verses
- **Ska-punk guitar (synth):** saw power-chord stack (root+fifth+octave) through a
  mid bandpass + pick-noise burst, palm-muted 45 ms decay, on offbeats (steps 2,6,10,14)
- **Drums:** pitch-sweep kick, bandpassed-noise snare, claps, highpassed hats
  (open hat on step 6), crash cymbals at section hits
- **Pads:** detuned saw stacks, lowpassed; **pluck lead:** broken-chord 8ths
- **FX:** risers into chorus/drop, impacts at chorus/drop starts, sparkles in intro/outro

## Mix notes

- Loud/maximalist hyperpop: saturated 808, bright arps, drums at 0.95, pads tucked (0.48)
- Stereo width via Haas delays (5–14 ms) on pads/arp/pluck/guitar
- Reverb sends: pads 0.22, pluck 0.15, arp 0.10, guitar 0.08, drums 0.04
- Master: tanh soft-clip → normalize to -1 dBFS peak → ffmpeg loudnorm
  (I=-14, TP=-1, LRA=11, linear) → trim to 88 bars
- Section RMS (measured on final WAV): intro 0.153, verse1 0.193, chorus 0.198,
  verse2 0.163, ska 0.140, drop 0.099 (thinned, as designed), final chorus 0.191,
  outro 0.095. Glitch bar: first half RMS 0.051 (dropout) → second half 0.191 (slam).

## Topline (vocal melody)

- Files: `topline.mid` (7 tracks: conductor @170 BPM, topline, chords, 808, drums,
  chiptune arp, ska guitar) + `topline.txt` (bar/beat/time/MIDI/note/phrase/syllable slots)
- **Range: A4 (69) to D5 (74); mostly A4–C5 (69–72)** — high male voice, almost female
  pitch, per the order. 165 notes across 19 phrases.
- Phrases follow the structure map exactly (intro tag, 4 verse phrases, 4 chorus
  phrases, bridge phrase, drop call, 4 final-chorus phrases, outro tag + reprise).
- Syllable-slot totals per phrase are in `topline.txt` (verse phrases 8, chorus 11,
  bridge 6, drop call 3, tags 4) — the lyrics lane fills the words.

## How to re-run

```sh
cd ~/workspace/_dreamgirl-gecs-song-20261114
python3 build_beat.py        # renders dream-girl-gecs-beat-RAW.wav + topline.mid + topline.txt
ffmpeg -y -i dream-girl-gecs-beat-RAW.wav \
  -af loudnorm=I=-14:TP=-1:LRA=11:linear=true -t 124.235 -ar 44100 \
  dream-girl-gecs-beat.wav
rm dream-girl-gecs-beat-RAW.wav
```

Requires system python3 with numpy + scipy (the Avanna venv lacks scipy; the
script's MIDI writer is pure Python so no mido is needed) and ffmpeg.
Render takes ~30 s. Method reused from
`~/workspace/_dreamgirl-theme-song-20261113/build_theme.py` (same DSP helpers,
same pure-Python SMF writer).
