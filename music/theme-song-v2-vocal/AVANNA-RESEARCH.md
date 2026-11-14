# AVANNA RESEARCH — Dream Girl Theme Song Vocal Layer (v2)
Owner order 2026-11-13 ~13:34 CT. Workdir: ~/workspace/_dreamgirl-theme-vocal-avanna-20261113/

## 1. WHAT AVANNA IS (verified, not guessed)

- **AVANNA** is an English female VOCALOID3 voicebank by **Zero-G Limited**,
  released **December 22, 2012** (Japan April 2013). The only English female
  VOCALOID3 Zero-G ever released, and the only Zero-G VOCALOID3 at all.
- **Voice provider:** an Irish female singer named **Rachel** (last name
  private). Celtic-style singer by design.
- **Sound:** "a soft voice with a clear and sweet vocal" — improved consonants
  over past English vocals. Clear, powerful, natural-sounding for a Vocaloid;
  much more realistic than Zero-G's earlier English voices.
- **Concept:** originally designed as an **elf** (fantasy theme); Yamaha asked
  for a redesign to anime style. She is 18, of Irish descent, four-leaf-clover
  motif, drawn by AkiGlancy.
- **Optimum range:** D2–G4 (per the v1 LYRICS.md note). The v1 guide melody
  (F4–F5) sits above it — a real Avanna take sings it **one octave down**
  (F3–F4), which is what v2 does.
- **Most notable use:** Porter Robinson's *Worlds* album ("Sad Machine" and
  others) — the sound most people know Avanna from.
- **Why she matters to this song:** Yameii Online's viral **"Baby My Phone"**
  voice **IS Avanna** (confirmed 2025-11-03). Yameii's sound — the sound the
  owner pointed at — is Avanna's voice. 213 songs on the Vocaloid wiki.
- **Sources:** vocaloid.fandom.com/wiki/AVANNA, en.wikipedia.org/wiki/Vocaloid_3,
  Instagram reel 2025-11-03 (Yameii/Avanna explainer).

## 2. HOW VOCALOID SYNTHESIS WORKS (what makes it sound like Avanna)

- A Vocaloid voicebank is a library of recorded **phoneme samples** from the
  voice provider, cut into diphones/triphones and mapped to pitch.
- The engine takes **notes + lyrics** (phonemes), stretches/compresses the
  samples to the note pitch and length, crossfades them, and applies:
  - **GEN/CHA (Character/formant):** shifts the spectral envelope (vocal-tract
    size) independently of pitch. Positive in Vocaloid 5 shrinks the tract
    (feminine/cute); negative masculinises. Avanna's V5 settings: **CHA +25
    to +45**.
  - **EXC (Exciter):** brightness/clearness, **+35 to +50** for Avanna.
  - **AIR/BRE (breathiness):** **+15 to +25**.
  - **MOU (mouth/opening):** **+20 to +40** (keeps fast rap vowels unmuffled).
  - **VEL (velocity):** consonant SPEED, not volume. Avanna was recorded for
    slow folk, so default consonants drag at 140–160 BPM trap; **VEL 95–115**
    puts syllables on the 16th-note grid.
  - **Pitch transition / vibrato:** down to **0–10%**, or Robot Voice for
    stair-step cyber jumps (the Yameii/Deko sound).
- **The key insight (owner's own rule, from the 20-DSP doc):** change the
  vocal-tract anatomy BEFORE musical pitch. Pitching a voice up 12 semitones
  with no formant move stretches the tract and gives chipmunk. Formant first,
  pitch second, only +3 to +7 semitones of pitch after the formant lock.
- **No double-formant:** if CHA is already +25–45 inside Vocaloid, OMIT
  external formant shifters on the Avanna bus. Formant inside + formant
  outside = tract shrunk twice = back to chipmunk. One formant stage per bus.

## 3. HOW YAMEII AND DEKO USE IT (owner's own teardown, 2026-10-28)

Source: `~/workspace/your_files/music-pullin/repo-files/show/production/
tooling/music-wave/VOCAL-CHAIN-DIGITAL-FAIRY-YAMEII-DEKO-20DSP.md`
(full 20-module DSP spec + builder directive; read it for the numbers).

- **Digital Fairy human chain (FL Studio):** (1) formant shift +3.5–5.5 st
  (pitch 0.0); (2) air layer — high-shelf 6–10 kHz + slapback 50–70 ms;
  (3) robotic clamp — Auto-Tune retune speed 0, humanize 0, locked to key;
  (4) glitch sheen — OTT 15–20%, light bitcrush. Recording rule: soft high
  head-voice / near-whisper / falsetto-adjacent hum. Do NOT belt.
- **Deko dual bus:** Insert 10 = AVANNA/YAMEII bus (HPF 150 Hz, Auto-Tune
  EFX+ Soprano speed 0, OTT 20%, Fresh Air +5, Soothe2, reverb/delay send
  ~15% wet). Insert 11 = human digi bus (de-noise, Auto-Tune, Little
  AlterBoy formant +2.0–3.5, limiter, OTT 15%, vocoder parallel 10%).
  Insert 12 = vocal master glue (smart:comp + smart:EQ sidechained to beat).
- **Vocaloid 5 + Avanna official path:** Editor first, Avanna V3 second,
  Vocaloid Authorizer with the owner's authorisation. Owner authorised
  2026-10-28 to unlock Avanna via the OFFICIAL path only. No serial, key,
  or patcher is recorded anywhere — and this lane does not need one, because
  v2 is built on free equivalents (below).
- **House master spine:** -14 LUFS / -1 dBTP (locked; the -7 to -9 LUFS in
  the commercial mastering benchmark is NOT the house target).

## 4. THE OWNER'S OWN AVANNA WORK (found, in his repos)

`~/workspace/your_files/music-pullin/` (pulled 2026-10-29 from Mochiichao):

- **`avanna_style.py`** — WORLD vocoder (pyworld) transform of Mars's own
  voice: F0 x1.682 (+9 semitones), formant shift same ratio, breathiness
  x0.5. Target: neptune-babii median ~350 Hz from Mars raw ~210 Hz. No
  AVANNA voicebank used, copied, or shipped. **PROVEN on this VM
  2026-11-13** (test tone -> Avanna transform, 2.00s out).
- **`avanna_style_autotune_v7.py`** — WORLD + smooth autotune: pitch x2.73
  (code; docstring says 2.0), formant x1.5 (code; docstring says 1.4), snap
  to D major, 55 ms glide, unvoiced-gap interpolation, breathiness x0.5.
- **`build_vocal_mix_v19.sh`** — full vocal mix chain, v19 (19 iterations):
  rubberband autotune + two-pass feminine shift (pitch x2.8, formants x1.4),
  lead HP 150, mud cuts, EQ boosts 3k/5k/8k/12k, de-esser, compressor,
  Haas widening, chorus, dotted-eighth delay 321 ms, sidechain ducking,
  limiter 0.89.
- **`reverse_engineer.py`** — measures a reference song -> JSON preset
  (pitch ratio to 350 Hz AVANNA/neptune target, formant ratio, autotune
  key/glide, vocal/title balance, delay, God-Particle-style bus amount).
- **`rubberband_autotune_v1.py`** — rubberband note-segment autotune.
- **20-DSP vocal chain spec** (see §3) + music-wave stack (custom_dsp.py,
  digital_fairy_chain.py, pedalboard_chain.py, 20-DSP vocal-chain spec).
- **GitHub code search:** NO "Avanna" hits in mhvnsnt repos; "Vocaloid" hit
  is VMD dance data (not vocal synth); "DiffSinger" hit is the TRIPPEDD
  audit listing `tools/diffsinger/` in the archived tools folder
  (tools-archive-2026-10-31, mhvnsnt/western-heart).
- **The owner's pipeline IS the Avanna sound.** v2 runs the DiffSinger vocal
  through it (see §6).

## 5. FREE EQUIVALENTS — WHAT WAS PULLED IN (and what was ruled out)

### Ruled out: Synthesizer V Studio Basic + Eleanor Forte Lite
- As of **November 2026, Dreamtonics no longer offers Synthesizer V Studio
  Basic for free** — only a 14-day Studio 2 Pro trial; trial voices 7-day,
  40 notes per note group, **no audio export with trial voices**, needs a
  Dreamtonics account + internet. The v1 lane's recommendation is STALE.
  Eleanor Forte Lite (free, monopitch, English, female) still exists but
  needs the Studio 1 editor, which is no longer offered. NOT used.

### Ruled out: real Avanna voicebank
- Commercial (Zero-G Vocaloid 3). Not obtainable free, not in his repos, no
  installer or serial on hand. The owner is authorised to unlock it via the
  official path (2026-10-28), but that needs the Vocaloid 5 Editor + Avanna
  V3 installer + Authorizer on a Mac/PC seat — not this VM, not this lane.
  Stated plainly: **if a real Avanna take is ever wanted, that is the path.**
  v2 does not fake it.

### CHOSEN: OpenUtau + DiffSinger (free, open, no limits)
- **OpenUtau** — free, open-source (MIT), Windows/macOS/Linux, no time
  limit, no account, works offline. The open-source successor to UTAU.
  Supports DiffSinger (neural), UTAU voicebanks, ENUNU. Phonemizers for
  English, Japanese, Chinese, Korean, Russian, and more.
- **DiffSinger** — free, open-source neural singing synthesis (OpenVPI).
  Acoustic model (ONNX) + vocoder (nsf_hifigan). Community voicebanks.
- **Engine used here:** `lilypond-music-agents-skill` `sing.py` — a Python
  DiffSinger driver (onnxruntime, no GUI, no .NET build) that renders a
  score (notes + lyrics) through a DiffSinger voicebank's ONNX models.
  Proven with TIGER v102, CANARY v106, TRITON v106, LIEE MM 2.8.
  (Source: github.com/SteliosRapt/Lilypond-music-agents-skill, cloned to
  `lilypond-skill/` in this workdir.)
- **Why not the OpenUtau GUI/CLI:** the GUI needs a display; the headless
  OpenUtau-CLI fork needs a .NET SDK build (~3 GB disk, ~3 GB RAM) — too
  heavy for this VM's 2.4 GB available RAM. The Python driver is lighter
  and proven. (OpenUtau-CLI remains Plan B.)

### Voicebank: LIEE : Immortal Idol MM 2.8 (female, English)
- **LIEE** (理詠) — voice provider julieraptor. Female-presenting
  (nonbinary female, 22+). Recorded in Japanese, English, Tagalog, Spanish;
  2+ hours of data, studio-treated. Voice type: "slightly nasal, operatic,
  powerful" — close to Avanna's clear/powerful character.
- **MM 2.8** — 609,269,753 bytes (GitHub release, julieraptor/
  DIFFSINGER-LIEE-Immortal-Idol, tag MM2.8). Ships its own vocoder
  (`dsvocoder/`), a real `dsvariance` model, 18 language dictionaries,
  DIFFS EN phonemizer. GENC (gender curve) 5–15 for the intended tone;
  BERRY mode is a cute high-pitched soft voice.
- **Why LIEE over the others:** CANARY is MALE (JAE-03, baritone) — checked
  and ruled out. TIGER is male. Miyo AI / Xiao Meihua is female (EN/JA/ZH,
  ~65 min, tigermeat) but the download is via a carrd page with no direct
  link found. Lewisia is female (soft, gentle, 12 languages) but the
  download is a Google Drive link. LIEE has a direct GitHub release
  download AND is proven with the Python driver ("sings and times
  correctly"). Smallest practical path.
- **License note:** most English DiffSinger banks are non-commercial; read
  the bank's terms before publishing anything made with it. v2 is a draft
  for the owner to judge, not a commercial release. The bank is not
  redistributed here — only the rendered vocal is staged.

## 6. HOW v2 IS BUILT (the combine)

1. **Melody:** the v1 VOCAL score (build_theme.py), transposed **down one
   octave** into Avanna's range (F4–F5 -> F3–F4, MIDI 65–77 -> 53–65).
   Same notes, same timing, same hit points (SYNC-MAP.md).
2. **Singing:** LIEE (DiffSinger) sings the draft lyrics — EN line first
   (English phonemizer), JP line second (Japanese dictionary, same melody).
   Rendered in chunks for RAM safety, stitched to one vocal stem.
3. **Avanna shaping (the owner's pipeline):** the DiffSinger vocal runs
   through `avanna_style_autotune_v7.py` (WORLD + smooth autotune, D major
   snap, 55 ms glide, formant shift) — the owner's own Avanna transform —
   then through the v19 mix chain (HP 150, mud cuts, EQ boosts, de-esser,
   compressor, Haas widening, chorus, dotted-eighth delay 321 ms,
   sidechain ducking, limiter 0.89), adapted to the v2 song's tempo/key.
   **No double-formant:** the DiffSinger vocal gets ONE formant stage
   (the WORLD transform), per the owner's combined rule.
4. **Mix:** the Avanna-style vocal layer is mixed **ON TOP of the locked v1
   instrumental** (untouched — v1 lives on branch music/theme-song-v1,
   commit 7dc5162). The v1 vocal guide synth stays in the mix as part of
   the instrumental, per the owner's lock. The new vocal sits above it.
   Master: -14 LUFS / -1 dBTP house spine.
5. **Deliver:** v2 audio (WAV + MP3) + intro video with the vocal version,
   staged on branch `music/theme-song-v2-vocal`, NO MERGE.

## 7. HOW CLOSE TO AVANNA (honest assessment)

- The v2 vocal is **LIEE (DiffSinger) shaped by the owner's Avanna
  pipeline** — it is NOT Avanna's voicebank, and it is NOT presented as
  Avanna singing. What it is: a real female English neural singing voice,
  tuned and processed with the exact chain the owner built to sound like
  Avanna (formant-first, zero-speed autotune snap, OTT/air/soothe,
  Deko dual-bus glue).
- **Closest points:** female English voice, clear/powerful operatic tone,
  Avanna-range pitch (F3–F4), Avanna-style tuning (stair-step snap,
  55 ms glide), Avanna-style mix (HP 150, OTT, air, delay, sidechain).
- **Furthest points:** LIEE's timbre is her own (slightly nasal, operatic)
  — not Rachel's Celtic soft voice; no Avanna phoneme samples are used;
  the DiffSinger model has its own expressive habits (dspitch/dsvariance).
- **The test render is the proof:** a short vocal test is rendered first
  and judged on its own before the full song is built. If the test does
  not sound close, the chain is adjusted (voice mode, GENC, formant ratio,
  autotune glide) — not faked.
- **If a real Avanna take is wanted later:** Vocaloid 5 Editor + Avanna V3
  + Vocaloid Authorizer (official path, owner's authorisation 2026-10-28)
  on a Mac/PC seat. That is the only way to get Avanna's actual voice.
