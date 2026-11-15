#!/usr/bin/env python3
"""Measure a single vocal wav (YIN pitch tracking) — same method as the
theme lane's analyze_vocal_range.py, but for one file + a time window.
Usage: python3 measure_voice.py <wav> [--start S] [--end S]
System python3 (has scipy)."""
import sys
import math
import numpy as np
from scipy.io import wavfile

SR = 44100
FMIN, FMAX = 55.0, 900.0
FRAME = 2048
HOP = 512
YIN_THRESH = 0.15
NOTE_NAMES = ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B']


def f0_to_note(f):
    m = 69 + 12 * math.log2(f / 440.0)
    mi = int(round(m))
    return f"{NOTE_NAMES[mi % 12]}{mi // 12 - 1}", mi


def yin_frame(x, sr):
    n = len(x)
    nfft = 1 << int(math.ceil(math.log2(2 * n)))
    X = np.fft.rfft(x, nfft)
    r = np.fft.irfft(X * np.conj(X), nfft)[:n]
    r0 = r[0]
    if r0 <= 1e-12:
        return 0.0, False
    r = r / r0
    d = 2.0 * (1.0 - r)
    cmndf = np.ones_like(d)
    run = np.cumsum(d)
    idx = np.arange(1, n)
    cmndf[1:] = d[1:] / (run[1:] / idx)
    tau_min = int(sr / FMAX)
    tau_max = min(int(sr / FMIN), n - 2)
    seg = cmndf[tau_min:tau_max + 1]
    below = np.where(seg < YIN_THRESH)[0]
    tau = tau_min + int(below[0]) if len(below) else tau_min + int(np.argmin(seg))
    if 0 < tau < n - 1:
        a, b, c = cmndf[tau - 1], cmndf[tau], cmndf[tau + 1]
        denom = a - 2 * b + c
        shift = 0.5 * (a - c) / denom if denom != 0 else 0.0
        shift = max(-0.5, min(0.5, shift))
    else:
        shift = 0.0
    tau_f = tau + shift
    voiced = bool(cmndf[tau] < 0.35)
    return (sr / tau_f) if tau_f > 0 else 0.0, voiced


def main():
    path = sys.argv[1]
    start = float(sys.argv[sys.argv.index("--start") + 1]) if "--start" in sys.argv else 0.0
    end = float(sys.argv[sys.argv.index("--end") + 1]) if "--end" in sys.argv else None
    sr, data = wavfile.read(path)
    assert sr == SR, f"sr {sr} != {SR}"
    x = data.astype(np.float64)
    if x.ndim > 1:
        x = x.mean(axis=1)
    if end is not None:
        x = x[int(start * sr):int(end * sr)]
    elif start:
        x = x[int(start * sr):]
    peak = np.max(np.abs(x)) or 1.0
    x = x / peak
    f0s, cents = [], []
    for s in range(0, len(x) - FRAME + 1, HOP):
        frame = x[s:s + FRAME] * np.hanning(FRAME)
        rms = float(np.sqrt(np.mean(frame ** 2)))
        if rms < 0.01:
            continue
        f0, voiced = yin_frame(frame, sr)
        if voiced and FMIN <= f0 <= FMAX:
            f0s.append(f0)
            mag = np.abs(np.fft.rfft(frame * np.hanning(FRAME)))
            freqs = np.fft.rfftfreq(FRAME, 1 / sr)
            cents.append(float(np.sum(freqs * mag) / (np.sum(mag) + 1e-12)))
    f0 = np.array(f0s)
    ce = np.array(cents)
    if len(f0) == 0:
        print(f"{path}: NO VOICED FRAMES in {start}-{end}s")
        return
    semis = 12 * np.log2(f0 / 440.0) + 69
    q = lambda p: float(np.percentile(f0, p))
    med = float(np.median(f0))
    print(f"=== {path} [{start}-{end}s] ===")
    print(f"voiced time: {len(f0) * HOP / SR:.1f}s ({len(f0)} frames)")
    print(f"median f0: {med:.1f} Hz = {f0_to_note(med)[0]}")
    print(f"mean f0: {float(np.mean(f0)):.1f} Hz")
    print(f"robust range (1st-99th pct): {q(1):.1f} Hz ({f0_to_note(q(1))[0]}) - {q(99):.1f} Hz ({f0_to_note(q(99))[0]})")
    print(f"middle 50% (25th-75th pct): {q(25):.1f} Hz ({f0_to_note(q(25))[0]}) - {q(75):.1f} Hz ({f0_to_note(q(75))[0]})")
    print(f"absolute min/max voiced: {float(np.min(f0)):.1f} Hz ({f0_to_note(float(np.min(f0)))[0]}) - {float(np.max(f0)):.1f} Hz ({f0_to_note(float(np.max(f0)))[0]})")
    print(f"octave split: below C4 {float(np.mean(f0 < 261.63)) * 100:.1f}% | C4-C5 {float(np.mean((f0 >= 261.63) & (f0 < 523.25))) * 100:.1f}% | above C5 {float(np.mean(f0 >= 523.25)) * 100:.1f}%")
    hist = np.bincount(np.round(semis).astype(int), minlength=128)
    top = np.argsort(hist)[::-1][:5]
    print("most-sung notes: " + ", ".join(f"{f0_to_note(440 * 2 ** ((m - 69) / 12))[0]} ({hist[m]} frames)" for m in top if hist[m] > 0))
    print(f"median spectral centroid (voiced): {float(np.median(ce)):.0f} Hz")


if __name__ == "__main__":
    main()
