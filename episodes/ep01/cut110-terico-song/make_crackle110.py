#!/usr/bin/env python3
"""CUT 103 — synthesized vinyl crackle SFX (stand-in; no library pull).
6.0s, 44.1kHz mono: brown-noise floor + random pops (short impulses with
exponential decay) + a few louder clicks. Placed f241-f384 (10.0417-16.0s)
at mux time via -itsoffset. VOX-TERICO stays MISSING_CLIP (voice ref TBD).
"""
import os
import numpy as np

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, "sfx", "vinyl-crackle-110.wav")
os.makedirs(os.path.dirname(OUT), exist_ok=True)

SR = 44100
DUR = 6.0
N = int(SR * DUR)
rng = np.random.default_rng(110)

# brown-noise floor (integrated white noise, highpassed by diff, low level)
white = rng.standard_normal(N)
brown = np.cumsum(white)
brown = brown - np.mean(brown)
brown = brown / np.max(np.abs(brown)) * 0.08

# random pops: ~28/sec, exponential decay 0.5-2.5ms, random polarity/amplitude
sig = brown.copy()
n_pops = int(DUR * 28)
for _ in range(n_pops):
    pos = rng.integers(0, N - 200)
    decay = rng.integers(20, 110)
    amp = rng.uniform(0.15, 0.85)
    t = np.arange(decay)
    sig[pos:pos + decay] += amp * np.exp(-t / (decay / 3.0)) * (1 if rng.random() > 0.5 else -1)
# a few louder clicks
for _ in range(12):
    pos = rng.integers(0, N - 100)
    sig[pos:pos + 40] += rng.uniform(0.5, 0.9) * np.exp(-np.arange(40) / 8.0)

# fades + normalize to -6dB peak
fade = int(SR * 0.2)
sig[:fade] *= np.linspace(0, 1, fade)
sig[-fade:] *= np.linspace(1, 0, fade)
sig = sig / np.max(np.abs(sig)) * 0.5

# write 16-bit PCM wav (stdlib only)
import wave
with wave.open(OUT, "wb") as w:
    w.setnchannels(1)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes((sig * 32767).astype(np.int16).tobytes())
print(f"{OUT}  {os.path.getsize(OUT)} bytes  {DUR}s @{SR}Hz")
