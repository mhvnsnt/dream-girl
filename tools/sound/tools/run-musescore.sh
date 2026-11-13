#!/bin/bash
# Run the extracted MuseScore 4.7.7 AppImage on this VM.
# Why: apt is broken and the system lacks libpipewire/libEGL/libOpenGL.
# The missing libs are real Ubuntu 24.04 .debs extracted to tools/syslibs/root/
# (see SOUND-STACK.md §1). No system files were modified.
# Usage: ./run-musescore.sh [musescore args...]
# Example: ./run-musescore.sh --version
#          ./run-musescore.sh -o out.pdf in.musicxml
set -e
DIR="$(cd "$(dirname "$0")" && pwd)"
export LD_LIBRARY_PATH="$DIR/syslibs/root/usr/lib/x86_64-linux-gnu${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
exec xvfb-run -a "$DIR/musescore-root/bin/mscore4portable" "$@"
