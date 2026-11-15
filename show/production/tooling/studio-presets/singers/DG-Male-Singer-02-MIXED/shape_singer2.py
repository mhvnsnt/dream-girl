#!/usr/bin/env python3
"""Singer 2 shaper — WORLD + smooth autotune for the Dream Girl high male voice.

Adapted from the Avanna lane's avanna_shape_liee.py (which was adapted from the
owner's avanna_style_autotune_v7.py). Differences for Singer 2:
  - PITCH RATIO parameter: the owner's WORLD pipeline shifts F0 up (avanna_style.py
    used x1.682 / +9 semitones on a male voice). Singer 2 is a HIGH male voice,
    almost female pitch, like Laura Les on 100 gecs "hand crushed by a mallet".
    The pitch ratio is set per test candidate and recorded in the preset — it is
    DATA, not a guess.
  - FORMANT RATIO parameter: separate from pitch. A smaller formant shift than
    the pitch shift keeps male chest character while the pitch goes high.
  - Autotune snap to C# NATURAL MINOR (the new song's key), not F minor.
    C# minor pitch classes: C# D# E F# G# A B = [1, 3, 4, 6, 8, 9, 11].
  - Same 11-frame (~55 ms) glide on log-F0, same <200 ms gap interpolation,
    same breathiness control.
  - ONE formant stage only — never apply a second formant shift downstream
    (owner's 20-DSP doc rule: double-formant = back to chipmunk).

Usage:
  python3 shape_singer2.py <in.wav> <out.wav> [pitch_ratio] [formant_ratio] [breath_scale]
Defaults: pitch 1.0, formant 1.2, breath 0.5 (same as the LIEE shaper).
Typical Singer 2 candidates:
  LIEE high (no shift):   pitch 1.0, formant 1.2
  CANARY shifted up:      pitch 1.26 (+4 st), formant 1.15
  CANARY shifted up more: pitch 1.414 (+6 st), formant 1.2
"""
import sys
import wave

import numpy as np
import pyworld as pw

# C# natural minor: pitch classes C# D# E F# G# A B = [1, 3, 4, 6, 8, 9, 11]
# relative to root C# (pc 1): [0, 2, 3, 5, 7, 8, 10]
SCALE = [0, 2, 3, 5, 7, 8, 10]
ROOT_PC = 1  # C#


def snap(f):
    if f <= 0:
        return 0.0
    midi = 69 + 12 * np.log2(f / 440.0)
    base = int(np.floor(midi))
    best, bestd = None, 1e9
    for m in range(base - 2, base + 3):
        if (m - ROOT_PC) % 12 in SCALE:
            d = abs(m - midi)
            if d < bestd:
                best, bestd = m, d
    return 440.0 * 2 ** ((best - 69) / 12) if best is not None else f


def load(p):
    w = wave.open(p)
    n = w.getnframes()
    sr = w.getframerate()
    ch = w.getnchannels()
    d = np.frombuffer(w.readframes(n), dtype=np.int16).astype(float) / 32768
    if ch > 1:
        d = d.reshape(-1, ch).mean(axis=1)
    return d, sr


def main(inp, out, pitch_ratio=1.0, formant_ratio=1.2, breath_scale=0.5):
    x, sr = load(inp)
    f0, t = pw.harvest(x, sr)
    f0 = pw.stonemask(x, f0, t, sr)
    sp = pw.cheaptrick(x, f0, t, sr)
    ap = pw.d4c(x, f0, t, sr)

    voiced = f0 > 0
    idx = np.arange(len(f0))
    f0_work = f0.copy()
    last_v, gap = -1, 0
    for i, v in enumerate(voiced):
        if v:
            if 0 < gap < 40 and last_v >= 0:
                f0_work[last_v + 1:i] = np.linspace(f0[last_v], f0[i], gap + 2)[1:-1]
            last_v, gap = i, 0
        else:
            gap += 1

    # pitch shift up (the high-voice transform) + snap to C# minor
    f0_shifted = f0_work * pitch_ratio
    f0_snap = np.array([snap(v) for v in f0_shifted])
    logf = np.where(f0_snap > 0, np.log(f0_snap), 0)
    k = 11
    ker = np.ones(k) / k
    log_smooth = np.convolve(logf, ker, mode="same")
    f0_tuned = np.where(f0_snap > 0, np.exp(log_smooth), 0)
    f0_tuned = np.where(f0_work > 0, f0_tuned, 0)

    # formant shift: resample the spectral envelope on the frequency axis
    n_freq = sp.shape[1]
    sp_new = np.zeros_like(sp)
    for i in range(sp.shape[0]):
        src = np.arange(n_freq) / formant_ratio
        sp_new[i] = np.interp(np.arange(n_freq), src, sp[i],
                              left=sp[i, 0], right=sp[i, -1])

    y = pw.synthesize(f0_tuned, sp_new, ap * breath_scale, sr)
    y = np.clip(y, -0.95, 0.95)
    w = wave.open(out, "wb")
    w.setnchannels(1)
    w.setsampwidth(2)
    w.setframerate(sr)
    w.writeframes((y * 32767).astype(np.int16).tobytes())
    w.close()
    print(f"wrote {out}: {len(y)/sr:.2f}s, pitch x{pitch_ratio}, "
          f"formant x{formant_ratio}, autotune C# minor glide 55ms, breath x{breath_scale}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2],
         float(sys.argv[3]) if len(sys.argv) > 3 else 1.0,
         float(sys.argv[4]) if len(sys.argv) > 4 else 1.2,
         float(sys.argv[5]) if len(sys.argv) > 5 else 0.5)
