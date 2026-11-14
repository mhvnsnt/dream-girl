# SFX provenance — CUT 101 v1

## Used in the mix

1. `room-tone-synthesized.wav` — 20.2 s, 44.1 kHz stereo, very quiet
   pink-filtered noise with a slow wander. **SYNTHESIZED_STAND-IN.**
   Not a field recording. A matching CC0 bedroom room-tone exists on
   Freesound (e.g. v_hazard #507037, CC0) but the WAV download requires
   a Freesound account this environment does not have. Do not substitute
   a preview MP3.

2. `shimmer-synthesized.wav` — 8.0 s swell, sine-partial cluster + noise,
   late peak. **SYNTHESIZED_STAND-IN.** Placed at f289 (12.000 s) so the
   peak lands near f460–480 as the e-konte specifies. Not a CC0 recording.

3. `cloth1.ogg`, `cloth2.ogg` — Kenney "RPG Audio" pack, **CC0 1.0**
   (Kenney Vleugels, kenney.nl). Copied from the box-local pack at
   `/workspace/oss-anim-staging/audio/kenney/rpg-audio/extracted/`.
   License text is in `KENNEY-RPG-AUDIO-License.txt`. These are short
   published CC0 game foley clips (cloth rustle), not room-tone field
   recordings. Used quietly under the point-extend start and the head-tilt
   (f1 and f433).

## Mix

See `tools/cuts/build_cut.py` mux for cut002: room under the full 20 s;
cloth1 at 0.00 s, cloth2 at 18.00 s (f433); shimmer at 12.00 s (f289).
Dialogue `VOX-QUEZADA` *"…you're early."* is **MISSING_CLIP**.
