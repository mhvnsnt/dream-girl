# DREAM GIRL THEME SONG — INVENTORY v1
## What exists in the owner's repos / workspace, what was used, what was pulled in

## 1. OWNER'S MUSIC MATERIAL (found, verified)
### Local workspace
- `~/workspace/_music-sound-production-20261112/REPORT.md` — deep anime-music
  research (leitmotifs, composers Hisaishi/Sawano/Kajiura/Kanno/Hayashi,
  spotting sessions, stems delivery, Dream Girl character themes). USED as
  the research foundation for this song (leitmotif-per-character, spotting
  to the konte, stems delivery).
- `~/workspace/audio-libs/` — drums (`beat_92bpm.wav`, `make_beat.py`),
  samples (ambience/drums/loops/sfx), soundfonts (EMPTY), mastering
  (`master.sh`), notes (ambient-generators, musescore, sfx-sources),
  game (GAME-AUDIO-GUIDE.md, music/sfx/voice). NOTED — no samples from
  here were used in v1 (the song is fully synthesized); the dirs are the
  home for future sample-based layers.
- `~/workspace/pocket-studio-v2/` — LIBRARIES.md (Howler.js 2.2.3 audio
  engine, Plyr 3.7.8 player), EP02-STEMS-INVENTORY.md (Wizard Gang EP02
  dialogue stems). NOTED — the stem-delivery pattern from EP02 was
  followed here (7 stems). Howler/Plyr are the playback stack for the
  phone, not the production stack.
- `~/workspace/_anime-studio-stack-20261112/sound/tools/` — LMMS 1.2.2,
  MuseScore 4.7.7, Audacity 4.0.2 (AppImages + run scripts). PRESENT.
  LMMS headless render was NOT used for v1 (fragile on this VM);
  the song was rendered by the Python DSP engine below. LMMS/MuseScore
  remain available for v2 (the MIDI file drops straight into LMMS).
- `~/workspace/audio-gen/`, `~/workspace/music-puller.py` (Incompetech/
  Kenney/Tallbeard CC0/CC-BY puller) — noted, not needed for v1.

### GitHub (mhvnsnt/*, verified via `gh repo list`)
- Music-related repos: God-Molecule-Show-Studio, TRIPPEDD-Production-
  studios-, ontology-mixer, pocket-studio, wizard-gang-storage,
  drive-storage, wizard-gang-voice-pipe (Chatterbox TTS on GitHub
  Actions — speech, not singing; not used for this song).
- `gh search` for "avanna" across GitHub: NOTHING found.

### AVANNA — verdict
- AVANNA (Zero-G Vocaloid 3, female English) is a COMMERCIAL voicebank.
  It is NOT obtainable free, and no Avanna/Vocaloid material was found
  in the owner's repos or the likely local music dirs. The full-workspace
  recursive grep was killed early (too slow on 120GB), so this is a
  checked-likely-places negative, not a proven whole-disk negative.
- The v1 vocal is a FORMANT VOCAL GUIDE (synth lead with vibrato +
  portamento + vowel formants), NOT Avanna. It is labeled as a guide
  everywhere. It is NEVER presented as Avanna singing.

## 2. TOOLS PULLED IN FOR THIS BUILD (all free, no purchase, no sign-in)
- **Python DSP synthesis engine** (`build_theme.py`, written for this
  song, in the workdir): 808 kick/snare/clap/hats, 808 sub bass, detuned-
  saw pads, pluck lead, additive piano, formant vocal guide, risers,
  impacts, sparkles, Schroeder-style reverb (FFT convolution), Haas
  stereo widening, soft-clip + normalize master. numpy/scipy + ffmpeg
  only — both already installed.
- **Pure-Python SMF MIDI writer** (in `build_theme.py`): format-1 MIDI,
  8 tracks (conductor, vocal EN, vocal JP, chords, 808 bass, drums GM,
  piano, arp), lyric events per note.
- **ffmpeg 8.1.2** (already installed): MP3 320k encode, AAC mux with
  the intro video.
- **DiffSinger** (open-source neural singing): CHECKED, NOT USED.
  Official models are Chinese (PopCS/Opencpop); no verified English
  model was found. Needs PyTorch + model downloads + a Chinese phoneme
  pipeline for English — not viable for this pass.
- **Synthesizer V Studio Basic + Eleanor Forte Lite** (free, real vocal
  synth, English): NOT attempted in this pass (headless render on this
  VM unproven, timeboxed out after the instrumental was built). This is
  the RECOMMENDED next step for a real sung vocal once the owner locks
  his lyrics — free, no account, no card.

## 3. DELIVERABLES (workdir `~/workspace/_dreamgirl-theme-song-20261113/`)
- `dream-girl-theme-v1.wav` — 99.60s, 44.1kHz 16-bit stereo, 17,569,484 B,
  sha256 1b4c8c7b989cc488be94a8f94353c8807b55d626215b4087c93c5995babab642
- `dream-girl-theme-v1.mp3` — 320k, 3,986,329 B,
  sha256 b6cf27b938bcf6ff6b4d64b0af2306db6630d71c1f866b193eae084db852dc51
- `dream-girl-intro-v1-with-theme.mp4` — intro video (untouched, stream
  copy) + theme (AAC 192k), 99.6s, 1280x1280, 66,610,574 B,
  sha256 ea2564f2dd5ccfad53ce527460930eeeaca3d49e90ae6d732021edb11624d31f
- `dream-girl-theme-v1.mid` — 8-track MIDI, 21,023 B (EN + JP vocal,
  chords, bass, drums, piano, arp)
- `stems/` — 7 mono WAV stems (drums, bass, pads, piano, arp,
  vocal_guide, fx), 8,784,764 B each
- `build_theme.py` — the full composition + synthesis + MIDI source
- `ANIME-OP-RESEARCH.md`, `LYRICS.md`, `SYNC-MAP.md`, `INVENTORY.md`,
  `CHECKPOINT.md`
