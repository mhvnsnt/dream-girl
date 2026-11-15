#!/bin/bash
# Launch the LIVE STUDIO headed Blender on the :10 desktop (the one the owner
# watches at fmmg-live.shares.zrok.io). Kills any previous studio Blender by
# pidfile first. Never touches the zrok share, SNI proxy, or watchdog.
WORK=/home/hatch/workspace/_live-studio-20261114/work
BLENDER=/home/hatch/workspace/_cut001r-v3-20261111/blender-5.2.4-linux-x64/blender
PIDFILE=$WORK/studio.pid
mkdir -p $WORK/jobs
if [ -f "$PIDFILE" ]; then
  OLD=$(cat "$PIDFILE")
  if kill -0 "$OLD" 2>/dev/null; then kill "$OLD" 2>/dev/null; sleep 3; kill -9 "$OLD" 2>/dev/null; fi
fi
cd "$WORK"
setsid nohup env -u PYTHONPATH DISPLAY=:10 "$BLENDER" --window-geometry 0 0 1280 1024 --python "$WORK/studio_startup.py" > "$WORK/studio.log" 2>&1 < /dev/null &
echo $! > "$PIDFILE"
echo "studio Blender launched pid $(cat $PIDFILE)"
