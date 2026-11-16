#!/usr/bin/env python3
"""Measure a finished gecs mix: loudness + vocal pitch (read-only).

- Loudness: ffmpeg loudnorm print_format=json (input_i / input_tp / LRA).
- Vocal pitch: mid channel (L+R)/2, bandpassed 250-3500 Hz (vocal is
  centered; arp/guitar are Haas-widened), F0 by autocorrelation per frame,
  median MIDI + p5/p95 over voiced frames. Same method as DEEP-STUDY.md §5,
  which measured the reference at median MIDI 64.1 and the v1 EN mix at 71.0.
Usage: measure_final_v2.py <audio.wav|mp3> [label]
"""
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt


def loudness(path):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(path),
                        "-af", "loudnorm=print_format=json",
                        "-f", "null", "-"],
                       capture_output=True, text=True)
    m = re.search(r"\{[^{}]*\}", r.stderr)
    if not m:
        return None
    return json.loads(m.group(0))


def to_wav(path):
    """Decode to a temp 16-bit mono wav (mid channel) for analysis."""
    tmp = tempfile.NamedTemporaryFile(suffix=".wav", delete=False)
    tmp.close()
    subprocess.run(["ffmpeg", "-hide_banner", "-y", "-v", "error",
                    "-i", str(path), "-ac", "1", "-ar", "44100",
                    tmp.name], check=True)
    return tmp.name


def vocal_midi(path):
    sr, data = wavfile.read(path)
    x = data.astype(np.float64)
    if x.ndim == 2:
        x = x.mean(axis=1)
    x = x / 32768.0 if np.abs(x).max() > 1.5 else x
    # bandpass 250-3500 Hz (vocal band)
    sos = butter(4, [250, 3500], btype="band", fs=sr, output="sos")
    y = sosfilt(sos, x)
    # frame-wise autocorrelation F0, 80-600 Hz search
    frame, hop = 2048, 1024
    midis = []
    for start in range(0, len(y) - frame, hop):
        seg = y[start:start + frame] * np.hanning(frame)
        if np.sqrt(np.mean(seg ** 2)) < 0.01:
            continue
        ac = np.correlate(seg, seg, mode="full")[frame - 1:]
        ac /= (ac[0] + 1e-12)
        lo_lag, hi_lag = int(sr / 600), int(sr / 80)
        seg_ac = ac[lo_lag:hi_lag]
        if len(seg_ac) == 0 or seg_ac.max() < 0.3:
            continue
        lag = lo_lag + int(np.argmax(seg_ac))
        f0 = sr / lag
        midis.append(69 + 12 * np.log2(f0 / 440.0))
    midis = np.array(midis)
    if len(midis) == 0:
        return None
    return {
        "n_frames": int(len(midis)),
        "median": float(np.median(midis)),
        "p5": float(np.percentile(midis, 5)),
        "p95": float(np.percentile(midis, 95)),
    }


def main():
    path = Path(sys.argv[1])
    label = sys.argv[2] if len(sys.argv) > 2 else path.name
    ln = loudness(path)
    if ln:
        print(f"{label}: loudness {ln['input_i']} LUFS / {ln['input_tp']} dBTP / "
              f"LRA {ln['input_lra']}")
    else:
        print(f"{label}: loudness measurement FAILED")
    wav = to_wav(path)
    vm = vocal_midi(wav)
    Path(wav).unlink(missing_ok=True)
    if vm:
        print(f"{label}: vocal median MIDI {vm['median']:.1f} "
              f"(p5 {vm['p5']:.1f} - p95 {vm['p95']:.1f}), "
              f"{vm['n_frames']} voiced frames")
    else:
        print(f"{label}: vocal pitch measurement FAILED")
    # pass bar: v2 master -8.5 LUFS +/-1, vocal median MIDI 63-67
    ok = True
    if ln and not (-9.5 <= float(ln["input_i"]) <= -7.5):
        ok = False
    if vm and not (63 <= vm["median"] <= 67):
        ok = False
    print(f"{label}: MEASURE:", "PASS" if ok else "CHECK (outside v2 bars)")


if __name__ == "__main__":
    main()
