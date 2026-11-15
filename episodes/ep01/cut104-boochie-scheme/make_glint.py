#!/usr/bin/env python3
"""CUT 104 — synthesized coin-glint SFX (stand-in; no library pull).
Bright ping + sparkle for the coin glint f457–480 (23 frames = 0.9583s at
24fps). 44.1kHz mono: a struck-metal ping (inharmonic partials with fast
exponential decay) + a high shimmer (detuned sine cluster, slower decay)
+ a tiny sparkle tick at the snap (f480). Placed f457–480 at mux time via
-itsoffset (start = 456/24 = 19.0s). VOX-BOOCHIE stays MISSING_CLIP
(voice ref TBD). Same provenance pattern as CUT 103's vinyl crackle.
"""
import os
import wave
import numpy as np

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, "sfx", "coin-glint.wav")
os.makedirs(os.path.dirname(OUT), exist_ok=True)

SR = 44100
DUR = 1.0  # 0.9583s of content + tail room; mux trims by video length
N = int(SR * DUR)
t = np.arange(N) / SR
rng = np.random.default_rng(104)

sig = np.zeros(N)

# struck-metal ping: inharmonic partials, fast decay (starts at t=0 = f457)
for freq, amp, decay in [(2093, 0.55, 0.10), (2637, 0.35, 0.07),
                         (3520, 0.25, 0.05), (4699, 0.15, 0.035)]:
    sig += amp * np.sin(2 * np.pi * freq * t) * np.exp(-t / decay)

# high shimmer: detuned cluster, slower decay, slight chorus wobble
for freq, amp in [(6272, 0.10), (6390, 0.08), (7450, 0.06)]:
    sig += amp * np.sin(2 * np.pi * freq * t + 0.3 * np.sin(2 * np.pi * 7 * t)) * np.exp(-t / 0.25)

# sparkle tick at the brow snap (f480 = 24/24 = 1.0s into the cut; here t=0.958s)
tick_pos = int(SR * 0.9583)
tick_len = 60
sig[tick_pos:tick_pos + tick_len] += 0.5 * np.exp(-np.arange(tick_len) / 10.0)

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
