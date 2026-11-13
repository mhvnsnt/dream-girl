#!/usr/bin/env bash
# Run Natron (GUI or background) on this VM: local libGLU/libOpenGL + Xvfb.
# Usage: run-natron.sh [--version | -b -t script.py | project.ntp ...]
S="$(cd "$(dirname "$0")" && pwd)"
export LD_LIBRARY_PATH="$S/libs/usr/lib/x86_64-linux-gnu:$LD_LIBRARY_PATH"
export NATRON_PLUGIN_PATH="$S/tools/natron/Plugins"
exec xvfb-run -a "$S/tools/natron/bin/Natron" "$@"
