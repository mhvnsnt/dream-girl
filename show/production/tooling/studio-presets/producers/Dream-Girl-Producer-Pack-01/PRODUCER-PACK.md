# Dream Girl Producer Pack One — the series' main producer (for now)
Status: READY — proven on "dream girl (diary in pink)" (theme song v1 + v2
vocal). Owner order 2026-11-13 ~21:17 CT.

## What this is
The production identity of the Dream Girl theme song, saved as a reusable
template. This is the series' MAIN PRODUCER for now — the center theme, the
sound, the structure, the personality — to grow and expand on and branch
from. Producer Pack 2 / 3 come later; they get their own folders and their
own identities. Never overwrite this one.

## The center theme (the personality to grow on)
"Dream girl (diary in pink)": a diary in pink. Black-and-white manga
pulling into color. Sailor Moon × Hello Kitty for a female audience, with
a dark pole underneath (Tokyo Ghoul / Psycho-Pass 2D darkness vs pastel
Sanrio brightness — style only, never cyberpunk/future). The lead is the
girl in the diary (Tammy — parasocial, glimpses through pages, never just
hanging out in ordinary scenes). The world: diary pages, pink ink, buckles
(Janae's glossy cartoon-face buckles = secondary language), guardians
(Quezada's blue Nigi + red Ara), Neptune blue. Every song Pack 1 produces
is centered on Dream Girl canon (BIBLE.md / CAST.md), not generic
love-song lyrics.

## The sound (reference blend — for EVERYTHING)
The three reference songs are for lyrics AND production AND mixing AND
orchestration — all of it, full strength, never watered down:
1. "get a clue" by itsoktocry — swagger, alt-rap, meme-y cartoon references.
2. "Surgery" by uzielsiilver — details unresolved (small SoundCloud/BandLab
   artist, not indexed — a link from the owner would complete the study).
3. "neptune babii" by YAMEII (Prod. deko) — dreamy blue/Neptune, AVANNA.
Plus the dreamy-pink Sailor Moon anime vibe. DEKO + YAMEII are the style
references (NOT DECO*27 — the owner does not know him, VOID).
- Deko/Yameii sound: trap beats at half-time with double-time hats,
  hyperpop glitch, high-pitched AVANNA-style hooks, internet-culture
  lyrics. "Baby My Phone": 85 BPM (170 double-time), F minor.
- Key reconciliation that defines Pack 1: 170 BPM beat + 85 BPM vocal
  pocket = anime OP energy AND Yameii groove AND Avanna's optimum tempo
  (45–150) all at once. The theme song runs 150 BPM in F minor.

## Template (locked)
- Tempo: 150 BPM (1 beat = 0.4 s, 1 bar = 1.6 s).
- Key: F minor. Vocal melody: F minor pentatonic (F, Ab, Bb, C, Eb) + G
  passing tone, range F4–Ab5 in the guide (a real Avanna take would sit an
  octave down or be re-voiced into her D2–G4 range; Singer 1's measured
  range is tenor F3–F#4, median C4 — see his preset).
- Form: TV-size 99.6 s / 62 bars, built to the intro's exact segment
  boundaries (SYNC-MAP.md in this folder — copy of the theme-song map):
  - Hook / sabi-hajimari, bars 0–4 (0:00–6.4): "Dream girl, write it in pink"
  - Verse A, bars 4–12 (6.4–19.2) — Verse B, bars 12–16 (19.2–25.6)
  - Pre-chorus, bars 16–20 (25.6–32.0) — half-time, riser from bar 19
  - Chorus / sabi, bars 20–28 (32.0–44.8) — IMPACT at 32.0, four-on-the-floor + trap hats
  - Break, bars 28–32 (44.8–51.2) — drums drop, ad-libs
  - Bridge / C-melo, bars 32–40 (51.2–64.0) — dreamy, stripped back, Neptune blue + guardians
  - Final chorus, bars 40–54 (64.0–86.4) — doubled, tag at bar 52
  - Outro, bars 54–62 (86.4–99.6) — pads + sparkle, lands on the title card, final chord 99.2 + 0.4 tail
- Hit points: chorus impact 0:32.0, final chorus impact 1:04.0, tag 1:24.8,
  outro 1:26.4, final chord 1:39.2. (Full map: SYNC-MAP.md.)

## Palette / orchestration (from build_theme.py — the actual instrument code)
Pure-Python DSP synthesis (numpy/scipy), real synthesis, no samples:
- Drums/bass: kick, snare, clap, hat (open/closed), bass808 (sub).
- Melodic: detuned-saw pads (`pad_chord`, cutoff 1400), plucks
  (`pluck`, cutoff 3800), piano (`piano_note`), arps, risers (`riser`
  1.6 s), impacts (`impact`), sparkle.
- Vocal guide: formant lead (`vocal_note`, vibrato 5.5 Hz) — the v1
  guide only, replaced by Singer 1 in v2. NEVER present the guide as a singer.
- Space: generated reverb IR (1.6 s, decay 3.0), wet 0.18.
- Full instrument definitions: `build_theme.py` in this folder.
  Per-section instrument map: `../orchestration/ORCHESTRATION.md`.

## Beat template (carried, not rebuilt)
- `build_theme.py` — the full render (DSP + arrangement + MIDI writer).
  Run it to re-render the v1 instrumental bit-for-bit.
- `dream-girl-theme-v1.mid` — 8 tracks, 21,023 B. The arrangement as MIDI,
  editable in any DAW. Vocal tracks carry EN + JP lyric events per note.
- `stems/` — 7 mono WAVs, mix level, peak-limited (8,784,764 B each):
  drums, bass, pads, piano, arp, vocal_guide, fx. The v1 instrumental,
  separated. (Same stems as release `theme-song-v1`.)
- `LYRICS.md` — EN + JP draft lyrics (the lane's placeholders — the owner
  writes his OWN English version after hearing the song; Japanese rhyme
  work follows his version. Language EN/JP/mix UNDECIDED.)
- `SYNC-MAP.md` — section/bar/time map against the season-one intro.

## Mix-bus (house spine — locked)
- Final loudnorm dual-pass −14 LUFS / −1 dBTP. (See
  `../../engineering/DG-Loudnorm-House/PRESET.md`.) The commercial
  mastering-module benchmark in the 20-DSP doc (−7 to −9 LUFS) is NOT
  the house target — do not move the spine.
- Vocal sits ~0 dB vs the instrumental while singing, ~+4 dB in the
  2–5 kHz presence band (measured pop window, 3,054 hits). See
  `../../engineering/DG-Vocal-Up-3x/PRESET.md`.

## How to use (new song on Pack 1)
1. Copy this folder's template (MIDI + build script + stems as reference).
2. Write the new line in F minor, 150 BPM, TV-size form (or a stated
   variation — say what changed and why).
3. Render the vocal with Singer 1 RAW, shape + mix with Singer 1 MIXED.
4. Mix to the house spine. Gate the same way (window RMS, presence band,
   LUFS/true peak). Save the new song's renders + a short note on what
   branched from Pack 1.

## Branching
Producer Pack 2 / 3 get their OWN folders with their OWN reference blend,
tempo/key, palette, and personality — built the same way (template + doc +
beat template + proof). Never overwrite Pack 1. When a Pack 2 song proves
itself on a real track, it flips to READY the same way this one did.
