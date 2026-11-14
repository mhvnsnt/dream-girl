# DG-Vocal-Chain-v2 — the Singer 1 mix chain (shaping + mix, no vocal-up)
Status: READY — proven on "dream girl (diary in pink)" v2. Owner order 2026-11-13 ~21:17 CT.

## What this is
The engineering preset for the Singer 1 voice: Avanna shaping + the v2 mix
chain. This is the chain WITHOUT the vocal-up stack (that is its own preset:
`../DG-Vocal-Up-3x/` / `../DG-Vocal-Up-2x/`). Use this preset when the vocal
needs to sit in a mix at v2 level; add the vocal-up preset when the vocal
needs to cut through at 2x/3x level.

## Chain (exact settings — scripts in this folder)
### Stage 1 — shaping (`avanna_shape_liee.py`)
- Formant ×1.2, pitch ×1.0 (no shift), autotune snap to F natural minor,
  55 ms glide, breathiness ×0.5, unvoiced gaps <200 ms interpolated.
- ONE formant stage only. Never add a second one downstream.
### Stage 2 — mix (`mix_vocal_v2.sh`, ffmpeg)
- HP 150 Hz; mud cut 300 Hz −3 dB; EQ +3 @ 3 kHz, +2 @ 5 kHz, +2 @ 8 kHz,
  +3 @ 12 kHz; de-esser 6.5 kHz −2 dB.
- Compressor −18 dB / 3:1, attack 10 ms, release 100 ms.
- Chorus; dotted-eighth delay 300 ms @ 150 BPM, 18% wet; aecho 60|120 ms;
  Haas widening (side gain 0.9); limiter 0.89.
- Usage: `./mix_vocal_v2.sh <avanna-shaped-vocal.wav> <out-mixed-vocal.wav>`

## Proven on
- `vocal-en-mixed.wav` (100.78 s stereo) — the v2 vocal. v2 full mix
  `dream-girl-theme-v2-vocal.mp3` (branch `music/theme-song-v2-vocal`).
  v2 gate: vocal ~15–16 dB below the instrumental while singing (hook
  −14.7 dB) — that is WHY the vocal-up preset exists. This chain alone
  does not fix a buried vocal; it shapes and mixes it.
- Reference chain home: the owner's 20-DSP doc
  `show/production/tooling/music-wave/VOCAL-CHAIN-DIGITAL-FAIRY-YAMEII-DEKO-20DSP.md`
  (§D Deko dual bus, §F YAMEII BUS routing). This ffmpeg chain is the
  free-stack stand-in for that routing (§G).
