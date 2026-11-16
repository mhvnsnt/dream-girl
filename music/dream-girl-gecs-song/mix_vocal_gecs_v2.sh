#!/bin/bash
# Vocal mix chain for the gecs song (Male Singer 2 / CANARY, snap-only shaped).
# DG-Vocal-Chain-v2 base (from the theme's mix_vocal_v2.sh / owner's v19 chain),
# tempo-adapted to 170 BPM: dotted-eighth delay = 0.75 beat = 265 ms
# (v2 used 300 ms at the theme's 150 BPM).
#   HP 150, mud cut 300, EQ 3k/5k/8k/12k, de-ess 6.5k, comp -18dB/3:1,
#   chorus, 265 ms dotted-eighth delay 18% wet, aecho space, Haas, limiter 0.89.
# Usage: ./mix_vocal_gecs.sh <shaped-vocal.wav> <out-mixed-vocal.wav>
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
[wet]adelay=265:all=1,volume=0.18[wetd];
[dry][wetd]amix=inputs=2:duration=first:dropout_transition=0[mix];
[mix]aecho=0.9:0.5:60|120:0.2|0.1,
haas=level_in=1:level_out=1:side_gain=0.9,
alimiter=limit=0.89:level=false[out]
" -map "[out]" -ar 44100 "$OUT"
echo "wrote $OUT"
ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT"
