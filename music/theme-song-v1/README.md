# DREAM GIRL THEME SONG v1 — "dream girl (diary in pink)"

**Status: DRAFT — owner judges first. NO MERGE until he says so.**

150 BPM, F minor, TV-size 99.6s, built for the approved season one intro
(`dream-girl-intro-v1.mp4`, 99.625s). Style: deko + YAMEII hyperpop/trap ×
ITSOKTOCRY alt-rap swagger × "neptune babii" dreamy blue, mixed into the
Dream Girl diary/pink Sailor Moon vibe. Lyrics centered on Dream Girl
canon (diary, pink, B&W manga into color, Tammy, Janae's buckles,
Quezada's guardians, Neptune blue).

## Files
- `dream-girl-theme-v1.wav` — full song, 99.60s, 44.1kHz 16-bit stereo.
  sha256 `1b4c8c7b989cc488be94a8f94353c8807b55d626215b4087c93c5995babab642`
- `dream-girl-theme-v1.mp3` — 320k.
  sha256 `b6cf27b938bcf6ff6b4d64b0af2306db6630d71c1f866b193eae084db852dc51`
- `dream-girl-intro-v1-with-theme.mp4` — approved intro video (untouched)
  + theme song (AAC 192k), 99.6s, 1280×1280.
  sha256 `ea2564f2dd5ccfad53ce527460930eeeaca3d49e90ae6d732021edb11624d31f`
- `dream-girl-theme-v1.mid` — 8-track MIDI (vocal EN, vocal JP, chords,
  808 bass, drums GM, piano, arp) with lyric events. Drops into LMMS.
- `build_theme.py` — the full composition + synthesis + MIDI source.
  Pure-Python DSP (numpy/scipy), no samples, no paid tools.
- `LYRICS.md` — English + Japanese draft lyrics (with romaji).
- `SYNC-MAP.md` — section → intro segment timestamps + hit points.
- `ANIME-OP-RESEARCH.md` — anime OP structure, Deko/Yameii, the three
  reference songs, Japanese/English OP language practice.
- `INVENTORY.md` — owner's music material found/used, tools pulled in,
  Avanna verdict.
- `CHECKPOINT.md` — build log.

## Stems
7 mono WAV stems (drums, bass, pads, piano, arp, vocal_guide, fx) are in
the GitHub Release `theme-song-v1` on this repo (too big to sit in the
commit alongside the video).

## Vocal — READ THIS
The v1 vocal is a **FORMANT VOCAL GUIDE** (synth lead with vibrato,
portamento, vowel formants). It sings the draft melody so the owner can
hear the song's shape. **It is NOT Avanna.** AVANNA's voicebank is
commercial (Zero-G Vocaloid 3) and not obtainable free; no Avanna
material was found in the owner's repos. A real sung vocal (Avanna /
SynthV Basic + Eleanor Forte Lite, free) comes once the owner locks his
lyrics — the vocal WILL be re-synthesized with his lyrics anyway.

## Lyrics — DRAFT
The English + Japanese lyrics here are placeholders to show the song's
shape. The owner writes his OWN English version after hearing this;
then the lyrics get worked into Japanese (rhyme + syllable fit, in a
song way). Language (English / Japanese / mix) is UNDECIDED.

## Verification (v1)
- Duration exactly 99.60s; peak −1 dBFS; no silent windows.
- Dynamic arc verified per bar: hook ~0.05 → verses ~0.07 →
  pre-chorus ~0.06 → chorus ~0.08 (loudest) → break ~0.04 →
  bridge ~0.07 → final chorus ~0.08 → outro ~0.047.
- Vocal guide present in every vocal section (hook/verse/chorus/
  bridge/final/outro); harmony a fifth above in the choruses.
- Muxed video: 1280×1280, 24fps, h264 (stream copy) + AAC, 99.6s.
