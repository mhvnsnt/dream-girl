#!/bin/bash
# Range renders lose the Write node's fixed 1280x1280 format after frame 1
# (NatronRenderer quirk, proven). Render each frame as its own invocation.
S=~/workspace/_anime-studio-stack-20261112/satsuei
for f in $(seq 1 72); do
  ff=$(printf %04d $f)
  if [ -s "$S/proof/cut000b-v1-satsuei-$ff.png" ] && python3 -c "from PIL import Image; im=Image.open('$S/proof/cut000b-v1-satsuei-$ff.png'); exit(0 if im.size==(1280,1280) else 1)" 2>/dev/null; then
    echo "frame $f already 1280x1280, skipping"
    continue
  fi
  $S/run-renderer.sh $S/graphs/cut000b-satsuei-v1.ntp $f-$f > $S/tmp/render-f$f.log 2>&1
  echo "frame $f done exit=$?"
done
echo ALLSINGLE-DONE
