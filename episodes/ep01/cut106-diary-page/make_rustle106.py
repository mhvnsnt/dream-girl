#!/usr/bin/env python3
"""CUT 106 — synthesized paper-bend SFX (stand-in; no library pull).
Paper rustle for the page turn f288-432 (144 frames = 6.0s at 24fps).
44.1kHz mono: band-limited noise crinkle bursts (the bend) over a soft
low whoosh (the page moving through air), amplitude envelope rising into
the turn and easing out. Placed at mux time via -itsoffset (start = 12.0s).
VOX-DIARY stays MISSING_CLIP (voice ref TBD). Same provenance pattern as
CUT 103's vinyl crackle / CUT 104's coin glint / CUT 105's phone blip.
"""
import os
import wave
import numpy as np

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, "sfx", "paper-bend.wav")
os.makedirs(os.path.dirname(OUT), exist_ok=True)

SR = 44100
DUR = 6.0
N = int(SR * DUR)
rng = np.random.default_rng(106432)
t = np.arange(N) / SR

# broadband noise, roughly band-limited by differencing (highpass) + smoothing
noise = rng.standard_normal(N)
# crude bandpass: highpass (diff) then 3-tap smoothing, twice
hp = np.diff(noise, prepend=0.0)
bp = np.convolve(hp, [0.25, 0.5, 0.25], mode="same")
bp = np.convolve(bp, [0.25, 0.5, 0.25], mode="same")

# crinkle bursts: short envelopes at turn beats (lift, curl, fold, settle)
sig = np.zeros(N)
for start, length, amp in [(0.05, 0.5, 0.5), (1.2, 0.8, 0.8), (2.6, 0.9, 1.0),
                           (4.0, 0.7, 0.7), (5.2, 0.6, 0.4)]:
    s = int(start * SR)
    L = int(length * SR)
    env = np.sin(np.pi * np.arange(L) / L) ** 2  # smooth bump
    # amplitude-modulated crinkle: fast random gating inside the burst
    gate = 0.4 + 0.6 * (rng.random(L) > 0.35)
    sig[s:s + L] += amp * env * gate * bp[s:s + L]

# soft whoosh under the whole turn (lowpassed noise, slow swell)
whoosh = np.convolve(rng.standard_normal(N), np.ones(401) / 401.0, mode="same")
swell = np.sin(np.pi * np.clip(t / DUR, 0, 1)) ** 1.5
sig += 0.15 * swell * whoosh

# normalize to -6dB peak, short fades at the very ends
sig = sig / np.max(np.abs(sig)) * 0.5
fade = int(SR * 0.05)
sig[:fade] *= np.linspace(0, 1, fade)
sig[-fade:] *= np.linspace(1, 0, fade)

with wave.open(OUT, "wb") as w:
    w.setnchannels(1)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes((sig * 32767).astype(np.int16).tobytes())
print(f"{OUT}  {os.path.getsize(OUT)} bytes  {DUR}s @{SR}Hz")
