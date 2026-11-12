#!/usr/bin/env bash
# Renders v1 / v2 / v3 at matched angles (rest pose) and builds the v3 comparison boards.
# usage: tools/rig/v3/make_v3_compares.sh [v3.blend] [out_dir]
set -euo pipefail
cd "$(dirname "$0")/../../.."
B=${BLENDER:-/workspace/dcc/blender-5.2.0-linux-x64/blender}
V3=${1:-rig/tammy-3d/tammy_rig_v3.blend}
OUT=${2:-rig/tammy-3d/proofs-v3}
T=$(mktemp -d)
pv() { "$B" -b --factory-startup -P tools/rig/v2/preview.py -- --blend "$1" --out "$T/$2" "${@:3}" >/dev/null 2>&1; }
HV="--view h0:0:1.42:0.48:600:600 --view h35:35:1.42:0.48:600:600 --view h90:90:1.42:0.48:600:600 --view b180:180:1.15:1.05:600:600"
pv rig/tammy-3d/tammy_rig_v1.blend v1 $HV
pv "$V3" v3 $HV --view f0:0:1.49:0.26:600:600 --view f35:35:1.49:0.26:600:600
pv rig/tammy-3d/tammy_rig_v2.blend v2 --view f0:0:1.49:0.26:600:600
mkdir -p "$T/all" "$OUT"
for v in v1 v2 v3; do for f in "$T/$v"/*.png; do cp "$f" "$T/all/${v}_$(basename "$f")"; done; done
python3 tools/rig/v3/compare_boards_v3.py "$T/all" "$OUT"
rm -rf "$T"
