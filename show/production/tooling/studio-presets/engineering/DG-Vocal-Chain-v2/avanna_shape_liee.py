#!/usr/bin/env python3
"""Avanna shaping for the LIEE (DiffSinger) vocal — adapted from the owner's
avanna_style_autotune_v7.py (WORLD + smooth autotune), retuned for a vocal
that is ALREADY singing at the right pitch.

Owner's v7 was built for Mars's low voice (~145 Hz): pitch x2.73 + formant x1.5
+ snap to D major. The LIEE vocal already sings F3-F4 (175-350 Hz) in F minor,
so those v7 settings would chipmunk it and snap it to the WRONG key.

This adaptation (ONE formant stage only — no second formant shift in the mix):
  - Pitch: NO shift (x1.0). The vocal is already on-pitch.
  - Formant: x1.2 gentle brightening toward Avanna's clear, bright, slightly
    nasal character (v7 used x1.5 on a male voice; x1.2 on an already-female
    voice keeps it from going chipmunk).
  - Autotune: snap to F NATURAL MINOR (the song's key) with the same 11-frame
    (~55 ms) glide on log-F0 as v7 — Antares retune-speed equivalent, not a
    hard 0 ms snap.
  - Breathiness: aperiodicity x0.5 (crisper, more synthetic consonants — Avanna trait).
  - Unvoiced gaps <200 ms interpolated (no silent dropouts inside phrases).
Usage: python3 avanna_shape_liee.py <in.wav> <out.wav> [formant_ratio] [breath_scale]
"""
import sys
import wave

import numpy as np
import pyworld as pw

# F natural minor: pitch classes F G Ab Bb C Db Eb = [5, 7, 8, 10, 0, 1, 3]
# relative to root F (pc 5): [0, 2, 3, 5, 7, 8, 10]
SCALE = [0, 2, 3, 5, 7, 8, 10]
ROOT_PC = 5  # F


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


def main(inp, out, formant_ratio=1.2, breath_scale=0.5):
    x, sr = load(inp)
    f0, t = pw.harvest(x, sr)
    f0 = pw.stonemask(x, f0, t, sr)
    sp = pw.cheaptrick(x, f0, t, sr)
    ap = pw.d4c(x, f0, t, sr)

    voiced = f0 > 0
    idx = np.arange(len(f0))
    # interpolate short unvoiced gaps (<40 frames = 200 ms) so WORLD never
    # drops a frame inside a phrase; longer gaps stay unvoiced (phrase breaks)
    f0_work = f0.copy()
    last_v, gap = -1, 0
    for i, v in enumerate(voiced):
        if v:
            if 0 < gap < 40 and last_v >= 0:
                f0_work[last_v + 1:i] = np.linspace(f0[last_v], f0[i], gap + 2)[1:-1]
            last_v, gap = i, 0
        else:
            gap += 1

    # NO pitch shift: the vocal is already on-pitch. Only snap to F minor.
    f0_snap = np.array([snap(v) for v in f0_work])
    # glide: 11-frame moving average on log-F0 over voiced frames (~55 ms)
    logf = np.where(f0_snap > 0, np.log(f0_snap), 0)
    k = 11
    ker = np.ones(k) / k
    log_smooth = np.convolve(logf, ker, mode="same")
    f0_tuned = np.where(f0_snap > 0, np.exp(log_smooth), 0)
    # restore true phrase-break silences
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
    print(f"wrote {out}: {len(y)/sr:.2f}s, pitch x1.0 (already on-pitch), "
          f"formant x{formant_ratio}, autotune F minor glide 55ms, breath x{breath_scale}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2],
         float(sys.argv[3]) if len(sys.argv) > 3 else 1.2,
         float(sys.argv[4]) if len(sys.argv) > 4 else 0.5)
