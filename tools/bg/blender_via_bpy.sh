#!/bin/bash
# Stand-in for the Blender 5.2 binary when only the bpy module is installed (pip install bpy==5.2.4).
# Accepts the same call the BG tools make:  blender -b --factory-startup --python-exit-code 1 -P script.py -- args
# Use:  BLENDER=tools/bg/blender_via_bpy.sh BPY_PYTHON=/path/to/venv/bin/python python3 tools/bg/render_plates.py 001R
# EEVEE needs an OpenGL context: runs under xvfb-run (apt: xvfb libegl1 libgl1-mesa-dri).
set -e
if [ "$1" = "--version" ] || [ "$1" = "-v" ]; then
  exec "${BPY_PYTHON:-python3}" -c "import bpy; print('Blender', bpy.app.version_string, '(bpy module)')"
fi
SCRIPT=""; ARGS=()
while [ $# -gt 0 ]; do
  case "$1" in
    -P|--python) SCRIPT="$2"; shift 2;;
    --) shift; ARGS=("$@"); break;;
    *) shift;;
  esac
done
PY="${BPY_PYTHON:-python3}"
DIR="$(cd "$(dirname "$0")" && pwd)"
exec xvfb-run -a -s "-screen 0 1920x1080x24" "$PY" "$DIR/_bpy_shim.py" "$SCRIPT" -- "${ARGS[@]}"
