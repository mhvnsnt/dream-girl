#!/usr/bin/env python3
"""Female Singer 1 shaper — WORLD + smooth autotune for the Dream Girl dark feminine voice.

Adapted from the sibling gecs lane's shape_singer2.py (which was adapted from
the Avanna lane's avanna_shape_liee.py / the owner's avanna_style_autotune_v7.py).
Differences for Female Singer 1:
  - Autotune snap to Ab MAJOR (this song's key), not C# minor.
    Ab major pitch classes: Ab Bb C Db Eb F G = [8, 10, 0, 1, 3, 5, 7].
    Relative to root Ab (pc 8): [0, 2, 4, 5, 7, 9, 11].
  - DEFAULT pitch ratio 1.0 (no pitch shift): the bank already sings in the
    feminine range (C4-Eb5 topline). The feminine character comes from the
    FORMANT shift (x1.2, same as the theme lane's Avanna shaping), not a pitch shift.
  - Same 11-frame (~55 ms) glide on log-F0, same <200 ms gap interpolation,
    same breathiness control.
  - ONE formant stage only — never apply a second formant shift downstream
    (owner's 20-DSP doc rule: double-formant = back to chipmunk).

Usage:
  python3 shape_female1.py <in.wav> <out.wav> [pitch_ratio] [formant_ratio] [breath_scale]
Defaults: pitch 1.0, formant 1.2, breath 0.5 (theme-lane Avanna shaping).
Typical Female Singer 1 candidates:
  Miyo/Hanami (native feminine): pitch 1.0, formant 1.2
  LIEE high (comparison):        pitch 1.0, formant 1.2
"""
import sys
import wave

import numpy as np
import pyworld as pw

# Ab major: pitch classes Ab Bb C Db Eb F G = [8, 10, 0, 1, 3, 5, 7]
# relative to root Ab (pc 8): [0, 2, 4, 5, 7, 9, 11]
SCALE = [0, 2, 4, 5, 7, 9, 11]
ROOT_PC = 8  # Ab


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

    # pitch shift (default 1.0 = none) + snap to Ab major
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
          f"formant x{formant_ratio}, autotune Ab major glide 55ms, breath x{breath_scale}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2],
         float(sys.argv[3]) if len(sys.argv) > 3 else 1.0,
         float(sys.argv[4]) if len(sys.argv) > 4 else 1.2,
         float(sys.argv[5]) if len(sys.argv) > 5 else 0.5)
