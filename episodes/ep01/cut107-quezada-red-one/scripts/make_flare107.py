#!/usr/bin/env python3
"""CUT 107 SFX stand-ins (synthesized, disclosed — no recorded foley claimed).
- flare-swell.wav: 2.0s swell for f361-408 (48f @24fps) — low harmonic swell:
  55Hz + 110Hz sines rising, band-limited noise rising with them, -6dB peak.
- shimmer.wav: 4.0s low harmonic shimmer after the flare (f409-504) — high
  sine shimmer (1760/2217/2637Hz) with slow tremolo, -12dB peak.
Written with numpy + stdlib wave only. Run: python3 make_flare107.py
Mux: -itsoffset 15.0 flare-swell.wav, -itsoffset 17.0 shimmer.wav, -t 22, NO -shortest.
"""
import numpy as np
import wave

SR = 44100

def write_wav(path, sig):
    sig = sig / max(1e-9, np.max(np.abs(sig))) * 0.5  # -6dB peak
    pcm = (sig * 32767).astype(np.int16)
    with wave.open(path, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    print(f"{path}: {len(sig)/SR:.2f}s, peak {np.max(np.abs(sig)):.2f}")

t = np.arange(int(2.0 * SR)) / SR
env = np.minimum(1.0, t / 1.6) ** 2 * np.minimum(1.0, (2.0 - t) / 0.4 + 0.2)
rng = np.random.default_rng(107)
noise = np.convolve(rng.standard_normal(len(t)), np.ones(64) / 64, mode="same")
flare = env * (0.6 * np.sin(2 * np.pi * 55 * t) + 0.4 * np.sin(2 * np.pi * 110 * t)
               + 0.25 * noise)
write_wav("sfx/flare-swell.wav", flare)

t2 = np.arange(int(4.0 * SR)) / SR
trem = 0.7 + 0.3 * np.sin(2 * np.pi * 5 * t2)
env2 = np.exp(-t2 / 2.5)
shim = env2 * trem * (0.4 * np.sin(2 * np.pi * 1760 * t2)
                      + 0.3 * np.sin(2 * np.pi * 2217 * t2)
                      + 0.2 * np.sin(2 * np.pi * 2637 * t2))
write_wav("sfx/shimmer.wav", shim * 0.5)
