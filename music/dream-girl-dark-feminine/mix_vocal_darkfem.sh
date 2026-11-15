#!/bin/bash
# Vocal mix chain for Female Singer 1 — DARK FEMININE genre tuning.
# Adapted from the theme lane's mix_vocal_v2.sh (which adapted the owner's
# vocal-mix v19 chain), RETUNED for Ellisar "NOT ENOUGH" / dark bass-heavy
# seductive high-energy pop, per the owner's 23:15 engineering direction
# (industry standard for THAT genre, professional throughout).
#
# What changed vs the theme chain (and why):
#   - EQ: 8k +2 -> +1, 12k +3 -> +1. DARK genre = restrained highs, low-mid
#     warmth. The 3k presence (+3) stays — the vocal must cut through a loud
#     bass bed. 5k +2 stays. De-esser 6.5k -2 stays.
#   - Compressor: -18dB/3:1 -> -20dB/4:1. Denser, louder pop vocal — the
#     reference vocal is compressed hard and sits ON TOP of the bass.
#   - Delay: same 300 ms dotted-eighth (150 BPM), but the wet send is
#     LOWPASSED at 3.5k so the echoes sit DARK, not bright.
#   - Level: the theme chain's output stem measured very quiet
#     (peak ~0.07, loudest-3s RMS ~0.017 — the theme leans on its 3x stack
#     at final-mix time). This chain ends with a loudnorm stem-level stage
#     (I=-18 LUFS / TP=-1) so the MIXED preset stem is a usable, properly
#     gained vocal on its own. The final-mix vocal-up gain is set separately
#     from the MEASURED vocal-in-mix target (intro >= 0.097 RMS, sung
#     passages >= 0.07 RMS — see CHECKPOINT.md), not from this stem.
#   - ONE formant stage only (the shaper did it) — no pitch/formant here.
#     The shaper already tuned to Ab major; no autotune here.
#   - TWO-PASS loudnorm (fixed 2026-11-15): single-pass loudnorm falls back
#     to DYNAMIC gain, which boosted the loud chorus ~7x but the quiet intro
#     tag only ~1.1x (tag crushed 0.0472 -> 0.0073). Two-pass applies a single
#     LINEAR gain, preserving the tag/chorus ratio. The dry/wet amix also
#     runs normalize=0 (the default normalize=1 halves each input).
# Usage: ./mix_vocal_darkfem.sh <avanna-shaped-vocal.wav> <out-mixed-vocal.wav>
set -euo pipefail
IN="$1"
OUT="$2"
TMP="${OUT%.wav}.pre-loudnorm.wav"
ffmpeg -hide_banner -y -i "$IN" -filter_complex "
[0:a]highpass=f=150,
equalizer=f=300:width_type=o:width=1:g=-3,
equalizer=f=3000:width_type=o:width=1:g=3,
equalizer=f=5000:width_type=o:width=1:g=2,
equalizer=f=8000:width_type=o:width=1:g=1,
equalizer=f=12000:width_type=o:width=1:g=1,
equalizer=f=6500:width_type=o:width=0.5:g=-2,
acompressor=threshold=-20dB:ratio=4:attack=10:release=100,
chorus=0.7:0.9:55:0.4:0.25:2,
asplit=2[dry][wet];
[wet]lowpass=f=3500,adelay=300:all=1,volume=0.18[wetd];
[dry][wetd]amix=inputs=2:duration=first:dropout_transition=0:normalize=0[mix];
[mix]aecho=0.9:0.5:60|120:0.2|0.1,
haas=level_in=1:level_out=1:side_gain=0.9,
alimiter=limit=0.89:level=false[out]
" -map "[out]" -ar 44100 "$TMP"
# Two-pass loudnorm: measure, then apply a single linear gain.
MEASURE_FILE="${OUT%.wav}.loudnorm-measure.txt"
ffmpeg -hide_banner -i "$TMP" -af "loudnorm=I=-18:TP=-1:LRA=11:print_format=json" -f null - 2> "$MEASURE_FILE"
read -r MI MTP MLRA MTHRESH MOFF <<< "$(python3 -c "
import json
text = open('$MEASURE_FILE').read()
start = text.rfind('{'); end = text.rfind('}')
m = json.loads(text[start:end+1])
print(m['input_i'], m['input_tp'], m['input_lra'], m['input_thresh'], m['target_offset'])
")"
echo "loudnorm measure: I=$MI TP=$MTP LRA=$MLRA thresh=$MTHRESH offset=$MOFF"
ffmpeg -hide_banner -y -i "$TMP" -af "loudnorm=I=-18:TP=-1:LRA=11:measured_I=$MI:measured_TP=$MTP:measured_LRA=$MLRA:measured_thresh=$MTHRESH:offset=$MOFF:linear=true" -ar 44100 "$OUT"
rm -f "$TMP" "$MEASURE_FILE"
