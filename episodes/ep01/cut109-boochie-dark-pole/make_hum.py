#!/usr/bin/env python3
"""CUT 109 — streetlight hum SFX, synthesized stand-in (disclosed).
Low mains hum: 50 Hz fundamental + 100/150/200 Hz harmonics, slow amplitude
wobble (mains flicker), 18.0 s @ 48 kHz stereo, gentle fade in/out.
No library pull — pure numpy synthesis. VOX-BOOCHIE remains MISSING_CLIP.
Run: python3 make_hum.py  -> sfx/streetlight-hum-18s.wav
"""
import os
import numpy as np

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, "sfx", "streetlight-hum-18s.wav")
os.makedirs(os.path.join(BASE, "sfx"), exist_ok=True)

SR = 48000
DUR = 18.0
t = np.arange(int(SR * DUR), dtype=np.float64) / SR
# mains hum partials (relative amps), slow wobble at 0.7 Hz + 3.1 Hz beat
wob = 1.0 + 0.08 * np.sin(2 * np.pi * 0.7 * t) + 0.03 * np.sin(2 * np.pi * 3.1 * t)
sig = (
    0.50 * np.sin(2 * np.pi * 50 * t)
    + 0.28 * np.sin(2 * np.pi * 100 * t)
    + 0.14 * np.sin(2 * np.pi * 150 * t)
    + 0.07 * np.sin(2 * np.pi * 200 * t)
    + 0.02 * np.random.default_rng(109).standard_normal(t.shape)  # faint air
) * wob
# low level: hum sits under dialogue, -20 dBFS-ish peak
sig *= 0.10
# 50 ms fades
fade = int(0.05 * SR)
sig[:fade] *= np.linspace(0, 1, fade)
sig[-fade:] *= np.linspace(1, 0, fade)
stereo = np.stack([sig, sig], axis=1)
pcm = np.clip(stereo, -1, 1)
pcm16 = (pcm * 32767).astype(np.int16)
import wave
with wave.open(OUT, "wb") as w:
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes(pcm16.tobytes())
print(f"wrote {OUT} ({os.path.getsize(OUT)} bytes, {DUR}s, {SR}Hz stereo)")
