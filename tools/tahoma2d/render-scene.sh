#!/usr/bin/env bash
# render-scene.sh — Render a Tahoma2D scene headless with tcomposer (the proven path).
#
# THE ABSOLUTE-PATH RULE (hard-won 2026-11-12): tcomposer HANGS forever if the
# scene is passed as a RELATIVE path — its project-resolution walk-up loop
# spins and never returns. ALWAYS pass ABSOLUTE paths for the scene AND the
# output. This wrapper enforces that (it absolutises whatever you give it).
#
# It also runs under xvfb-run (tcomposer needs an X display even headless)
# and sets LD_LIBRARY_PATH for the libOpenGL.so.0 fix.
#
# Usage:
#   bash tools/tahoma2d/render-scene.sh SCENE.tnz OUTPUT.png [FIRST LAST] [STEP]
#   bash tools/tahoma2d/render-scene.sh SCENE.tnz OUTPUT.png 1 24 1
# Examples:
#   bash tools/tahoma2d/render-scene.sh \
#     ~/workspace/tools/tahoma2d/Tahoma2D/tahomastuff/projects/dreamgirl/scenes/ozzie-test.tnz \
#     ~/workspace/tools/tahoma2d/Tahoma2D/tahomastuff/projects/dreamgirl/outputs/out.png 1 24
#
# Output is a numbered sequence: OUTPUT.0001.png ... OUTPUT.0024.png
# (tcomposer appends .NNNN before the extension).
set -euo pipefail

INSTALL_DIR="${TAHOMA2D_INSTALL:-${HOME}/workspace/tools/tahoma2d/Tahoma2D}"
STUFF="$INSTALL_DIR/tahomastuff"
TCOMP="$INSTALL_DIR/usr/bin/tcomposer"

[ $# -ge 2 ] || { echo "usage: $0 SCENE.tnz OUTPUT.png [FIRST LAST] [STEP]" >&2; exit 2; }
SCENE="$(readlink -f "$1")"
OUT="$(readlink -f "$2" 2>/dev/null || echo "$2")"
# readlink -f fails if the output file doesn't exist yet; absolutise manually.
case "$OUT" in
  /*) :;;
  *)  OUT="$(pwd)/$OUT";;
esac
FIRST="${3:-1}"
LAST="${4:-}"
STEP="${5:-1}"

[ -f "$SCENE" ] || { echo "scene not found: $SCENE" >&2; exit 1; }
[ -x "$TCOMP" ] || { echo "tcomposer not found at $TCOMP — run install-tahoma2d.sh first" >&2; exit 1; }

mkdir -p "$(dirname "$OUT")"

FLAGS="-TAHOMA2DROOT $STUFF -TAHOMA2DCONFIG $STUFF/config -TAHOMA2DFXPRESETS $STUFF/fxs \
 -TAHOMA2DLIBRARY $STUFF/library -TAHOMA2DPROFILES $STUFF/profiles \
 -TAHOMA2DPROJECTS $STUFF/projects -TAHOMA2DSTUDIOPALETTE $STUFF/studiopalette"

# Retry loop: the disk-quota wall intermittently fails large PNG writes
# (libpng "Write Error"). A re-run completes it. Max 3 attempts.
ATTEMPT=1
while [ "$ATTEMPT" -le 3 ]; do
  echo "render attempt $ATTEMPT: $SCENE -> $OUT (frames $FIRST..${LAST:-end}, step $STEP)"
  set +e
  if [ -n "$LAST" ]; then
    xvfb-run -a env LD_LIBRARY_PATH="$INSTALL_DIR/lib:${LD_LIBRARY_PATH:-}" \
      "$TCOMP" "$SCENE" -o "$OUT" -range "$FIRST" "$LAST" -step "$STEP" $FLAGS
  else
    xvfb-run -a env LD_LIBRARY_PATH="$INSTALL_DIR/lib:${LD_LIBRARY_PATH:-}" \
      "$TCOMP" "$SCENE" -o "$OUT" -step "$STEP" $FLAGS
  fi
  RC=$?
  set -e
  if [ "$RC" -eq 0 ]; then
    echo "render OK (exit 0)"
    exit 0
  fi
  echo "  attempt $ATTEMPT failed (exit $RC), retrying ..." >&2
  ATTEMPT=$((ATTEMPT+1))
  sleep 3
done
echo "render failed after 3 attempts" >&2
exit 1
