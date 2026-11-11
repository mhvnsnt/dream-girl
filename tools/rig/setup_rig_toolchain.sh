#!/usr/bin/env bash
# One-time toolchain for the Tammy rig build (fresh box / fresh clone).
#   BLENDER=/path/to/blender ./tools/rig/setup_rig_toolchain.sh
# Installs MPFB 2.0.18 (MakeHuman Plugin For Blender; GPL-3.0 code, CC0 assets) as a Blender
# extension, verified by SHA-256, plus pillow/numpy/scipy for the 2D tools. The zip is deleted
# after install (disk is tight on the studio box).
set -euo pipefail
BLENDER="${BLENDER:-/workspace/dcc/blender-5.2.0-linux-x64/blender}"
SHA=c075b3e9b94b8e5556a5f03f4653602d02ea306de08126e8f55ed6dee28a2dad
URL="https://extensions.blender.org/download/sha256:${SHA}/add-on-mpfb-v2.0.18.zip"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
if "$BLENDER" -b --factory-startup --python-expr "import addon_utils,sys; sys.exit(0 if any('mpfb' in m.__name__ for m in addon_utils.modules()) else 3)" >/dev/null 2>&1; then
  echo "MPFB already installed"
else
  curl -fsSL -o "$TMP/mpfb.zip" "$URL"
  echo "${SHA}  $TMP/mpfb.zip" | sha256sum -c -
  "$BLENDER" -b --factory-startup --command extension install-file -r user_default -e "$TMP/mpfb.zip"
fi
python3 -c "import PIL, numpy, scipy" 2>/dev/null || pip install --user pillow numpy scipy
echo "toolchain ready. Rebuild:"
echo "  python3 tools/rig/make_face_atlases.py"
echo "  python3 tools/rig/cut_sheet_parts.py rig/parts/specs/tammy_outfit2_turnaround.json && python3 tools/rig/cut_sheet_parts.py --import-kit tammy"
echo "  $BLENDER -b --factory-startup -P tools/rig/build_tammy_rig.py"
