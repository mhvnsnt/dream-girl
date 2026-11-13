# Dream Girl theme song v2 — AVANNA-style vocal layer

**Version:** v2 (vocal) — built ON TOP of the locked v1 instrumental.
**v1 is untouched.** The v1 mix (dream-girl-theme-v1.wav, 99.6s) is the instrumental
bed, including its formant vocal-guide synth as part of the instrumental. The
v2 vocal layer is added on top; nothing in v1 was modified.

## What you hear

- **Vocal synth:** LIEE: Immortal Idol MM 2.8 (DiffSinger, free, MIT) driven by
  OpenUtau-compatible `sing.py` (lilypond-music-agents-skill) on CPU.
  LIEE is a female-presenting voice (English/Japanese/Tagalog/Spanish),
  "slightly nasal, operatic, powerful" — the closest free voice to Avanna's
  clear, powerful character that we could actually obtain and run.
- **Avanna shaping (owner's pipeline):** the vocal is run through an adaptation
  of the owner's `avanna_style_autotune_v7.py` (WORLD vocoder + smooth
  autotune). Because LIEE already sings on-pitch, the adaptation uses NO
  pitch shift (v7's x2.73 was for Mars's low voice), a gentle formant
  brightening x1.2 (v7 used x1.5 on a male voice), autotune snap to
  **F natural minor** (the song's key; v7 used D major), 55 ms glide,
  breathiness x0.5. ONE formant stage only — the mix chain does no second
  formant shift.
- **Mix (owner's v19 chain, adapted):** HP 150 Hz, mud cut, EQ boosts
  3k/5k/8k/12k, de-esser, compressor, chorus, dotted-eighth delay 300 ms
  at 150 BPM, Haas widening, limiter 0.89. No autotune/pitch/formant in
  the mix (already done upstream).
- **Final mix:** v1 instrumental + vocal layer (vocal at 0.8), loudnorm
  -14 LUFS / -1 dBTP. Verified: v1 RMS 0.0496 -> v2 RMS 0.0961; the
  vocal is clearly present on top (v2-v1 hook diff RMS 0.0636).

## How close to Avanna? (honest)

- This is **NOT Avanna's actual voicebank.** Avanna is a commercial
  Zero-G VOCALOID3 voicebank; it is obtainable only through the official
  Vocaloid 5 Editor + Avanna V3 + Authorizer path on a Mac/PC seat
  (see AVANNA-RESEARCH.md). No Avanna voicebank, serial, or patcher is
  used or shipped here, and none was found in the owner's repos.
- What this IS: a real neural singing synth (DiffSinger/LIEE) singing
  the actual melody and lyrics, shaped with the owner's own Avanna-style
  WORLD + autotune pipeline toward Avanna's bright, clear, powerful
  character. It is the closest free path that actually renders a real
  singing vocal. Judge it by ear — the test render (hook) and the full
  v2 mix are the proof.
- **Synthesizer V Studio Basic is no longer free** (as of November 2026
  it is a 14-day Pro trial only, and trial voices cannot export audio),
  so the earlier SynthV recommendation is stale. OpenUtau + DiffSinger
  is the working free path.

## Lyrics (EN — sung in this version)

From LYRICS.md (draft, canon-centered: diary, pink, B&W manga into color,
Tammy, Janae's buckles, Quezada's guardians, Neptune blue). The owner
writes his own English version after hearing this, then they work on
making it rhyme/work in Japanese "in a song way." Language (EN / JP /
mix) is undecided until he hears it.

The JP line is also built (dream-girl-theme-v2-vocals.json, line 2, 139
notes) and will be rendered the same way as a separate vocal stem.

## Files

- `dream-girl-theme-v2-vocal.wav` — final v2 mix, 99.6s stereo, 44.1kHz 16-bit.
- `dream-girl-theme-v2-vocal.mp3` — final v2 mix, 320 kbps.
- `dream-girl-intro-v2-with-vocal.mp4` — intro video with the v2 vocal
  (in the GitHub Release, not the repo — 66 MB).
- Vocal stems (in the GitHub Release): `vocal-en-liee-raw.wav` (stitched
  DiffSinger output), `vocal-en-liee-avanna.wav` (Avanna-shaped),
  `vocal-en-mixed.wav` (mixed vocal layer).
- `AVANNA-RESEARCH.md` — the full research note.
- `dream-girl-theme-v2-vocals.json` — the 189-note vocal score (EN line
  179 notes + JP line 139 notes, F3–F4).

## Still open

- Real Avanna voicebank path (Vocaloid 5 + Avanna V3, official install,
  Mac/PC seat) — only if the owner ever wants Avanna's actual voice.
  Nothing faked here.
- JP line render (same section pipeline, in progress after EN).
- Owner's own English lyrics (he writes them after hearing v2), then
  the Japanese rhyme work. Language call (EN / JP / mix) after he hears it.
- Owner judges v2 first. NO MERGE until he says so.
