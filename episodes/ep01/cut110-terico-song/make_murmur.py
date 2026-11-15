#!/usr/bin/env python3
"""CUT 110 — synthesized audience murmur / walla SFX (stand-in; no library pull).
6.0s, 44.1kHz mono: a small-room audience bed — low brown-noise room tone +
8 overlapping unintelligible "voices" (band-passed noise, 180-500Hz centers,
random syllabic envelopes 3-6 syllables/sec, random on/off) + a couple of
soft laughs (short noise bursts with a rising envelope). No words, no real
voices — a walla bed only, placed f385-f528 (16.0417-22.0s) at mux time.
VOX-TERICO stays MISSING_CLIP (voice ref TBD).
"""
import os
import numpy as np

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, "sfx", "audience-murmur-110.wav")
os.makedirs(os.path.dirname(OUT), exist_ok=True)

SR = 44100
DUR = 6.0
N = int(SR * DUR)
rng = np.random.default_rng(110)

# room bed: brown noise, very low
white = rng.standard_normal(N)
brown = np.cumsum(white)
brown = brown - np.mean(brown)
brown = brown / np.max(np.abs(brown)) * 0.05
sig = brown.copy()


def bandpass(x, fc, q=1.2):
    # one-pole-ish bandpass via FFT masking (offline, fine for 6s)
    X = np.fft.rfft(x)
    freqs = np.fft.rfftfreq(len(x), 1 / SR)
    mask = np.exp(-0.5 * ((np.log2(freqs / fc + 1e-9)) / (0.35 / q)) ** 2)
    mask[0] = 0
    return np.fft.irfft(X * mask, len(x))


# 8 walla voices: band-passed noise * syllabic envelope
for v in range(8):
    fc = rng.uniform(180, 500)
    voice = bandpass(rng.standard_normal(N), fc)
    voice = voice / (np.max(np.abs(voice)) + 1e-9)
    # syllabic envelope: random smooth bumps
    env = np.zeros(N)
    t = 0.0
    while t < DUR:
        syl = rng.uniform(0.08, 0.28)  # syllable length
        gap = rng.uniform(0.02, 0.25)
        a = rng.uniform(0.15, 0.7)
        start = int(t * SR)
        length = int(syl * SR)
        if start + length > N:
            break
        bump = a * np.sin(np.pi * np.linspace(0, 1, length)) ** 2
        env[start:start + length] += bump
        t += syl + gap
    sig += voice * env * 0.22

# two soft laughs: short bursts, rising then falling
for _ in range(2):
    pos = int(rng.uniform(1.0, 4.5) * SR)
    length = int(rng.uniform(0.4, 0.8) * SR)
    laugh = bandpass(rng.standard_normal(length), 320)
    laugh = laugh / (np.max(np.abs(laugh)) + 1e-9)
    env = np.sin(np.pi * np.linspace(0, 1, length)) ** 1.5
    sig[pos:pos + length] += laugh * env * 0.18

# fades + normalize to -12dB peak
fade = int(SR * 0.3)
sig[:fade] *= np.linspace(0, 1, fade)
sig[-fade:] *= np.linspace(1, 0, fade)
sig = sig / np.max(np.abs(sig)) * 0.25

import wave
with wave.open(OUT, "wb") as w:
    w.setnchannels(1)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes((sig * 32767).astype(np.int16).tobytes())
print(f"{OUT}  {os.path.getsize(OUT)} bytes  {DUR}s @{SR}Hz")
