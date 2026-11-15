#!/usr/bin/env bash
# launch_tahoma.sh — headed Tahoma2D 1.6.3 on display :10 (the live desktop).
# Fixed install: extracted AppImage (valid libturbojpeg.so.0) + libOpenGL.so.0
# from Ubuntu libopengl0 1.7.0-3. LD_LIBRARY_PATH points at the install's usr/lib.
set -u
INSTALL="$HOME/workspace/tools/tahoma2d/Tahoma2D"
export LD_LIBRARY_PATH="$INSTALL/usr/lib${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
export DISPLAY=:10
export QT_QPA_PLATFORM=xcb
setsid nohup "$INSTALL/usr/bin/tahoma2d" >/home/hatch/workspace/_live-studio-20261114/work/tahoma-gui.log 2>&1 &
echo "tahoma2d pid $!"
