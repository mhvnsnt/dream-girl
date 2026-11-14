# RESEARCH — Industry-standard vocal-up / vocal-forward mixing
Date: 2026-11-13. Task: v2.1 vocal-up remix of "dream girl (diary in pink)".
Owner's warning: do NOT just triple the vocal gain — that drowns the beat.

## Sources consulted
1. audiospectra.net — "Make Space for Vocals: Pro Mix Techniques"
   https://audiospectra.net/how-to-make-space-for-vocals-in-a-mix/
2. audiospectra.net — "How to Mix Vocals on a Mastered Instrumental"
   https://audiospectra.net/mixing-vocals-on-mastered-instrumental/
3. sounds.f8ware.com — "Mixing Vocals" (typical vocal chain, carve space, ride vocal)
   https://sounds.f8ware.com/mp_vocal_mixing.html
4. studioroscue.net — "Why Your Vocal Sounds Good Soloed but Disappears Under the Beat"
   https://www.studiorescue.net/blog/why-vocals-sound-good-soloed-but-disappear-in-the-beat/
5. musicbymattie.com — "How Loud Should Vocals Be? I Measured 3,054 Hit Songs"
   https://musicbymattie.com/blog/how-loud-should-vocals-be
6. thevocalmarket.com — "Mix Vocals for Streaming: LUFS & Loudness Guide 2026"
   https://thevocalmarket.com/blogs/how-to/how-to-mix-vocals-for-streaming-lufs-loudness-2026
7. Owner's own 20-DSP doc: repo-files/show/production/tooling/music-wave/VOCAL-CHAIN-DIGITAL-FAIRY-YAMEII-DEKO-20DSP.md
   (§D sidechain ducking EQ, Soothe2, Deko dual bus, house spine -14 LUFS / -1 dBTP)

## Findings (consensus across sources + owner's doc)

### 1. The answer is almost never more volume — it is making room
- "So you do, and now the vocal is too loud and still not clear. The answer is
  almost never more volume. It is making room." (audiospectra)
- "Turning the vocal up instead of clearing room... makes the vocal louder, not
  clearer, and throws off the whole balance." / "A loud but buried vocal is
  almost always a masking problem, not a level problem." (audiospectra)
- "Turning the vocal up makes it louder without making it clearer." (studiorescue)
- The owner's warning (don't just triple the gain) is exactly this consensus.

### 2. How loud SHOULD the vocal be? (measured, not guessed)
- 3,054 Billboard hits, vocal-vs-instrumental measured ONLY while the vocal
  sings (musicbymattie): **Pop median -0.7 dB** (middle 50%: -2.1 to +1.0 dB);
  all-genre median -0.4 dB. The vocal is basically LEVEL with the track.
- In the vocal's own band (200 Hz–5 kHz), every genre puts the vocal **~+4 dB
  above the track** (96% of hits). The vocal wins its own frequency lane.
- The Vocal Market (2026 streaming guide): lead vocal 3–6 dB above the loudest
  instrument on average; lead vocal momentary -10 to -8 LUFS when the full mix
  is at -14 LUFS; true peak below -1 dBTP.
- **Target for v2.1: vocal ~0 dB relative to the instrumental overall while
  singing, and ~+4 dB in the 2–5 kHz presence band.** That is the pop/anime-OP
  window, measured from real hits — not a guess.

### 3. The technique stack (what the pros actually do, in order)
(a) **EQ carving on the instrumental** — cut 2–5 kHz (presence range) and
    ~250 Hz (mud) on competing parts so the vocal owns its lane. Start -1.5
    to -3 dB, wide (1.5–2 octaves). "Small and wide is better than deep and
    narrow."
(b) **Dynamic EQ / sidechain ducking** — the same cut, but ONLY while the vocal
    sings, keyed from the vocal. "Dip the competition only while the vocal is
    singing, then let it return." Typical: 1–3 dB dip at 1.5–3.5 kHz
    (TrackSpacer / Neutron Unmask / manual dynamic EQ). Static cuts thin the
    instruments in the gaps; dynamic keeps them full.
    Owner's doc specifies this exactly: "Sidechain Ducking EQ — TrackSpacer 2.5 /
    smart:EQ 4 — 32-band spectral masking analyzer, inverted 1:1 dynamic EQ on
    beat bus, Mid/center only" + "Soothe median-floor notch 2–9 kHz" +
    "ducking EQ inverted envelope on Mid/center of beat bus only (stereo width
    intact)."
(c) **Vocal presence/air boost** — gentle lift in 2–5 kHz for presence + air
    above 8 kHz so the words cut through a dense beat.
(d) **Parallel (New York) compression on the vocal** — a heavily compressed
    copy blended under the dry vocal. Raises quiet words and phrase ends,
    adds density and perceived loudness WITHOUT raising peaks. Standard
    vocal-chain practice (two compressors each doing a little sound smoother
    than one working hard).
(e) **Saturation / harmonics** — a little saturation keeps the vocal present
    without raising the fader (adds harmonics the ear reads as loudness).
    Optional; used only if the gate says the vocal still isn't cutting.
(f) **Ducked delay/reverb** — duck the delay/reverb returns from the dry vocal
    by 4–6 dB so echoes don't wash over lyrics; they bloom in the gaps.
    (Already partly handled: v2's delay send is low at 18% wet.)
(g) **Loudness target** — -14 LUFS integrated / -1 dBTP true peak (streaming
    standard AND the owner's locked house spine). Do NOT master louder to
    compensate for a buried vocal.

### 4. What v2.1 does (the chosen combination, and why)
The measured problem (see MEASUREMENTS.md):
- EN vocal sits ~15–16 dB BELOW the instrumental while singing (hook -14.7 dB,
  chorus -15.8 to -16.1 dB). Pop target is ~0 dB. Gap ≈ 15 dB.
- JP vocal sits ~33 dB below in the hook and ~46–50 dB below in the choruses
  (render-level defect: the JP DiffSinger sections rendered 17–42 dB quieter
  than EN per section). JP must be normalized to EN's level FIRST — no mix
  move fixes a 40 dB source gap.
The stack, and what each move contributes (presence-band prominence while singing):
1. **JP only: per-section gain normalization** (+17 to +42 dB per section,
   measured from the raw section RMS table) + peak limiting, then re-run the
   proven Avanna shape + v2 mix chain. Restores the JP vocal to EN's level.
   This is a source repair, not a mix choice.
2. **Vocal gain +6 dB** (2.0x amplitude — NOT 3x). Closes ~6 dB of the 15 dB gap.
3. **Parallel compression on the vocal bus** (4:1, -24 dB threshold, blended
   ~-6 dB under dry). Adds ~3–4 dB perceived density/loudness, lifts quiet
   words, no peak increase.
4. **Vocal presence lift +2 dB at 3 kHz** (wide). Adds ~2 dB in the band that
   matters most for intelligibility.
5. **Dynamic presence-band ducking on the instrumental** (ffmpeg acrossover
   2 kHz / 5 kHz; sidechaincompress on the 2–5 kHz band keyed by the vocal
   bus, ratio 2, ~2–3 dB max gain reduction, attack 5 ms, release 150 ms).
   Adds ~2–3 dB vocal prominence in-band ONLY while singing; the beat
   returns to full in the gaps. Low end / drums / bass untouched.
6. **Final loudnorm -14 LUFS / -1 dBTP** (dual-pass, house spine).
Total presence-band vocal prominence gain while singing: ~+13–15 dB
(6 gain + 3–4 density + 2 lift + 2–3 duck) — which lands the vocal at ~0 dB
relative overall and ~+4 dB in-band, i.e. the measured pop window. The
instrumental only drops 2–3 dB in one band while the vocal sings, so the beat
stays clearly audible. No fader is tripled anywhere.

## What was REJECTED (and why)
- Vocal gain x3 (+9.5 dB) alone: owner's explicit warning; sources agree it
  makes the vocal loud AND unclear and drowns the beat.
- Static deep carve only (-6 dB at 3 kHz on the instrumental): thins the
  instrumental even in vocal gaps; the dynamic duck does the same job only
  when needed.
- Mastering louder than -14 LUFS to compensate: streaming normalizes it away;
  house spine is locked at -14 / -1 dBTP.
- Re-rendering the JP line from scratch (~2 h): too slow for this fix; the
  per-section gain normalization restores the rendered content, which is real.
