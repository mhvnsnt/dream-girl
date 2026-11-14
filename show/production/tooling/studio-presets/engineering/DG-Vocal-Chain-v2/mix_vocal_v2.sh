#!/bin/bash
# Vocal mix chain for the LIEE Avanna-shaped vocal (v2) — adapted from the
# owner's vocal-mix v19 chain (build_vocal_mix_v19.sh), retuned for a vocal
# that is ALREADY Avanna-shaped by avanna_shape_liee.py.
#
# What v19 did for Mars's voice that is REMOVED here (already done upstream):
#   - rubberband autotune (vocal is already tuned to F minor by the shaper)
#   - pitch x2.8 / formants x1.4 (ONE formant stage only — the shaper did it)
# What is KEPT (the mix / engineer work):
#   - lead HP 150 Hz, mud cut, EQ boosts 3k/5k/8k/12k, de-esser
#   - compressor, Haas widening, chorus
#   - dotted-eighth delay — 300 ms at 150 BPM (v19 used 321 ms at ~140 BPM)
#   - space (short multi-tap echo standing in for the plate reverb)
#   - sidechain ducking: the delay send is kept low so lyrics stay clear
#   - limiter 0.89
# Usage: ./mix_vocal_v2.sh <avanna-shaped-vocal.wav> <out-mixed-vocal.wav>
set -euo pipefail
IN="$1"
OUT="$2"
ffmpeg -hide_banner -y -i "$IN" -filter_complex "
[0:a]highpass=f=150,
equalizer=f=300:width_type=o:width=1:g=-3,
equalizer=f=3000:width_type=o:width=1:g=3,
equalizer=f=5000:width_type=o:width=1:g=2,
equalizer=f=8000:width_type=o:width=1:g=2,
equalizer=f=12000:width_type=o:width=1:g=3,
equalizer=f=6500:width_type=o:width=0.5:g=-2,
acompressor=threshold=-18dB:ratio=3:attack=10:release=100,
chorus=0.7:0.9:55:0.4:0.25:2,
asplit=2[dry][wet];
[wet]adelay=300:all=1,volume=0.18[wetd];
[dry][wetd]amix=inputs=2:duration=first:dropout_transition=0[mix];
[mix]aecho=0.9:0.5:60|120:0.2|0.1,
haas=level_in=1:level_out=1:side_gain=0.9,
alimiter=limit=0.89:level=false[out]
" -map "[out]" -ar 44100 "$OUT"
echo "wrote $OUT"
ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT"
