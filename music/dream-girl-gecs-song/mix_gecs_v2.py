#!/usr/bin/env python3
"""Mix + master for the Dream Girl gecs song (100 gecs hyperpop style).

Method (owner 2026-11-14 ~23:13/23:15 CT + theme v2.1 method):
  - Vocal chain is DG-Vocal-Chain-v2 @ 170 BPM (mix_vocal_gecs.sh, delay 265 ms).
    The chain loses ~23 dB by design (comp + amix normalize + aecho out-gain);
    level is restored by vocal-up gain at mix time, SET FROM MEASUREMENT.
  - Vocal-up gain: set so the intro vocal bus >= theme 3x level (-30.7 dB RMS)
    AND the intro vocal-to-beat ratio >= -0.9 dB (vocal essentially equal to
    the beat, never buried). Measured 2026-11-15: mixed vocal intro -43.5 dB
    vs beat -16.7 dB -> +26 dB vocal-up (chorus then sits ~+3.3 dB vocal over
    beat pre-duck — vocal-forward, genre-appropriate for hyperpop).
  - Broadband sidechain duck on the beat, 2-3 dB GR while singing
    (sidechaincompress, threshold/ratio tuned + measured).
  - Master (v2, from DEEP-STUDY.md): -8.5 LUFS / -0.5 dBTP (two-pass
    loudnorm) — the reference measures -8.60 LUFS / +1.56 dBTP (it clips;
    v2 stays just under 0). LRA 7 (ref 5.3, v1 mix 7.6).
  - Vocal-up is RE-MEASURED for v2 (the v1 +26 dB was for the v1 beat/vocal;
    the v2 beat is louder in the chorus and the v2 vocal sits lower).
Usage:
  python3 mix_gecs_v2.py --lang en|jp [--vocal-up 26.0] [--threshold -17] [--ratio 2]
Outputs: dream-girl-gecs-v2-{lang}-mixed.wav, dream-girl-gecs-v2-{lang}.wav/.mp3.
Requires ffmpeg (loudnorm) — same tool the theme lane used.
"""
import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def wait_for_wall(tries=240, delay=30):
    """Block until a probe write succeeds (quota wall flickers). Called before
    every ffmpeg step that writes a file, so a closed wall does not kill the mix."""
    import time
    probe = HERE / ".wall-probe"
    for i in range(tries):
        try:
            probe.write_text("ok")
            probe.unlink()
            return True
        except OSError:
            if i % 10 == 0:
                print(f"  [wall] closed, waiting... (attempt {i+1})", flush=True)
            time.sleep(delay)
    return False


def loudnorm_stats(stderr_text):
    """Extract the flat loudnorm JSON object from ffmpeg stderr."""
    m = re.search(r"\{[^{}]*\}", stderr_text)
    if not m:
        raise ValueError("no loudnorm JSON found in ffmpeg output")
    return json.loads(m.group(0))


def run(cmd, label):
    print(f"[{label}] {' '.join(str(c) for c in cmd)}", flush=True)
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        print(r.stdout[-2000:])
        print(r.stderr[-2000:])
        sys.exit(f"{label} FAILED (rc={r.returncode})")
    return r


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--lang", default="en", choices=["en", "jp"])
    ap.add_argument("--vocal-up", type=float, default=26.0)
    ap.add_argument("--threshold", type=float, default=-17.0)
    ap.add_argument("--ratio", type=float, default=2.0)
    a = ap.parse_args()
    beat = HERE / "dream-girl-gecs-beat-v2.wav"
    vocal = HERE / f"vocal-{a.lang}-canary-v2-mixed.wav"
    if not beat.exists():
        sys.exit(f"missing beat: {beat}")
    if not vocal.exists():
        sys.exit(f"missing vocal: {vocal} (render + shape + mix the vocal first)")
    stem = f"dream-girl-gecs-v2-{a.lang}"
    mixed = HERE / f"{stem}-mixed.wav"
    final_wav = HERE / f"{stem}.wav"
    final_mp3 = HERE / f"{stem}.mp3"

    # 1) mix: sidechain-duck the beat on the vocal, vocal up front, limiter.
    if not wait_for_wall():
        sys.exit("wall never opened, giving up")
    fc = (
        f"[1:a]volume={a.vocal_up}dB,pan=stereo|c0=c0|c1=c0,asplit=2[vsc][v];"
        f"[0:a][vsc]sidechaincompress=threshold={a.threshold}dB:ratio={a.ratio}:"
        f"attack=10:release=100[ducked];"
        f"[ducked][v]amix=inputs=2:duration=longest:dropout_transition=0,"
        f"alimiter=limit=0.95:level=false[mix]"
    )
    run(["ffmpeg", "-hide_banner", "-y",
         "-i", str(beat), "-i", str(vocal),
         "-filter_complex", fc,
         "-map", "[mix]", "-ar", "44100", str(mixed)], "mix")

    # 2) master: two-pass loudnorm to -9 LUFS / -1 dBTP.
    r1 = run(["ffmpeg", "-hide_banner", "-y",
              "-i", str(mixed),
              "-af", "loudnorm=I=-8.5:TP=-0.5:LRA=7:print_format=json",
              "-f", "null", "-"], "loudnorm-pass1")
    stats = loudnorm_stats(r1.stderr)
    print("pass1 stats:", json.dumps(stats))
    if not wait_for_wall():
        sys.exit("wall never opened, giving up")
    run(["ffmpeg", "-hide_banner", "-y",
         "-i", str(mixed),
         "-af", ("loudnorm=I=-8.5:TP=-0.5:LRA=7:linear=true:"
                 f"measured_I={stats['input_i']}:measured_TP={stats['input_tp']}:"
                 f"measured_LRA={stats['input_lra']}:measured_thresh={stats['input_thresh']}:"
                 f"offset={stats['target_offset']}"),
         "-ar", "44100", str(final_wav)], "loudnorm-pass2")

    # 3) verify the master actually landed (measure, don't trust the target).
    r3 = run(["ffmpeg", "-hide_banner", "-y",
              "-i", str(final_wav),
              "-af", "loudnorm=print_format=json",
              "-f", "null", "-"], "loudnorm-verify")
    final_stats = loudnorm_stats(r3.stderr)
    print("final master stats:", json.dumps(final_stats))

    # 4) mp3 (320k).
    if not wait_for_wall():
        sys.exit("wall never opened, giving up")
    run(["ffmpeg", "-hide_banner", "-y",
         "-i", str(final_wav),
         "-codec:a", "libmp3lame", "-b:a", "320k", str(final_mp3)], "mp3")
    for p in (mixed, final_wav, final_mp3):
        print(f"{p.name}: {p.stat().st_size} B")
    print(f"DONE {a.lang}: vocal-up +{a.vocal_up} dB, duck threshold "
          f"{a.threshold} dB ratio {a.ratio}, master "
          f"{final_stats['input_i']} LUFS / {final_stats['input_tp']} dBTP")


if __name__ == "__main__":
    main()
