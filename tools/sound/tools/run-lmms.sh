#!/bin/bash
# Run extracted LMMS 1.2.2 on this VM.
# Why a wrapper: the AppImage's own usr/bin/lmms launcher computes a
# doubled path ($DIR/usr/bin/lmms.real where DIR already ends in usr/bin)
# once extracted, so it cannot find lmms.real. This wrapper sets the
# library paths the launcher was meant to set and execs lmms.real directly.
# Usage: ./run-lmms.sh [lmms args...]   (run under xvfb-run for GUI)
# Headless render: ./run-lmms.sh --render project.mmpz -o out.wav
set -e
DIR="$(cd "$(dirname "$0")" && pwd)"
export LD_LIBRARY_PATH="$DIR/lmms-root/usr/lib:$DIR/lmms-root/usr/lib/lmms:$DIR/syslibs/root/usr/lib/x86_64-linux-gnu${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
export QT_X11_NO_NATIVE_MENUBAR=1
exec xvfb-run -a "$DIR/lmms-root/usr/bin/lmms.real" "$@"
