#!/bin/bash
# Run extracted Audacity 4.0.2 on this VM.
# Why a wrapper: the system lacks libOpenGL.so.0 (see SOUND-STACK.md §1);
# the real Ubuntu 24.04 lib is in tools/syslibs/root/ (extracted .deb).
# Usage: ./run-audacity.sh [audacity args...]   (GUI; needs xvfb-run here)
set -e
DIR="$(cd "$(dirname "$0")" && pwd)"
export LD_LIBRARY_PATH="$DIR/syslibs/root/usr/lib/x86_64-linux-gnu${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
exec xvfb-run -a "$DIR/audacity-root/usr/bin/audacity4portable" "$@"
