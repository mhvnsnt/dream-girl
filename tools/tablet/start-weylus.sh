#!/bin/bash
# Start Weylus (phone-as-tablet) on the live-view display :10.
# Deps: extracted Ubuntu .debs in deps-root/ (gstreamer, libxtst, libdw) — apt is broken.
# Ports: web 1701, websocket 9001. Access code: tablet (change via --access-code).
export DISPLAY=:10
export LD_LIBRARY_PATH="$PWD/deps-root/usr/lib/x86_64-linux-gnu"
export WEYLUS_LOG_LEVEL=DEBUG
exec ./weylus-0.11.4/weylus --no-gui --access-code tablet --web-port 1701 --websocket-port 9001
