#!/bin/bash
# Live guardian-render watch — shown on the noVNC desktop so the owner sees
# real work progressing. Lives in the workdir (NOT /tmp — /tmp gets wiped
# on runtime restarts, which killed the previous copy and the xterm with it).
while true; do
  clear
  echo "================ LIVE — QUEZADA GUARDIAN RENDER ================"
  date '+%H:%M:%S CT %F'
  echo
  F=$(ls ~/workspace/_quezada-stand-blender-v2-20261112/frames/full/ 2>/dev/null | wc -l)
  echo "Frames on disk: $F files  (= $((F/2)) / 120 rendered)"
  echo
  echo "--- render log (last 3) ---"
  tail -3 ~/workspace/_quezada-stand-blender-v2-20261112/render_full.log 2>/dev/null
  echo
  echo "--- memory ---"
  free -m | sed -n 2p
  echo
  echo "--- live view: Xvnc :10 | noVNC 6080 | ttyd 7681 ---"
  sleep 5
done
