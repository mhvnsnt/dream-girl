#!/bin/bash
# Chunked render of the 168f proof clip, RAM-safe: one Blender invocation per
# 24-frame chunk, only when MemAvailable >= 3000MB (else wait up to 10 min per
# chunk). NEVER kill other lanes' work — just wait.
# Usage: ./render_chunks.sh [taa] [shadows|noshadows]   (defaults: taa 4, shadows on)
# Produces frames/f0001.png ... frames/f0168.png, then encodes proof_clip.mp4.
W=/home/hatch/workspace/_blender-quality-bar-proof-20261114
BL=/home/hatch/workspace/_cut001r-v3-20261111/blender-5.2.4-linux-x64/blender
TAA=${1:-4}
SH=${2:-shadows}
cd "$W" || exit 1
mkdir -p frames
for s in 1 25 49 73 97 121 145; do
  e=$((s + 23)); [ "$e" -gt 168 ] && e=168
  # skip chunk if all its frames already exist and are non-empty
  done=1
  for f in $(seq $s $e); do
    [ -s "frames/f$(printf %04d $f).png" ] || done=0
  done
  if [ "$done" = 1 ]; then echo "CHUNK $s-$e already rendered, skipping"; continue; fi
  waited=0
  while [ "$(awk '/MemAvailable/{print $2}' /proc/meminfo)" -lt 3000000 ]; do
    echo "$(date +%H:%M:%S) CHUNK $s-$e waiting for RAM (avail $(free -m | awk '/^Mem:/{print $7}')MB)"
    sleep 60; waited=$((waited+1))
    [ "$waited" -ge 10 ] && echo "RAM wait timeout, attempting chunk anyway" && break
  done
  echo "$(date +%H:%M:%S) CHUNK $s-$e rendering (taa=$TAA $SH)"
  if [ "$SH" = shadows ]; then SHFLAG=--shadows; else SHFLAG=; fi
  xvfb-run -a env -u PYTHONPATH "$BL" -b --factory-startup tammy_proof_clip.blend \
    --python scripts/render_range.py -- --start $s --end $e --out-dir frames --taa $TAA $SHFLAG \
    >> frames/render_chunks.log 2>&1
  echo "CHUNK $s-$e exit=$? $(date +%H:%M:%S)"
done
missing=$(for f in $(seq 1 168); do [ -s "frames/f$(printf %04d $f).png" ] || echo $f; done | tr '\n' ' ')
if [ -n "$missing" ]; then echo "MISSING FRAMES: $missing"; exit 1; fi
echo "ALL 168 FRAMES PRESENT — encoding"
ffmpeg -y -v error -framerate 48 -i frames/f%04d.png -c:v libx264 -pix_fmt yuv420p -crf 18 -r 48 proof_clip.mp4
ls -la proof_clip.mp4 frames/ | head -20
echo "ENCODE DONE $(date)"
