#!/bin/bash
# Render a v2.1/v2.2 vocal-up mix: filter-script mix -> dual-pass loudnorm -> wav + mp3
# Usage: ./render_v21.sh <filter-script.txt> <v1.wav> <vocal.wav> <out-prefix>
#   e.g. ./render_v21.sh mix_v21_en.txt <v1> <vocal-en-mixed.wav> dream-girl-theme-v2.1-vocal
set -euo pipefail
SCRIPT="$1"; V1="$2"; VOCAL="$3"; OUT="$4"
WORK="$(dirname "$0")"
PRE="$WORK/$OUT-pre.wav"

echo "== mix (pre-loudnorm) -> $PRE"
ffmpeg -hide_banner -y -v error -i "$V1" -i "$VOCAL" \
  -filter_complex_script "$SCRIPT" -map "[mix]" -ar 44100 "$PRE"

# TP target -1.5 (not -1): loudnorm's linear limiter overshoots true peak by ~0.4 dB,
# so targeting -1.5 lands the final at ~-1.1 dBTP, safely under the -1 dBTP house spine.
echo "== loudnorm pass 1 (measure)"
ffmpeg -hide_banner -i "$PRE" -af "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json" \
  -f null - 2> "$WORK/$OUT-loudnorm1.log"
python3 - "$WORK/$OUT-loudnorm1.log" << 'PYEOF'
import json, re, sys
log = open(sys.argv[1]).read()
m = re.search(r"\{.*?\n\}", log, re.S)
d = json.loads(m.group(0))
print("measured:", {k: d[k] for k in ("input_i","input_tp","input_lra","input_thresh","target_offset")})
open(sys.argv[1] + ".json", "w").write(json.dumps(d))
PYEOF

echo "== loudnorm pass 2 (render)"
python3 - "$WORK/$OUT-loudnorm1.log.json" "$PRE" "$WORK/$OUT.wav" << 'PYEOF'
import json, subprocess, sys
d = json.load(open(sys.argv[1]))
af = ("loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={input_i}:measured_TP={input_tp}:"
      "measured_LRA={input_lra}:measured_thresh={input_thresh}:offset={target_offset}:linear=true").format(**d)
subprocess.run(["ffmpeg","-hide_banner","-y","-v","error","-i",sys.argv[2],
                "-af",af,"-ar","44100",sys.argv[3]], check=True)
print("wrote", sys.argv[3])
PYEOF

echo "== mp3 320k"
ffmpeg -hide_banner -y -v error -i "$WORK/$OUT.wav" -codec:a libmp3lame -b:a 320k "$WORK/$OUT.mp3"
echo "== verify"
ffprobe -v error -show_entries format=duration,size -of default=noprint_wrappers=1 "$WORK/$OUT.wav"
ffmpeg -hide_banner -i "$WORK/$OUT.wav" -af "loudnorm=I=-14:TP=-1:LRA=11:print_format=json" -f null - 2>&1 | grep -A6 "Input Integrated" | head -8
echo "DONE $OUT"
