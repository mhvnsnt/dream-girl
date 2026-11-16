#!/usr/bin/env python3
"""Final mix + master v2 for the Dream Girl dark feminine song.

Drafted in /tmp 2026-11-15 (wall closed) — copy to the workdir when the wall
opens. v2 paths only: beat-v2-RAW.wav + vocal-v2-{lang}-female1-mixed.wav ->
dream-girl-dark-feminine-v2-{lang}.wav/.mp3. v1 files untouched.

Inputs (in this workdir):
  dream-girl-dark-feminine-beat-RAW.wav  (the beat, -1 dBFS peak)
  vocal-en-mixed.wav  (Female Singer 1, Avanna-shaped + v2 mix chain, mono)
  vocal-jp-mixed.wav  (same, JP line — optional, for the JP mix)
Mix (dark, bass-heavy, vocal powerful up front — like the Ellisar reference):
  - beat at unity, vocal up front. The vocal-up gain is SET FROM MEASUREMENT,
    not guessed: the theme's vocal-in-mix measures intro ≈ 0.097 RMS and sung
    passages ≈ 0.072 RMS (computed sqrt(mix^2 - beat^2) from the theme final
    mix vs its instrumental — see CHECKPOINT.md). My intro vocal (the "dream
    girl" tag, bars 7-8) must measure AT LEAST 0.097 RMS in my final mix, and
    sung passages at least 0.072 RMS. The --vocal-up default (+2 dB) is only a
    starting guess — verify by measuring the final mix's intro tag window and
    a chorus window, and raise the gain until the target is met. Do not let
    the louder beat bury the vocal (owner 23:13).
  - No extra EQ on the beat (its balance is already dark/bass-forward).
Master (house spine, same as the theme): loudnorm -14 LUFS / -1 dBTP.
  NOTE the tension: the reference master is much louder (~-7 LUFS, peak clipped).
  The house spine (-14 LUFS) is the standing rule for Dream Girl songs, so the
  master follows it; the REFERENCE's loudness is a mix-balance lesson (bass
  forward, vocal up front), not a mastering target to copy. If the owner wants
  it louder, that is his call.
Engineering bar (owner 23:15): EVERYTHING toward the Ellisar genre standard —
  dark, bass-heavy, seductive high-energy pop, industry standard, professional
  throughout. Vocal chain is the genre-tuned mix_vocal_darkfem.sh (darker EQ,
  denser comp, dark delay). This is the bar for the final deliverable, not a
  rough cut.
Usage:
  python3 mix_final.py --lang en|jp [--vocal-up 2.0]
Outputs: dream-girl-dark-feminine-{lang}.wav + .mp3 (in this workdir).
Requires ffmpeg (loudnorm) — same tool the theme lane used.
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def run(cmd, label):
    print(f"[{label}] {' '.join(cmd)}", flush=True)
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        print(r.stdout[-2000:])
        print(r.stderr[-2000:])
        sys.exit(f"{label} FAILED (rc={r.returncode})")
    return r


def measure_loudnorm(path):
    """First loudnorm pass: measure the input's loudness stats."""
    r = run(["ffmpeg", "-hide_banner", "-i", str(path),
             "-af", "loudnorm=I=-14:TP=-1:LRA=11:print_format=json",
             "-f", "null", "-"], "loudnorm-measure")
    text = r.stderr
    start = text.rfind("{")
    end = text.rfind("}")
    if start < 0 or end < 0:
        sys.exit("loudnorm-measure: no JSON in output")
    return json.loads(text[start:end + 1])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--lang", default="en", choices=["en", "jp"])
    ap.add_argument("--vocal-up", type=float, default=2.0,
                    help="vocal gain in dB over the beat (default +2)")
    ap.add_argument("--tag-boost", type=float, default=1.5,
                    help="extra gain (linear) on the intro tag bars 6-8 (9.6-14.4s), "
                         "the song's 'dream girl' hook — a fader ride so the intro "
                         "vocal meets the >=0.097 RMS target (the tag renders softer "
                         "than the chorus in the DiffSinger stem)")
    a = ap.parse_args()
    beat = HERE / "dream-girl-dark-feminine-beat-v2-RAW.wav"
    vocal = HERE / f"vocal-v2-{a.lang}-female1-mixed.wav"
    if not beat.exists():
        sys.exit(f"missing beat: {beat}")
    if not vocal.exists():
        sys.exit(f"missing vocal: {vocal} (render + shape + mix the vocal first)")
    stem = f"dream-girl-dark-feminine-v2-{a.lang}"
    mixed = HERE / f"{stem}-mixed.wav"
    final_wav = HERE / f"{stem}.wav"
    final_mp3 = HERE / f"{stem}.mp3"
    # Tag fader ride: smooth 0.6s ramps into/out of the 9.6-14.4s tag window.
    tag_expr = (f"1+({a.tag_boost}-1)*min(max((t-9.0)/0.6,0),1)"
                f"*(1-min(max((t-14.4)/0.6,0),1))")
    # 1) mix: beat + vocal (vocal up front). Vocal is mono -> stereo via pan.
    # amix normalize=0: the default normalize=1 halves EACH input (the mix
    # would measure quieter than the beat alone and the vocal-in-mix estimate
    # breaks). With normalize=0 the sum is full-level and the limiter below
    # catches the peaks, as intended.
    run(["ffmpeg", "-hide_banner", "-y",
         "-i", str(beat), "-i", str(vocal),
         "-filter_complex",
         f"[1:a]volume={a.vocal_up}dB,volume='{tag_expr}':eval=frame,"
         f"pan=stereo|c0=c0|c1=c0[v];"
         f"[0:a][v]amix=inputs=2:duration=longest:dropout_transition=0:normalize=0,"
         f"alimiter=limit=0.95:level=false[mix]",
         "-map", "[mix]", "-ar", "44100", str(mixed)], "mix")
    # 2) master: TWO-PASS loudnorm to house spine -14 LUFS / -1 dBTP.
    # Single-pass loudnorm with linear=true falls back to DYNAMIC gain here
    # (it produced -24.26 LUFS and broke the mix balance so the chorus
    # vocal-in-mix measured 0.0000). Two-pass with the measured values
    # applies a single LINEAR gain, preserving the mix balance and actually
    # hitting -14 LUFS.
    m = measure_loudnorm(mixed)
    print(f"[loudnorm-measure] input_i={m['input_i']} input_tp={m['input_tp']} "
          f"input_lra={m['input_lra']} input_thresh={m['input_thresh']} "
          f"target_offset={m['target_offset']}")
    run(["ffmpeg", "-hide_banner", "-y",
         "-i", str(mixed),
         "-af", ("loudnorm=I=-14:TP=-1:LRA=11:"
                 f"measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
                 f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:"
                 f"offset={m['target_offset']}:linear=true"),
         "-ar", "44100", str(final_wav)], "loudnorm")
    # 3) mp3 (320k).
    run(["ffmpeg", "-hide_banner", "-y",
         "-i", str(final_wav),
         "-codec:a", "libmp3lame", "-b:a", "320k", str(final_mp3)], "mp3")
    for p in (mixed, final_wav, final_mp3):
        print(f"{p.name}: {p.stat().st_size} B")
    print("DONE")


if __name__ == "__main__":
    main()
