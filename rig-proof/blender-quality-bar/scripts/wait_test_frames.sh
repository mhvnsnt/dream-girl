#!/bin/bash
# Gated test-frame render: wait until NO other Blender is running AND
# MemAvailable >= 3500MB (max 90 min), then render test frames f48, f72, f96
# from the BUILT copy. Never kills other lanes' work — only waits.
# Usage: nohup ./wait_test_frames.sh > wait_test_frames.out 2>&1 &
W=/home/hatch/workspace/_blender-quality-bar-proof-20261114
BL=/home/hatch/workspace/_cut001r-v3-20261111/blender-5.2.4-linux-x64/blender
cd "$W" || exit 1
for i in $(seq 1 90); do
  others=$(pgrep -f "blender.*--python" | grep -v "$$" | wc -l)
  avail=$(awk '/MemAvailable/{print $2}' /proc/meminfo)
  echo "wait $i: other-blender-procs=$others MemAvailable=${avail}kB $(date +%H:%M:%S)"
  # count only OTHER lanes' blenders: exclude our own future children by
  # checking for blend paths that are not ours
  other_lanes=$(pgrep -af "blender" | grep -v "tammy_proof_clip" | grep -v pgrep | wc -l)
  if [ "$other_lanes" -eq 0 ] && [ "$avail" -ge 3500000 ]; then
    echo "CLEAR after $i min: no other lanes, MemAvailable=${avail}kB"
    break
  fi
  sleep 60
done
free -h
for f in 48 72 96; do
  if [ -s "test/f$(printf %04d $f).png" ]; then echo "frame $f already present, skipping"; continue; fi
  echo "$(date +%H:%M:%S) rendering test frame $f"
  xvfb-run -a env -u PYTHONPATH "$BL" -b --factory-startup tammy_proof_clip.blend \
    --python scripts/render_range.py -- --start $f --end $f --out-dir test --taa 2 \
    >> test/test_frames2.log 2>&1
  echo "frame $f exit=$? $(date +%H:%M:%S)"
done
ls -la test/
echo "WAIT-TEST-FRAMES DONE $(date)"
