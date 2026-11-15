#!/usr/bin/env python3
"""CUT 105 — synthesized phone-blip SFX (stand-in; no library pull).
Short two-tone notification blip for the phone blip f193-216 (24 frames =
1.0s at 24fps). 44.1kHz mono: a bright two-tone chime (880Hz then 1318Hz,
fast exponential decay) + a tiny tick at the onset. Placed f193-216 at mux
time via -itsoffset (start = 192/24 = 8.0s). VOX-OZZIE stays MISSING_CLIP
(voice ref TBD). Same provenance pattern as CUT 103's vinyl crackle and
CUT 104's coin glint.
"""
import os
import wave
import numpy as np

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, "sfx", "phone-blip.wav")
os.makedirs(os.path.dirname(OUT), exist_ok=True)

SR = 44100
DUR = 1.0  # exactly f193-216; mux trims by video length
N = int(SR * DUR)
t = np.arange(N) / SR

sig = np.zeros(N)

# two-tone blip: 880Hz for the first 0.12s, 1318Hz for the next 0.18s
tone1 = (t < 0.12) * np.sin(2 * np.pi * 880 * t) * np.exp(-t / 0.05)
tone2 = ((t >= 0.12) & (t < 0.30)) * np.sin(2 * np.pi * 1318 * (t - 0.12)) * np.exp(-(t - 0.12) / 0.07)
sig += 0.6 * tone1 + 0.5 * tone2

# tiny onset tick (the tap that triggers the blip)
tick_len = 40
sig[:tick_len] += 0.4 * np.exp(-np.arange(tick_len) / 8.0)

# normalize to -6dB peak, short fades at the very ends
sig = sig / np.max(np.abs(sig)) * 0.5
fade = int(SR * 0.01)
sig[:fade] *= np.linspace(0, 1, fade)
sig[-fade:] *= np.linspace(1, 0, fade)

with wave.open(OUT, "wb") as w:
    w.setnchannels(1)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes((sig * 32767).astype(np.int16).tobytes())
print(f"{OUT}  {os.path.getsize(OUT)} bytes  {DUR}s @{SR}Hz")
